from kit import *

RX = MX + CW

def task_row(s, y, num, text, path, ans, h, key):
    card(s, MX, y, CW, h)
    badge(s, RX - 68, y + (h - 36) // 2 - 12, num, d=36, size=13)
    s.text(MX + 300, y + 12, CW - 400, h * 0.5, text, size=19, weight=600, align="right", valign="middle", lh=1.3)
    s.text(MX + 300, y + h * 0.56, CW - 400, h * 0.36, path, size=14, color="body", align="right", valign="middle", ltr=path[:1].isascii())
    s.rect(MX + 24, y + 14, 250, h - 28, fill="cream", r=12)
    s.text(MX + 34, y + 14, 230, h - 28, ans if key else "إجابتك", size=17 if key else 15, weight=700 if key else 400,
           color="navy" if key else "muted", align="center", valign="middle")

def make(name, label, title, sub, sections, deliverable, key=False, data_text=None):
    d = Deck(label + (" · مفتاح الإجابات" if key else ""), rtl=True)
    # cover
    s = d.new("cover")
    s.text(MX, 62, CW, 30, [(f" {label.split(' · ')[0]} ", {"hl": "yellow", "weight": 600}), ("   ملف المهام" + (" · مفتاح الإجابات للمدرّبة" if key else ""), {"color": "body"})], size=16, align="right", valign="middle")
    s.text(MX + 560, 180, CW - 560, 220, title, size=60, weight=700, align="right", lh=1.25)
    s.text(MX + 560, 410, CW - 560, 120, sub, size=21, color="body", align="right", lh=1.6)
    s.text(MX + 560, 560, CW - 560, 30, [("Maryam Alburai", {"weight": 600}), (" · Senior Data Analyst", {"color": "body"})], size=18, align="right", valign="middle")
    s.rect(MX, 62, 520, 480, fill="navy", r=22)
    s.text(MX + 40, 110, 440, 80, "البيانات", size=18, weight=700, color="yellow", align="right")
    s.text(MX + 40, 150, 440, 300, data_text or "نفس ملف الورشة:\ndiabetes_data.xlsx\n768 حالة · 10 أعمدة\n\nابدأ من الملف بعد تعريف الصفر كقيمة مفقودة في الأعمدة الخمسة.", size=19, color="card", align="right", lh=1.6)
    s.circle(MX + 470, 500, 92, fill="yellow")
    # sections
    for num, kicker, stitle, tasks in sections:
        s = d.new(); header(s, num, kicker, stitle, rtl=True)
        n = len(tasks); h = 112 if n <= 3 else (100 if n == 4 else 86); gap = 14 if n <= 4 else 10
        for i, (k, t, p, a) in enumerate(tasks):
            task_row(s, TOP + i * (h + gap), k, t, p, a, h, key)
    # deliverable
    s = d.new("cover"); header(s, "التسليم", label.split(" · ")[0], "اللي تسلّمه", rtl=True)
    s.rect(MX, TOP, 520, 464, fill="navy", r=18)
    label_ = "Deliverable"
    s.text(MX + 36, TOP + 40, 450, 24, label_.upper(), size=14, weight=700, color="yellow", spacing=1.6, align="right")
    s.text(MX + 36, TOP + 90, 450, 320, deliverable[0], size=24, weight=600, color="card", align="right", lh=1.55)
    card(s, MX + 544, TOP, CW - 544, 464)
    for i, t in enumerate(deliverable[1]):
        y = TOP + 40 + i * 82
        s.circle(RX - 60, y + 4, 28, fill="yellow"); s.text(RX - 60, y + 4, 28, 28, "✓", size=14, weight=700, align="center", valign="middle")
        s.text(MX + 580, y, CW - 680, 60, t, size=19, align="right", valign="middle")
    d.build(name, label)

