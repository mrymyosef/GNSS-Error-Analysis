from engine import Slide, W, HGT

MX = 88                      # side margin
CW = W - 2 * MX              # content width 1264
TOP = 212                    # content top
BOT = 718                    # content bottom

def header(s, num, kicker, title, rtl=False, tsize=44):
    if rtl:
        s.text(MX, 62, CW, 28, [(f" {num} ", {"hl": "yellow", "weight": 600}), (f"  {kicker}", {"color": "body"})], size=16, align="right", valign="middle")
        s.text(MX, 100, CW, 70, title, size=tsize, weight=700, color="ink", align="right", valign="middle", lh=1.2)
    else:
        s.text(MX, 62, CW, 28, [(f" {num} ", {"hl": "yellow", "weight": 600}), (f"  {kicker}", {"color": "body"})], size=16, valign="middle")
        s.text(MX, 100, CW, 70, title, size=tsize, weight=700, color="ink", valign="middle", lh=1.2)

def footer(s, label, i, n, rtl=False):
    s.rect(MX, 738, CW, 1, fill="line")
    txt = [(label, {"weight": 600, "color": "ink"}), (f"   {i:02d} / {n}", {"color": "muted"})]
    s.text(MX, 752, CW, 24, txt, size=13, align="left" if rtl else "right", valign="middle")

def card(s, x, y, w, h, fill="card", border="line"):
    s.rect(x, y, w, h, fill=fill, r=18, border=border, bw=1.5)

def label(s, x, y, w, t, color="navy", rtl=False):
    s.text(x, y, w, 22, t, size=14, weight=700, color=color, spacing=1.6, upper=True, align="right" if rtl else "left")

def tag(s, x, y, t, fill="tag", color="navy", size=15, w=None):
    w = w or int(len(t) * size * 0.62 + 28)
    s.rect(x, y, w, 30, fill=fill, r=15)
    s.text(x, y, w, 30, t, size=size, weight=600, color=color, align="center", valign="middle")
    return w

def badge(s, x, y, n, d=30, fill="navy", color="card", size=14):
    s.circle(x, y, d, fill=fill)
    s.text(x, y, d, d, str(n), size=size, weight=700, color=color, align="center", valign="middle")

def callout(s, x, y, w, h, runs, size=18, rtl=False):
    card(s, x, y, w, h)
    if rtl: s.rect(x + w - 6, y, 6, h, fill="navy", r=3)
    else: s.rect(x, y, 6, h, fill="navy", r=3)
    s.text(x + 28, y, w - 56, h, runs, size=size, color="ink", valign="middle", align="right" if rtl else "left")

def stat(s, x, y, w, h, num, cap, color="navy", fill="card", border="line", rtl=False):
    card(s, x, y, w, h, fill=fill, border=border)
    s.text(x + 28, y + 22, w - 56, 84, num, size=64, weight=700, color=color, align="right" if rtl else "left", valign="middle", lh=1.0)
    s.text(x + 28, y + 112, w - 56, h - 124, cap, size=17, color="body", align="right" if rtl else "left", lh=1.4)
