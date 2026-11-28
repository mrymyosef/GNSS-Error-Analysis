"""Simple slide layouts: one idea per slide, illustration on the right."""
from kit import *
ILL = '/tmp/claude-0/work/pro/ill/'

def ill(s, x, y, w, h, name):
    s.img(x, y, w, h, "file://" + ILL + name + ".png", fit="contain", r=0); s.items[-1]["localsrc"] = ILL + name + ".png"

def idea(d, num, kicker, title, lines=None, picture=None, stats=None, note=None):
    """left: up to 3 short lines (bold head + light sub) or 1–2 big stats; right: illustration"""
    s = d.new(); header(s, num, kicker, title)
    if picture:
        s.rect(MX + 664, TOP - 6, 600, 500, fill="E9EEFC", r=24)
        ill(s, MX + 684, TOP + 8, 560, 455, picture)
    y = TOP + 6
    if stats:
        for i, (n, cap, colr) in enumerate(stats):
            card(s, MX, y, 620, 150, fill="cream" if colr == "cream" else "card", border="cream" if colr == "cream" else "line")
            s.text(MX + 32, y + 18, 300, 110, n, size=72, weight=700, color="navy" if colr in ("navy", "cream") else colr, valign="middle", lh=1)
            s.text(MX + 300, y + 18, 300, 110, cap, size=20, color="body", valign="middle", lh=1.4)
            y += 170
    for i, (a, b) in enumerate(lines or []):
        badge(s, MX, y + 6, i + 1, d=40, size=17)
        s.text(MX + 60, y, 560, 40, a, size=25, weight=700, valign="middle")
        s.text(MX + 60, y + 42, 560, 60, b, size=19, color="body", lh=1.4)
        y += 122
    if note:
        callout(s, MX, BOT - 90, 620 if picture else CW, 90, note, size=18)
    return s

def big_change(d, num, kicker, title, before, after, cap_b, cap_a, note, picture=None):
    s = d.new(); header(s, num, kicker, title)
    W_ = 620 if picture else CW
    card(s, MX, TOP, W_, 300)
    half = W_ // 2
    s.text(MX + 30, TOP + 50, half - 40, 130, before, size=76, weight=700, color="muted", align="center", valign="middle", lh=1)
    s.text(MX + half - 30, TOP + 80, 60, 70, "→", size=56, color="navy", align="center", valign="middle")
    s.text(MX + half + 10, TOP + 50, half - 40, 130, after, size=76, weight=700, color="navy", align="center", valign="middle", lh=1)
    s.text(MX + 30, TOP + 200, half - 40, 70, cap_b, size=18, color="body", align="center", lh=1.4)
    s.text(MX + half + 10, TOP + 200, half - 40, 70, cap_a, size=18, color="navy", weight=600, align="center", lh=1.4)
    callout(s, MX, TOP + 330, W_, 130, note, size=20)
    if picture:
        s.rect(MX + 664, TOP - 6, 600, 500, fill="E9EEFC", r=24); ill(s, MX + 684, TOP + 8, 560, 455, picture)
    return s

def steps(d, num, kicker, title, items, result=None, picture=None):
    s = d.new(); header(s, num, kicker, title)
    W_ = 780
    card(s, MX, TOP, W_, 464)
    gap = 464 // (len(items) + 0.4)
    for i, (a, b) in enumerate(items):
        y = TOP + 30 + i * gap
        badge(s, MX + 30, y + 4, i + 1, d=38, size=16)
        s.text(MX + 86, y, W_ - 110, 36, a, size=22, weight=700)
        s.text(MX + 86, y + 38, W_ - 110, 46, b, size=16, color="body", lh=1.35)
    if result:
        s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18)
        label(s, MX + 840, TOP + 40, 380, result[0], color="yellow")
        s.text(MX + 840, TOP + 80, 390, 120, result[1], size=88, weight=700, color="card", lh=1)
        s.text(MX + 840, TOP + 200, 390, 220, result[2], size=19, color="soft", lh=1.55)
    elif picture:
        s.rect(MX + 804, TOP, 460, 464, fill="E9EEFC", r=24); ill(s, MX + 824, TOP + 40, 420, 341, picture)
    return s

def tasks(d, code, items, deliverable):
    s = d.new(); header(s, code, "Step by step", "Your tasks")
    card(s, MX, TOP, 820, 464)
    gap = 440 // len(items)
    for i, (a, b) in enumerate(items):
        y = TOP + 28 + i * gap
        badge(s, MX + 32, y + 4, i + 1, d=30)
        s.text(MX + 80, y, 710, gap - 8, [(a, {"weight": 700}), (b, {})], size=18, lh=1.4)
    s.rect(MX + 844, TOP, 420, 464, fill="navy", r=18)
    label(s, MX + 880, TOP + 160, 360, "Deliverable", color="yellow")
    s.text(MX + 880, TOP + 196, 350, 200, deliverable, size=22, color="card", lh=1.5)

def simple_cover(d, title, sub, sublabel, picture):
    def panel(s, x, y, w, h):
        ill(s, x + 10, y + 20, w - 20, h - 40, picture)
    return cover(d, "Data Cleaning · simple guide", title, sub, sublabel=sublabel, panel=panel)
