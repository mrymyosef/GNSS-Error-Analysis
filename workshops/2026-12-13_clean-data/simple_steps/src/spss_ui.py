"""Drawn SPSS-style windows (native shapes, editable in PPTX) with crimson numbered arrows."""
from kit import *

CR = "crimson"
F = 13  # UI font size

def win(s, x, y, w, h, title):
    s.rect(x, y, w, h, fill="win", r=8, border="grey", bw=1.5)
    s.rect(x, y, w, 30, fill="winbar", r=8); s.rect(x, y + 22, w, 8, fill="winbar")
    s.rect(x, y + 30, w, 1, fill="grey")
    s.text(x + 14, y, w - 50, 30, title, size=F, weight=600, color="gtext", valign="middle")
    s.text(x + w - 30, y, 20, 30, "×", size=16, color="muted", align="center", valign="middle")

def btn(s, x, y, w, t, h=26, default=False):
    s.rect(x, y, w, h, fill="card", r=5, border="navy" if default else "grey", bw=2 if default else 1)
    s.text(x, y, w, h, t, size=F, weight=600 if default else 400, color="gtext", align="center", valign="middle")

def field(s, x, y, w, t="", h=26, bold=False):
    s.rect(x, y, w, h, fill="card", border="grey", bw=1)
    s.text(x + 8, y, w - 12, h, t, size=F, weight=700 if bold else 400, color="ink", valign="middle")

def lab(s, x, y, w, t, size=F):
    s.text(x, y, w, 20, t, size=size, color="gtext", valign="middle")

def listbox(s, x, y, w, h, items, sel=(), rh=22):
    s.rect(x, y, w, h, fill="card", border="grey", bw=1)
    for i, it in enumerate(items):
        yy = y + 4 + i * rh
        if yy + rh > y + h: break
        if i in sel: s.rect(x + 2, yy, w - 4, rh, fill="sel")
        s.text(x + 10, yy, w - 16, rh, it, size=F, weight=700 if i in sel else 400, color="ink", valign="middle")

def mover(s, x, y):
    s.rect(x, y, 34, 28, fill="card", r=5, border="grey", bw=1)
    s.text(x, y, 34, 28, "→", size=16, weight=700, color="gtext", align="center", valign="middle")

def check(s, x, y, t, on=False):
    s.rect(x, y + 2, 16, 16, fill="card", r=3, border="gtext", bw=1.2)
    if on: s.text(x, y + 2, 16, 16, "✓", size=13, weight=700, color="ink", align="center", valign="middle")
    lab(s, x + 26, y, 400, t)

def radio(s, x, y, t, on=False, w=420):
    s.circle(x, y + 2, 16, fill="gtext"); s.circle(x + 1.5, y + 3.5, 13, fill="card")
    if on: s.circle(x + 4.5, y + 6.5, 7, fill="ink")
    lab(s, x + 26, y, w, t)

def hot(s, x, y, w, h, pad=4):
    s.rect(x - pad, y - pad, w + 2 * pad, h + 2 * pad, fill="none", r=6, border=CR, bw=3)

def pin(s, n, bx, by, tx, ty, d=34):
    """crimson badge centred at (bx, by), arrow from its edge to the target point (tx, ty)"""
    import math
    ang = math.atan2(ty - by, tx - bx)
    s.arrow(bx + math.cos(ang) * (d / 2 + 2), by + math.sin(ang) * (d / 2 + 2), tx, ty, CR, 5)
    s.circle(bx - d / 2, by - d / 2, d, fill=CR)
    s.text(bx - d / 2, by - d / 2, d, d, str(n), size=16, weight=700, color="card", align="center", valign="middle")

def menu_path(s, x, y, parts, w=860):
    """menu breadcrumb: chips joined by crimson arrows"""
    lab(s, x, y + 6, 60, "Menu", size=14)
    cx = x + 62
    for i, p in enumerate(parts):
        cw = int(len(p) * 8.2 + 30)
        s.rect(cx, y, cw, 32, fill="card", r=6, border=CR if i == len(parts) - 1 else "grey", bw=2.5 if i == len(parts) - 1 else 1)
        s.text(cx, y, cw, 32, p, size=14, weight=700 if i == len(parts) - 1 else 500, color="ink", align="center", valign="middle")
        cx += cw
        if i < len(parts) - 1:
            s.arrow(cx + 6, y + 16, cx + 34, y + 16, CR, 4); cx += 40
    return cx

def out_table(s, x, y, w, title, rows, widths, rh=28, hl=None):
    """SPSS output-style table: rows = list of cell lists; hl = (row, col) to outline in crimson"""
    s.text(x, y, w, 24, title, size=14, weight=700, color="ink", align="center", valign="middle")
    yy = y + 30
    s.rect(x, yy, w, 1.5, fill="gtext")
    for r, row in enumerate(rows):
        xx = x
        for c, (v, cw) in enumerate(zip(row, widths)):
            bold = r == 0
            s.text(xx + 6, yy, cw - 10, rh, v, size=F, weight=700 if bold else 400, color="ink",
                   align="left" if c == 0 or (r == 0 and False) else "right", valign="middle")
            if hl and hl == (r, c):
                hot(s, xx + 2, yy + 2, cw - 4, rh - 4, pad=2)
            xx += cw
        yy += rh
        if r == 0: s.rect(x, yy, w, 1, fill="grey")
    s.rect(x, yy, w, 1.5, fill="gtext")
    return yy

def legend(s, kicker_n, steps, note=None, x=MX + 884, w=CW - 884):
    """right column: numbered crimson steps matching the arrows"""
    card(s, x, TOP, w, 464)
    label(s, x + 24, TOP + 22, w - 48, "Follow the crimson numbers", color="crimson")
    n = len(steps); gap = (330 if note else 400) / n
    for i, (a, b) in enumerate(steps):
        y = int(TOP + 60 + i * gap)
        s.circle(x + 24, y, 28, fill=CR)
        s.text(x + 24, y, 28, 28, str(i + 1), size=14, weight=700, color="card", align="center", valign="middle")
        s.text(x + 64, y - 2, w - 84, 30, a, size=16, weight=700, color="ink", valign="middle", lh=1.25)
        s.text(x + 64, y + 26, w - 84, gap - 28, b, size=14, color="body", lh=1.35)
    if note:
        s.rect(x + 24, TOP + 394, w - 48, 1, fill="line")
        s.text(x + 24, TOP + 402, w - 48, 54, note, size=13, color="muted", lh=1.4, valign="middle")

ILLU = "Illustration drawn to match SPSS. Your version may look a little different."
