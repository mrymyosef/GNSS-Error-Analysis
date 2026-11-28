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

def make(name, label, title, sub, sections, deliverable, key=False):
    d = Deck(label + (" · مفتاح الإجابات" if key else ""), rtl=True)
    # cover
    s = d.new("cover")
    s.text(MX, 62, CW, 30, [(f" {label.split(' · ')[0]} ", {"hl": "yellow", "weight": 600}), ("   ملف المهام" + (" · مفتاح الإجابات للمدرّبة" if key else ""), {"color": "body"})], size=16, align="right", valign="middle")
    s.text(MX + 560, 180, CW - 560, 220, title, size=60, weight=700, align="right", lh=1.25)
    s.text(MX + 560, 410, CW - 560, 120, sub, size=21, color="body", align="right", lh=1.6)
    s.text(MX + 560, 560, CW - 560, 30, [("Maryam Alburai", {"weight": 600}), (" · Senior Data Analyst", {"color": "body"})], size=18, align="right", valign="middle")
    s.rect(MX, 62, 520, 480, fill="navy", r=22)
    s.text(MX + 40, 110, 440, 80, "البيانات", size=18, weight=700, color="yellow", align="right")
    s.text(MX + 40, 150, 440, 300, "نفس ملف الورشة:\ndiabetes_data.xlsx\n768 حالة · 10 أعمدة\n\nابدأ من الملف بعد تعريف الصفر كقيمة مفقودة في الأعمدة الخمسة.", size=19, color="card", align="right", lh=1.6)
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

A_SECTIONS = [
 ("2A.1", "وصف الفقد", "كم مفقود، ووين؟", [
   ("1", "عرّف الصفر كقيمة مفقودة في الأعمدة الخمسة. كم قيمة صارت مفقودة؟", "Variable View › Missing › Discrete missing values = 0", "652"),
   ("2", "كم قيمة مفقودة في Insulin؟ وفي SkinThickness؟", "Analyze › Descriptive Statistics › Frequencies", "374 · 227"),
   ("3", "كم صف فيه قيمة مفقودة واحدة على الأقل؟", "Compute nmiss = NMISS(Glucose, BloodPressure, SkinThickness, Insulin, BMI)", "376"),
   ("4", "ما أكثر نمط فقد بعد «لا شيء مفقود»؟ وكم حالة فيه؟", "Missing Value Analysis › Patterns (أو Crosstabs)", "Skin + Insulin · 192"),
   ("5", "هل يوجد صف فيه SkinThickness مفقود بينما Insulin موجود؟", "Crosstabs: MISSING(SkinThickness) × MISSING(Insulin)", "لا · 0 من 227")]),
 ("2A.2", "سبب الفقد", "هل الفقد مرتبط بشيء؟", [
   ("6", "قارن متوسط العمر: Insulin مفقود مقابل موجود. هل الفرق دال؟", "Compute ins_miss = MISSING(Insulin) · Independent-Samples T Test", "35.8 · 30.8 · p < .001"),
   ("7", "قارن نسبة المصابين بالسكري بين المجموعتين", "Crosstabs · Chi-square", "36.9% · 33.0% · p = .29"),
   ("8", "بناءً على 6 و7: هل الفقد MCAR؟", "اكتب السبب في سطر", "لا · مرتبط بالعمر، وMAR محتمل")]),
 ("2A.3", "المعالجة والتقرير", "وش تسوي فيه، وكيف تكتبه", [
   ("9", "كم حالة مكتملة؟ وكم متوسط عمرها مقابل كل الـ768؟", "Select Cases: nmiss = 0 · Descriptives", "392 · 30.9 مقابل 33.2"),
   ("10", "عوّض Insulin المفقود بالمتوسط. كم صار الانحراف المعياري؟", "Transform › Replace Missing Values › Series mean", "85.0 (كان 118.8)"),
   ("11", "اكتب فقرة المنهجية عن الفقد في أربع جمل", "عدد المفقود · ارتباطه · المعالجة · العدد النهائي", "انظر شريحة 15 في العرض")])]

B_SECTIONS = [
 ("2B.1", "متغير واحد", "القيم المتطرفة في عمود واحد", [
   ("1", "ارسم Boxplot لـ Insulin. كم الوسيط والربيعي الأول والثالث؟", "Analyze › Descriptive Statistics › Explore › Boxplot", "125 · 76 · 190"),
   ("2", "كم قيمة فوق الحد 360.6؟ وكم منها فوق 3 × IQR؟", "Select Cases: Insulin > 360.6", "24 · 8"),
   ("3", "احفظ z-scores. كم قيمة |z| > 3.29 في Insulin؟ وفي BloodPressure؟", "Descriptives › Save standardized values as variables", "5 · 5"),
   ("4", "ليش القاعدتان تعطيان عدداً مختلفاً في Insulin؟", "اكتب السبب في سطر", "العمود ملتوٍ (2.17)")]),
 ("2B.2", "تركيبات غير معتادة", "Mahalanobis على خمسة متغيرات", [
   ("5", "احسب مسافة Mahalanobis. كم حالة D² أكبر من 20.52؟", "Regression › Linear › Save › Mahalanobis", "7 حالات"),
   ("6", "ما الحالة صاحبة أعلى D²؟ وكم قيمتها؟", "Data › Sort Cases (MAH_1, Descending)", "الحالة 14 · 39.5"),
   ("7", "الحالة 446: Skin 63 مع Insulin 14. وش قرارك؟", "تُحذف؟ تُبقى؟ تُراجع؟", "مراجعة المصدر")]),
 ("2B.3", "القرار والتأثير", "هل النتيجة تتغير؟", [
   ("8", "معامل الارتباط بين Glucose وInsulin مع كل الحالات وبدون الـ24", "Analyze › Correlate › Bivariate", "0.58 · 0.56"),
   ("9", "خذ اللوغاريتم لـ Insulin. كم صار الالتواء؟", "Compute ln_ins = LN(Insulin) · Descriptives › Skewness", "−0.11 (كان 2.17)"),
   ("10", "اكتب فقرة المنهجية عن القيم المتطرفة", "القاعدة · العدد · القرار · النتيجة بدونها", "انظر شريحة 13 في العرض")])]

for key in (False, True):
    make("Part02A_Tasks_AR" + ("_KEY" if key else ""), "Part 02A · البيانات المفقودة", "ملف المهام\nالبيانات المفقودة",
         "كم مفقود، ولماذا، وكيف تتعامل معه وتكتبه في المنهجية.", A_SECTIONS,
         ("جدول ملخص للفقد، وفقرة منهجية، وملف Syntax.", ["عرّفت الصفر كقيمة مفقودة", "وصفت الفقد لكل متغير ونمطه", "قارنت المفقود بالموجود في العمر والتشخيص", "قارنت الحالات المكتملة بكل العينة", "كتبت فقرة المنهجية بالأرقام"]), key)
    make("Part02B_Tasks_AR" + ("_KEY" if key else ""), "Part 02B · القيم المتطرفة", "ملف المهام\nالقيم المتطرفة",
         "اكتشف القيم المتطرفة، وقرّر ماذا تفعل بها، وأثبت أن نتيجتك ثابتة.", B_SECTIONS,
         ("جدول بالحالات المعلَّمة، وقرارك لكل حالة، وفقرة منهجية.", ["رسمت Boxplot وحسبت الحد", "قارنت z-scores بقاعدة IQR", "حسبت Mahalanobis وراجعت الحالات", "قارنت النتيجة مع وبدون القيم المتطرفة", "كتبت فقرة المنهجية بالأرقام"]), key)
