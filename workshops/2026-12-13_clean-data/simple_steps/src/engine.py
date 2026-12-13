"""Shared slide engine: each slide is a list of absolutely positioned primitives on a 1440x810 canvas.
Renders to HTML (-> PDF via Chromium) and to a pptxgenjs script (-> editable PPTX)."""
import json, html as H

W, HGT = 1440, 810
C = dict(navy="1E3B8B", ink="14162E", body="4A4F63", muted="7A8099", bg="F2F5FE", cover="FDF2F6",
         card="FFFFFF", line="E3E7F3", yellow="F6DA7A", tag="E4EAFA", rust="9A3412", pink="F8E1DC",
         cream="FBF1C7", soft="C9D3F2",
         crimson="DC143C", win="F5F6F8", winbar="E3E6EC", sel="D3E2FB", grey="A9B0C0", gtext="2B2F3A")
FONT = "Readex Pro"

class Slide:
    def __init__(s, bg="bg", rtl=False):
        s.bg = bg; s.items = []; s.notes = ""; s.rtl = rtl
    def rect(s, x, y, w, h, fill="card", r=0, border=None, bw=1):
        s.items.append(dict(t="rect", x=x, y=y, w=w, h=h, fill=fill, r=r, border=border, bw=bw)); return s
    def circle(s, x, y, d, fill="navy"):
        s.items.append(dict(t="circle", x=x, y=y, w=d, h=d, fill=fill)); return s
    def text(s, x, y, w, h, runs, size=20, color="ink", weight=400, align=None, valign="top", lh=1.35, spacing=0, upper=False, ltr=False):
        if isinstance(runs, str): runs = [(runs, {})]
        if align is None: align = "right" if s.rtl else "left"
        s.items.append(dict(t="text", x=x, y=y, w=w, h=h, runs=runs, size=size, color=color, weight=weight,
                            align=align, valign=valign, lh=lh, spacing=spacing, upper=upper, ltr=ltr)); return s
    def arrow(s, x1, y1, x2, y2, color="crimson", width=5):
        s.items.append(dict(t="arrow", x1=x1, y1=y1, x2=x2, y2=y2, color=color, width=width, x=0, y=0, w=0, h=0)); return s
    def img(s, x, y, w, h, src, fit="cover", r=0):
        s.items.append(dict(t="img", x=x, y=y, w=w, h=h, src=src, fit=fit, r=r)); return s

def col(c): return "transparent" if c == "none" else "#" + C.get(c, c)

# ---------------- HTML ----------------
def html_doc(slides, title, lang="en"):
    out = [f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{H.escape(title)}</title><style>
@page {{ size: {W}px {HGT}px; margin: 0 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
body {{ font-family: '{FONT}', 'IBM Plex Sans Arabic', Arial, sans-serif; }}
.s {{ width: {W}px; height: {HGT}px; position: relative; overflow: hidden; page-break-after: always; }}
.s > * {{ position: absolute; }}
.tx {{ display: flex; flex-direction: column; overflow: visible; }}
.tx p {{ margin: 0; }}
img {{ display: block; }}
</style></head><body>"""]
    for sl in slides:
        out.append(f'<section class="s" style="background:{col(sl.bg)}" dir="{"rtl" if sl.rtl else "ltr"}">')
        for it in sl.items:
            st = f"left:{it['x']}px;top:{it['y']}px;width:{it['w']}px;height:{it['h']}px;"
            if it["t"] == "arrow":
                import math
                x1, y1, x2, y2, wd = it["x1"], it["y1"], it["x2"], it["y2"], it["width"]
                ang = math.atan2(y2 - y1, x2 - x1); hl = wd * 4.2; hw = wd * 2.6
                bx, by = x2 - hl * math.cos(ang), y2 - hl * math.sin(ang)
                px, py = -math.sin(ang) * hw, math.cos(ang) * hw
                c_ = col(it["color"])
                out.append(f'<svg style="left:0;top:0;width:{W}px;height:{HGT}px;overflow:visible" viewBox="0 0 {W} {HGT}">'
                           f'<line x1="{x1}" y1="{y1}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{c_}" stroke-width="{wd}" stroke-linecap="round"/>'
                           f'<polygon points="{x2},{y2} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{c_}"/></svg>')
                continue
            if it["t"] == "rect":
                b = f"border:{it['bw']}px solid {col(it['border'])};" if it["border"] else ""
                out.append(f'<div style="{st}background:{col(it["fill"])};border-radius:{it["r"]}px;{b}"></div>')
            elif it["t"] == "circle":
                out.append(f'<div style="{st}background:{col(it["fill"])};border-radius:50%"></div>')
            elif it["t"] == "img":
                out.append(f'<img src="{it["src"]}" style="{st}object-fit:{it["fit"]};border-radius:{it["r"]}px" alt="">')
            else:
                jc = {"top": "flex-start", "middle": "center", "bottom": "flex-end"}[it["valign"]]
                paras = [[]]
                for t, o in it["runs"]:
                    parts = t.split("\n")
                    for i, p in enumerate(parts):
                        if i: paras.append([])
                        if p: paras[-1].append((p, o))
                ps = []
                for para in paras:
                    spans = "".join(
                        f'<span style="color:{col(o.get("color", it["color"]))};font-weight:{o.get("weight", 700 if o.get("bold") else it["weight"])};{"background:"+col(o["hl"])+";padding:0 4px;border-radius:4px;" if o.get("hl") else ""}">{H.escape(t)}</span>'
                        for t, o in para) or "&nbsp;"
                    ps.append(f"<p>{spans}</p>")
                tt = ("text-transform:uppercase;" if it["upper"] else "") + ("direction:ltr;" if it.get("ltr") else "")
                out.append(f'<div class="tx" style="{st}justify-content:{jc};text-align:{it["align"]};font-size:{it["size"]}px;line-height:{it["lh"]};letter-spacing:{it["spacing"]}px;color:{col(it["color"])};font-weight:{it["weight"]};{tt}">{"".join(ps)}</div>')
        out.append("</section>")
    out.append("</body></html>")
    return "\n".join(out)

# ---------------- PPTX (pptxgenjs) ----------------
def pptx_js(slides, out_path, title):
    P = lambda v: round(v / 144, 4)          # px -> inches (1440px = 10in)
    js = [f"const pptxgen=require('/tmp/claude-0/work/deck/node_modules/pptxgenjs');",
          "const p=new pptxgen(); p.layout='LAYOUT_16x9';",
          f"p.title={json.dumps(title)}; p.author='Maryam Alburai';",
          "let s;"]
    for sl in slides:
        js.append(f"s=p.addSlide(); s.background={{color:'{C.get(sl.bg, sl.bg)}'}};")
        for it in sl.items:
            if it["t"] == "arrow":
                x1, y1, x2, y2 = it["x1"], it["y1"], it["x2"], it["y2"]
                bx_ = f"x:{P(min(x1,x2))},y:{P(min(y1,y2))},w:{P(max(abs(x2-x1),0.5))},h:{P(max(abs(y2-y1),0.5))}"
                fl = (",flipH:true" if x2 < x1 else "") + (",flipV:true" if y2 < y1 else "")
                js.append(f"s.addShape(p.shapes.LINE,{{{bx_},line:{{color:'{C.get(it['color'], it['color'])}',width:{it['width']*0.5},endArrowType:'triangle'}}{fl}}});")
                continue
            box = f"x:{P(it['x'])},y:{P(it['y'])},w:{P(it['w'])},h:{P(it['h'])}"
            if it["t"] == "rect":
                ln = f"line:{{color:'{C.get(it['border'], it['border'])}',width:{it['bw']*0.5}}}" if it["border"] else f"line:{{color:'{C.get(it['fill'], it['fill'])}',width:0}}"
                fill_ = "fill:{color:'FFFFFF',transparency:100}" if it["fill"] == "none" else f"fill:{{color:'{C.get(it['fill'], it['fill'])}'}}"
                shape = "p.shapes.ROUNDED_RECTANGLE" if it["r"] else "p.shapes.RECTANGLE"
                rr = f",rectRadius:{P(it['r'])}" if it["r"] else ""
                js.append(f"s.addShape({shape},{{{box},{fill_},{ln}{rr}}});")
            elif it["t"] == "circle":
                js.append(f"s.addShape(p.shapes.OVAL,{{{box},fill:{{color:'{C.get(it['fill'], it['fill'])}'}},line:{{color:'{C.get(it['fill'], it['fill'])}',width:0}}}});")
            elif it["t"] == "img":
                sz = "cover" if it["fit"] == "cover" else "contain"
                js.append(f"s.addImage({{path:{json.dumps(it['localsrc'])},{box},sizing:{{type:'{sz}',w:{P(it['w'])},h:{P(it['h'])}}}{',rounding:false' }}});")
            else:
                runs = []
                parts = []
                for t, o in it["runs"]:
                    segs = t.split("\n")
                    for i, sgt in enumerate(segs):
                        parts.append((sgt.upper() if it["upper"] else sgt, o, i < len(segs) - 1))
                for k, (t, o, br) in enumerate(parts):
                    opt = dict(color=C.get(o.get("color", it["color"]), o.get("color", it["color"])),
                               bold=bool(o.get("bold") or o.get("weight", it["weight"]) >= 600))
                    if o.get("hl"): opt["highlight"] = C.get(o["hl"], o["hl"])
                    if br: opt["breakLine"] = True
                    runs.append(dict(text=t, options=opt))
                opts = dict(fontFace=FONT, fontSize=round(it["size"] * 0.5, 1), align=it["align"], valign=it["valign"],
                            margin=0, isTextBox=True, lineSpacingMultiple=it["lh"], fit="none")
                if it["spacing"]: opts["charSpacing"] = round(it["spacing"] * 0.5, 1)
                if it["align"] == "right" and not it.get("ltr"): opts["rtlMode"] = True
                o = json.dumps(opts)[1:-1]
                js.append(f"s.addText({json.dumps(runs, ensure_ascii=False)},{{{box},{o}}});")
        if sl.notes: js.append(f"s.addNotes({json.dumps(sl.notes, ensure_ascii=False)});")
    js.append(f"p.writeFile({{fileName:{json.dumps(out_path)}}}).then(()=>console.log('pptx ok'));")
    return "\n".join(js)
