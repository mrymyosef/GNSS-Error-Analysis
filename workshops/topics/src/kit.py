"""Deck kit for the Part 02 series: same look as Part 01 (Readex Pro, light bg, yellow labels, navy dividers)."""
import sys, os, subprocess
sys.path.insert(0, '/tmp/claude-0/work/pro')
from engine import Slide, html_doc, pptx_js, W, HGT
from components import *

OUT = '/tmp/claude-0/work/pro/out'
os.makedirs(OUT, exist_ok=True)

class Deck:
    def __init__(s, label, rtl=False):
        s.label = label; s.rtl = rtl; s.S = []
    def new(s, bg="bg"):
        sl = Slide(bg, rtl=s.rtl); s.S.append(sl); return sl
    def divider(s, num, title, sub, panel=None, notes=""):
        sl = s.new("navy")
        sl.rect(720, 0, 720, 810, fill="E4EAFA")
        if panel: panel(sl, 720, 0, 720, 810)
        x = MX if not s.rtl else 720 + MX
        al = "right" if s.rtl else "left"
        X = MX
        sl.text(X, 300, 560, 32, [(f" {num} ", {"hl": "yellow", "color": "ink", "weight": 600})], size=18, align=al)
        sl.text(X, 350, 580, 150, title, size=50, weight=700, color="card", lh=1.15, align=al)
        sl.text(X, 510, 560, 120, sub, size=20, color="soft", lh=1.5, align=al)
        sl.notes = notes
        return sl
    def build(s, name, title, lang="en"):
        N = len(s.S)
        for i, sl in enumerate(s.S, 1):
            if sl.bg not in ("navy",) and i != 1: footer(sl, s.label, i, N, rtl=s.rtl)
        h = f'{OUT}/{name}.html'
        open(h, 'w').write(html_doc(s.S, title, lang=lang))
        subprocess.run(['node', '/tmp/claude-0/work/pro/pdf.js', h, f'{OUT}/{name}.pdf'], check=True, capture_output=True)
        js = f'{OUT}/{name}_pptx.js'
        open(js, 'w').write(pptx_js(s.S, f'{OUT}/{name}.pptx', title))
        env = dict(os.environ, NODE_PATH='/tmp/claude-0/work/deck/node_modules')
        subprocess.run(['node', js], check=True, capture_output=True, env=env)
        print(name, 'slides', N)

def cover(d, kicker, title, sub, active=1, sublabel=None, panel=None):
    s = d.new("cover")
    s.text(MX, 62, 760, 30, [(" Part 02 of 04 ", {"hl": "yellow", "weight": 600}), (f"   {kicker}", {"color": "body"})], size=16, valign="middle")
    s.text(MX, 180, 660, 220, title, size=72, weight=700, lh=1.08)
    s.text(MX, 420, 640, 120, sub, size=21, color="body", lh=1.55)
    s.text(MX, 560, 640, 30, [("Maryam Alburai", {"weight": 600}), (" · Senior Data Analyst", {"color": "body"})], size=18, valign="middle")
    s.rect(812, 62, 540, 480, fill="card", r=22, border="line", bw=1.5)
    if panel: panel(s, 812, 62, 540, 480)
    s.circle(1300, 492, 92, fill="yellow")
    parts = [("PART 01", "Statistics Fundamentals"), ("PART 02", sublabel or "Data Cleaning"), ("PART 03", "Restructuring & Reshaping Data"), ("PART 04", "Data Analysis")]
    for i, (a, b) in enumerate(parts):
        x = MX + i * 322; act = i == active
        s.rect(x, 628, 306, 112, fill="navy" if act else "card", r=14, border=None if act else "line", bw=1.5)
        s.text(x + 20, 646, 270, 22, a, size=15, weight=700, color="card" if act else "ink")
        s.text(x + 20, 672, 270, 56, b, size=16, color="card" if act else "body", lh=1.3)
    return s

def checks(s, x, y, w, items, gap=70, size=19):
    for i, t in enumerate(items):
        yy = y + i * gap
        s.circle(x, yy + 4, 24, fill="yellow"); s.text(x, yy + 4, 24, 24, "✓", size=13, weight=700, align="center", valign="middle")
        s.text(x + 40, yy, w - 40, gap - 6, t, size=size, lh=1.35)

def hbars(s, x, y, w, rows, maxv, label_w=200, gap=62, hot=None, fmt=str, unit=""):
    """horizontal bars: rows = [(label, value)]"""
    bw = w - label_w - 110
    for i, (lab, v) in enumerate(rows):
        yy = y + i * gap
        s.text(x, yy, label_w - 10, 40, lab, size=18, weight=600, valign="middle")
        s.rect(x + label_w, yy + 8, bw, 24, fill="tag", r=12)
        isHot = hot(v) if hot else False
        s.rect(x + label_w, yy + 8, max(8, int(bw * v / maxv)), 24, fill="rust" if isHot else "navy", r=12)
        s.text(x + label_w + bw + 14, yy, 96, 40, fmt(v) + unit, size=19, weight=700, color="rust" if isHot else "navy", valign="middle")

def table(s, x, y, cols, rows, rh=50, hl_last=False, size=17, head_fill="navy", rtl=False):
    """cols = [(title, width)] ; rows = list of lists of str (or (str, opts))"""
    W_ = sum(w for _, w in cols)
    s.rect(x, y, W_, rh, fill=head_fill, r=12)
    def cells(row_y, vals, header=False, last=False):
        xx = x + W_ if rtl else x
        for j, (t, w) in enumerate(cols):
            v = vals[j]; o = {}
            if isinstance(v, tuple): v, o = v
            if rtl: xx -= w
            s.text(xx + 18, row_y, w - 30, rh, str(v), size=size, weight=700 if (header or last or o.get("bold")) else 400,
                   color="card" if header else o.get("color", "ink"), valign="middle", align="right" if rtl else o.get("align", "left"))
            if not rtl: xx += w
    cells(y, [c for c, _ in cols], header=True)
    for i, r in enumerate(rows):
        yy = y + rh + 8 + i * (rh + 6); last = hl_last and i == len(rows) - 1
        s.rect(x, yy, W_, rh, fill="cream" if last else ("card" if i % 2 == 0 else "F7F8FD"), r=10, border=None if last else "line", bw=1)
        cells(yy, r, last=last)

VIS = '/tmp/claude-0/work/pro/vis/'
def vimg(s, x, y, w, h, name, fit="cover", r=0):
    s.img(x, y, w, h, "file://" + VIS + name + ".png", fit=fit, r=r); s.items[-1]["localsrc"] = VIS + name + ".png"
def img_panel(name):
    return lambda s, x, y, w, h: vimg(s, x, y, w, h, name)

def project(d, code, title, scenario, data_tags, objectives, picture):
    s = d.new(); header(s, code, "Health data · hands-on", title)
    card(s, MX, TOP, 640, 464)
    vimg(s, MX, TOP, 640, 190, picture, r=18)
    label(s, MX + 32, TOP + 216, 560, "The scenario")
    s.text(MX + 32, TOP + 248, 580, 130, scenario, size=19, lh=1.55)
    label(s, MX + 32, TOP + 390, 560, "Your data")
    x = MX + 32
    for t in data_tags: x += tag(s, x, TOP + 420, t) + 12
    card(s, MX + 664, TOP, 600, 464)
    label(s, MX + 696, TOP + 32, 520, "Learning objectives")
    checks(s, MX + 696, TOP + 80, 540, objectives, gap=92, size=19)
