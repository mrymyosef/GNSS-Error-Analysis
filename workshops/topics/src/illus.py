"""Flat illustrations in the deck palette (SVG -> PNG via Chromium)."""
import os, subprocess
OUT = '/tmp/claude-0/work/pro/ill'; os.makedirs(OUT, exist_ok=True)
NAVY, INK, YEL, TAG, LINE, RUST, PINK, CREAM, SOFT, BG = "#1E3B8B", "#14162E", "#F6DA7A", "#E4EAFA", "#D9DFF0", "#9A3412", "#F8E1DC", "#FBF1C7", "#8EA0D8", "#F2F5FE"
FONT = "font-family:'Readex Pro',Arial,sans-serif"

def sheet(x, y, w, h, rows=6, cols=5, holes=(), zeros=(), dup=(), hdr=True):
    cw, rh = w / cols, (h - 36) / rows
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#fff" filter="url(#sh)"/>'
    if hdr: s += f'<path d="M{x} {y+18} a18 18 0 0 1 18 -18 h{w-36} a18 18 0 0 1 18 18 v18 h-{w} z" fill="{NAVY}"/>'
    for r in range(rows):
        for c in range(cols):
            cx, cy = x + 10 + c * cw, y + 46 + r * rh
            if (r, c) in holes:
                s += f'<rect x="{cx}" y="{cy}" width="{cw-20}" height="{rh-14}" rx="6" fill="#fff" stroke="{SOFT}" stroke-width="2.5" stroke-dasharray="6 5"/>'
            elif (r, c) in zeros:
                s += f'<rect x="{cx}" y="{cy}" width="{cw-20}" height="{rh-14}" rx="6" fill="{PINK}"/><text x="{cx+(cw-20)/2}" y="{cy+(rh-14)/2+8}" text-anchor="middle" style="{FONT};font-size:22px;font-weight:700" fill="{RUST}">0</text>'
            elif r in dup:
                s += f'<rect x="{cx}" y="{cy}" width="{cw-20}" height="{rh-14}" rx="6" fill="{CREAM}"/>'
            else:
                s += f'<rect x="{cx}" y="{cy}" width="{cw-20}" height="{rh-14}" rx="6" fill="{TAG}"/>'
    return s

def bubble(x, y, r, txt, fill=YEL, col=INK, size=34):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/><text x="{x}" y="{y+size*0.35}" text-anchor="middle" style="{FONT};font-size:{size}px;font-weight:700" fill="{col}">{txt}</text>'

def magnifier(x, y, r=60):
    return (f'<line x1="{x+r*0.7}" y1="{y+r*0.7}" x2="{x+r*1.5}" y2="{y+r*1.5}" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffffcc" stroke="{INK}" stroke-width="12"/>')

DEFS = '<defs><filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#1E3B8B" flood-opacity="0.16"/></filter></defs>'
def svg(body, w=640, h=520, bg=None):
    b = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{b}{body}</svg>'

I = {}
# missing: sheet with dashed empty cells + magnifier + "?"
I["missing"] = svg(sheet(70, 60, 420, 380, holes={(0, 3), (1, 3), (2, 2), (2, 3), (4, 3), (5, 1)}) + magnifier(470, 360, 66) + bubble(520, 110, 46, "?"))
# zeros: sheet with pink zeros + tag "not measured"
I["zeros"] = svg(sheet(70, 60, 420, 380, zeros={(0, 3), (1, 3), (2, 2), (2, 3), (5, 3), (5, 1)}) +
                 f'<rect x="400" y="380" width="200" height="56" rx="28" fill="{INK}"/><text x="500" y="416" text-anchor="middle" style="{FONT};font-size:20px;font-weight:600" fill="#fff">not measured</text>'
                 + bubble(530, 110, 46, "0", fill=PINK, col=RUST))
# duplicates: two identical rows stacked + copy icon + "="
def row(x, y, w, fill, ids="#25"):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="14" fill="#fff" filter="url(#sh)"/>'
    s += f'<rect x="{x+14}" y="{y+16}" width="70" height="38" rx="8" fill="{NAVY}"/><text x="{x+49}" y="{y+42}" text-anchor="middle" style="{FONT};font-size:18px;font-weight:700" fill="#fff">{ids}</text>'
    for i in range(5): s += f'<rect x="{x+100+i*(w-120)/5}" y="{y+16}" width="{(w-120)/5-12}" height="38" rx="8" fill="{fill}"/>'
    return s
I["duplicates"] = svg(row(60, 140, 440, CREAM) + row(100, 250, 440, CREAM) + bubble(560, 120, 44, "=", size=44) +
                      f'<rect x="80" y="370" width="110" height="110" rx="16" fill="{TAG}" stroke="{NAVY}" stroke-width="6"/><rect x="120" y="340" width="110" height="110" rx="16" fill="#fff" stroke="{NAVY}" stroke-width="6"/>')
# same ID, different value
def row2(x, y, w, hot):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="14" fill="#fff" filter="url(#sh)"/>'
    s += f'<rect x="{x+14}" y="{y+16}" width="70" height="38" rx="8" fill="{NAVY}"/><text x="{x+49}" y="{y+42}" text-anchor="middle" style="{FONT};font-size:18px;font-weight:700" fill="#fff">#77</text>'
    vals = ["62", "0", "0", "32.6" if not hot else "42.6", "41"]
    for i, v in enumerate(vals):
        hx = x + 100 + i * (w - 120) / 5; ww = (w - 120) / 5 - 12; h_ = (i == 3)
        s += f'<rect x="{hx}" y="{y+16}" width="{ww}" height="38" rx="8" fill="{PINK if h_ else TAG}"/><text x="{hx+ww/2}" y="{y+42}" text-anchor="middle" style="{FONT};font-size:17px;font-weight:{700 if h_ else 500}" fill="{RUST if h_ else INK}">{v}</text>'
    return s
I["sameid"] = svg(row2(60, 150, 500, False) + row2(60, 260, 500, True) + bubble(560, 110, 44, "≠", fill=PINK, col=RUST, size=44) +
                  f'<text x="310" y="420" text-anchor="middle" style="{FONT};font-size:22px;font-weight:600" fill="{INK}">Same ID · different BMI</text>')
# outlier: cluster + far dot + flag
import random; random.seed(4)
pts = "".join(f'<circle cx="{random.gauss(220,55):.0f}" cy="{random.gauss(300,45):.0f}" r="9" fill="{SOFT}"/>' for _ in range(70))
I["outlier"] = svg(f'<rect x="40" y="40" width="560" height="440" rx="22" fill="#fff" filter="url(#sh)"/><line x1="80" y1="430" x2="560" y2="430" stroke="{LINE}" stroke-width="3"/><line x1="80" y1="430" x2="80" y2="80" stroke="{LINE}" stroke-width="3"/>'
                   + pts + f'<circle cx="500" cy="150" r="14" fill="{RUST}"/><circle cx="500" cy="150" r="32" fill="none" stroke="{RUST}" stroke-width="4" stroke-dasharray="7 6"/>'
                   f'<line x1="530" y1="110" x2="530" y2="60" stroke="{INK}" stroke-width="5"/><path d="M530 60 h52 l-12 14 l12 14 h-52 z" fill="{YEL}"/>')
# decide: balance
I["decide"] = svg(f'<rect x="302" y="140" width="16" height="280" rx="8" fill="{INK}"/><rect x="222" y="420" width="176" height="24" rx="12" fill="{INK}"/>'
                  f'<rect x="110" y="150" width="400" height="14" rx="7" fill="{NAVY}"/>'
                  f'<line x1="150" y1="157" x2="95" y2="250" stroke="{NAVY}" stroke-width="3"/><line x1="150" y1="157" x2="205" y2="250" stroke="{NAVY}" stroke-width="3"/><path d="M80 250 h140 q-70 70 -140 0 z" fill="{TAG}" stroke="{NAVY}" stroke-width="5"/>'
                  f'<line x1="470" y1="157" x2="415" y2="250" stroke="{RUST}" stroke-width="3"/><line x1="470" y1="157" x2="525" y2="250" stroke="{RUST}" stroke-width="3"/><path d="M400 250 h140 q-70 70 -140 0 z" fill="{PINK}" stroke="{RUST}" stroke-width="5"/>'
                  f'<text x="150" y="330" text-anchor="middle" style="{FONT};font-size:26px;font-weight:700" fill="{NAVY}">keep</text><text x="470" y="330" text-anchor="middle" style="{FONT};font-size:26px;font-weight:700" fill="{RUST}">remove</text>'
                  + bubble(310, 92, 40, "?"))
# report / log: clipboard
lines = "".join(f'<circle cx="190" cy="{190+i*62}" r="16" fill="{YEL}"/><path d="M182 {190+i*62} l6 6 l12 -12" stroke="{INK}" stroke-width="4" fill="none"/><rect x="222" y="{180+i*62}" width="{230-i*30}" height="20" rx="10" fill="{TAG}"/>' for i in range(4))
I["log"] = svg(f'<rect x="130" y="80" width="380" height="420" rx="24" fill="#fff" filter="url(#sh)"/><rect x="250" y="56" width="140" height="56" rx="14" fill="{NAVY}"/>' + lines)
# ask & check bubbles
I["askcheck"] = svg(f'<rect x="60" y="80" width="400" height="120" rx="26" fill="{TAG}"/><path d="M100 200 l-10 40 l50 -40 z" fill="{TAG}"/><text x="90" y="128" style="{FONT};font-size:18px;font-weight:700;letter-spacing:2px" fill="{NAVY}">ASK</text><rect x="90" y="146" width="320" height="16" rx="8" fill="#fff"/><rect x="90" y="172" width="220" height="16" rx="8" fill="#fff"/>'
                    f'<rect x="180" y="280" width="400" height="160" rx="26" fill="{CREAM}"/><path d="M540 440 l10 40 l-50 -40 z" fill="{CREAM}"/><text x="210" y="328" style="{FONT};font-size:18px;font-weight:700;letter-spacing:2px" fill="{RUST}">CHECK</text>'
                    + "".join(f'<circle cx="226" cy="{360+i*34}" r="11" fill="{YEL}"/><rect x="250" y="{352+i*34}" width="{280-i*50}" height="16" rx="8" fill="#fff"/>' for i in range(3)))
# patterns grid
pat = ["00000", "00110", "00010", "01110", "01111", "10010"]
g = "".join(f'<rect x="{150+j*72}" y="{110+i*58}" width="62" height="48" rx="8" fill="{NAVY if c=="1" else TAG}"/>' for i, p in enumerate(pat) for j, c in enumerate(p))
I["patterns"] = svg(f'<rect x="110" y="70" width="440" height="400" rx="24" fill="#fff" filter="url(#sh)"/>' + g)

html = "<!doctype html><meta charset=utf-8><style>body{margin:0}</style>" + "".join(f'<div id="{k}" style="width:640px;height:520px">{v}</div>' for k, v in I.items())
open(f'{OUT}/all.html', 'w').write(html)
js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:640,height:520}});await p.goto('file://%s/all.html');await p.waitForTimeout(400);\n" % OUT
for k in I: js += f"await (await p.$('#{k}')).screenshot({{path:'{OUT}/{k}.png',omitBackground:true}});\n"
js += "await b.close();console.log('ill ok')})();"
open(f'{OUT}/shot.js', 'w').write(js); subprocess.run(['node', f'{OUT}/shot.js'], check=True)
