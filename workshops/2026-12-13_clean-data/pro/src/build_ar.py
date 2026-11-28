import sys
sys.path.insert(0, '/tmp/claude-0/work/pro')
from engine import Slide, html_doc, pptx_js, W, HGT
from components import *

V = '/tmp/claude-0/work/pro/vis/'
LABEL = "Part 02 · ملف المهام"
S = []
def new(bg="bg"):
    s = Slide(bg, rtl=True); S.append(s); return s
def img(s, x, y, w, h, k, fit="cover", r=18):
    s.img(x, y, w, h, "file://" + V + k + ".png", fit=fit, r=r); s.items[-1]["localsrc"] = V + k + ".png"

RX = MX + CW   # right edge

def task_row(s, y, num, text, path, h=104):
    """one task: number badge on the right, question, SPSS path (LTR), answer box on the left"""
    card(s, MX, y, CW, h)
    badge(s, RX - 32 - 36, y + 18, num, d=36, size=14)
    s.text(MX + 300, y + 14, CW - 400, 44, text, size=20, weight=600, align="right", valign="middle", lh=1.3)
    s.text(MX + 300, y + 60, CW - 400, 30, path, size=15, color="body", align="right", valign="middle", ltr=True)
    s.rect(MX + 24, y + 18, 250, h - 36, fill="cream", r=12)
    s.text(MX + 24, y + 18, 250, h - 36, "إجابتك", size=15, color="muted", align="center", valign="middle")

def axis(num, kicker, title, tasks, note=None):
    s = new(); header(s, f"المحور {num}", kicker, title, rtl=True)
    n = len(tasks); h = 104 if (n <= 3 or (n == 4 and not note)) else 90; gap = 14 if h == 104 else 10
    for i, (k, t, p) in enumerate(tasks):
        task_row(s, TOP + i * (h + gap), k, t, p, h)
    if note:
        y = TOP + n * (h + gap) + 6
        callout(s, MX, y, CW, 64, [(note, {})], size=17, rtl=True)
    return s

# 1 · cover -----------------------------------------------------------------
s = new("cover")
s.text(MX + 640, 62, CW - 640, 30, [(" Project 02 ", {"hl": "yellow", "weight": 600}), ("   ورشة نظّف بياناتك قبل التحليل", {"color": "body"})], size=16, align="right", valign="middle")
s.text(MX + 640, 180, CW - 640, 220, "ملف المهام\nتدقيق بيانات السكري", size=62, weight=700, align="right", lh=1.25)
s.text(MX + 640, 420, CW - 640, 110, "خطوة بخطوة: من ملف «جاهز» إلى ملف نظيف، مع سجل يوثّق كل قرار.", size=22, color="body", align="right", lh=1.6)
s.text(MX + 640, 560, CW - 640, 30, [("Maryam Alburai", {"weight": 600}), (" · Senior Data Analyst", {"color": "body"})], size=18, align="right", valign="middle")
img(s, MX, 62, 560, 500, "div_zeros", r=22)
s.circle(MX - 30, 500, 92, fill="yellow")
tag(s, RX - 210, 640, "diabetes_data.xlsx", w=210)
tag(s, RX - 400, 640, "diabetes.sav", w=170)
s.text(MX + 300, 640, CW - 720, 30, "ملفات البيانات", size=15, color="body", align="right", valign="middle")

# 2 · before you start -------------------------------------------------------
s = new(); header(s, "قبل ما تبدأ", "التجهيز", "أربع خطوات قبل المهمة الأولى", rtl=True)
prep = [("افتح ملف البيانات في SPSS", "File › Import Data › Excel  ·  diabetes_data.xlsx"),
        ("احفظ نسخة باسم جديد، وخلّ الملف الأصلي كما هو", "File › Save As"),
        ("في كل نافذة اضغط Paste بدل OK، واحفظ ملف الـ Syntax", "هذا الملف هو سجل التنظيف"),
        ("حل المهام بالترتيب، لأن كل محور يبني على اللي قبله", "768 حالة · 10 أعمدة · CaseID رقم كل حالة")]
for i, (a, b) in enumerate(prep):
    y = TOP + i * 116
    card(s, MX, y, CW, 100)
    badge(s, RX - 68, y + 32, i + 1, d=36, size=15)
    s.text(MX + 40, y + 14, CW - 140, 40, a, size=21, weight=600, align="right", valign="middle")
    s.text(MX + 40, y + 56, CW - 140, 30, b, size=15, color="body", align="right", valign="middle", ltr=(i < 2))

# 3–8 · axes ------------------------------------------------------------------
axis(1, "لماذا الملف الجاهز ليس جاهزاً", "المتوسط كما هو في الملف", [
    ("1.1", "احسب متوسط Insulin كما هو في الملف، بدون أي تعديل", "Analyze › Descriptive Statistics › Descriptives"),
    ("1.2", "ما أقل قيمة في Insulin؟ وهل هي ممكنة طبياً؟", "Descriptives › Options › Minimum")],
    "اكتب الرقم ولا تحكم عليه الآن، نرجع له في المحور الثاني.")
axis(2, "القيم المفقودة المكتوبة صفر", "عدّ الأصفار، ثم عرّفها كقيمة مفقودة", [
    ("2.1", "كم حالة قيمة Insulin فيها صفر؟", "Analyze › Descriptive Statistics › Frequencies"),
    ("2.2", "وكم صفر في SkinThickness و BloodPressure و BMI و Glucose؟", "Frequencies"),
    ("2.3", "عرّف الصفر كقيمة مفقودة في الأعمدة الخمسة", "Variable View › Missing › Discrete missing values = 0"),
    ("2.4", "احسب متوسط Insulin وعدد القيم الفعلية (N) من جديد", "Descriptives › Mean, N")])
axis(3, "القيم المتطرفة", "نحذف أم نبقي؟", [
    ("3.1", "ما الوسيط وأعلى قيمة في Insulin؟", "Analyze › Descriptive Statistics › Explore"),
    ("3.2", "كم قيمة في Insulin أكبر من 361؟", "Data › Select Cases › If: Insulin > 361"),
    ("3.3", "الحالة صاحبة أعلى Insulin: كم قيمة Glucose فيها؟", "Data › Sort Cases (Insulin, Descending)"),
    ("3.4", "قرّر: تحذفها أم تعلّمها؟ واكتب السبب في السجل", "Transform › Compute: ins_outlier = (Insulin > 361)")])
axis(4, "فحص الاتساق بين الأعمدة", "اقرأ الصف، مو العمود بس", [
    ("4.1", "كم حالة Glucose فيها 0 بينما Insulin أكبر من 0؟ وما رقمها؟", "Data › Select Cases › If: Glucose = 0 & Insulin > 0"),
    ("4.2", "كم حالة عمرها 22 أو أقل، ومسجّل لها 7 مرات حمل أو أكثر؟", "Data › Select Cases › If: Age <= 22 & Pregnancies >= 7"),
    ("4.3", "لكل حالة: قيمة مفقودة، أم تستحق مراجعة المصدر؟", "اكتب القرار في سجل التنظيف")],
    "هذا المحور يُحل على القيم الخام، قبل تعريف الصفر كقيمة مفقودة.")
axis(5, "Claude", "اطلب، ثم راجع الرد", [
    ("5.1", "هل ذكر Claude الأعمدة الخمسة اللي فيها أصفار مستحيلة؟", "نعم / لا"),
    ("5.2", "هل المجموع اللي ذكره 652 قيمة؟", "نعم / لا"),
    ("5.3", "في الأوامر اللي كتبها: هل حذف أي قيمة متطرفة؟", "المطلوب: لا يحذف"),
    ("5.4", "في فقرة المنهجية: هل عدد الحالات 392، وليس 768؟", "نعم / لا")],
    "الطلب: «أي أعمدة فيها قيم مستحيلة طبياً؟ اكتب أوامر SPSS تعرّفها كمفقودة بدون حذف، وفقرة منهجية مختصرة.»")
axis(6, "سجل التنظيف وحجم العينة", "كم حالة تبقى فعلاً؟", [
    ("6.1", "كم حالة مكتملة في الأعمدة الخمسة بعد التنظيف؟", "Transform › Compute: nmiss = NMISS(Glucose, BloodPressure, SkinThickness, Insulin, BMI)"),
    ("6.2", "كم نسبتها من 768؟", "Analyze › Descriptive Statistics › Frequencies (nmiss)"),
    ("6.3", "عبّ سجل التنظيف في الصفحة التالية", "احفظ ملف الـ Syntax مع السجل")])

# 9 · cleaning log template ----------------------------------------------------
s = new(); header(s, "سجل التنظيف", "نموذج", "كل قرار مكتوب، وكل رقم معدود", rtl=True)
cols = [("الخطوة", 230), ("المتغير", 210), ("القاعدة", 300), ("العدد", 110), ("القرار", 180), ("السبب", 234)]
s.rect(MX, TOP, CW, 52, fill="navy", r=12)
x = RX
for t, w in cols:
    x -= w; s.text(x + 14, TOP, w - 28, 52, t, size=17, weight=700, color="card", align="right", valign="middle")
ex = ["الأصفار ← مفقود", "Insulin", "0 = قيمة مفقودة", "374", "Missing value", "مستحيل طبياً"]
for r in range(7):
    y = TOP + 60 + r * 62
    s.rect(MX, y, CW, 54, fill="cream" if r == 0 else "card", r=10, border=None if r == 0 else "line", bw=1)
    if r == 0:
        x = RX
        for j, (t, w) in enumerate(cols):
            x -= w; s.text(x + 14, y, w - 28, 54, ex[j], size=16, color="ink", weight=700 if j == 3 else 400, align="right", valign="middle")
s.text(MX, TOP + 500, CW, 28, "السطر الأول مثال محلول. عبّ الباقي أثناء الورشة.", size=15, color="body", align="right", valign="middle")

# 10 · deliverable -------------------------------------------------------------
s = new("cover"); header(s, "التسليم", "Project 02", "اللي تسلّمه في آخر الورشة", rtl=True)
s.rect(MX, TOP, 520, 464, fill="navy", r=18)
label(s, MX + 36, TOP + 40, 450, "Deliverable", color="yellow", rtl=True)
s.text(MX + 36, TOP + 90, 450, 300, "ملف ‎.sav‎ نظيف، وملف Syntax، وسجل تنظيف مكتمل فيه عدد الحالات النهائي.", size=26, weight=600, color="card", align="right", lh=1.55)
card(s, MX + 544, TOP, CW - 544, 464)
chk = ["عرّفت الصفر كقيمة مفقودة في الأعمدة الخمسة", "علّمت القيم المتطرفة بدل ما تحذفها", "طبّقت قاعدتي الاتساق على القيم الخام", "راجعت رد Claude بالأرقام المعروفة", "كتبت العددين: 768 في الملف، والحالات المكتملة"]
for i, t in enumerate(chk):
    y = TOP + 40 + i * 82
    s.circle(RX - 60, y + 4, 28, fill="yellow"); s.text(RX - 60, y + 4, 28, 28, "✓", size=14, weight=700, align="center", valign="middle")
    s.text(MX + 580, y, CW - 680, 60, t, size=20, align="right", valign="middle")

N = len(S)
for i, s in enumerate(S, 1):
    if i != 1: footer(s, LABEL, i, N, rtl=True)

OUT = '/tmp/claude-0/work/pro/out'
open(f'{OUT}/tasks_ar.html', 'w').write(html_doc(S, "ملف المهام · Part 02", lang="ar"))
open(f'{OUT}/tasks_ar_pptx.js', 'w').write(pptx_js(S, f'{OUT}/Part02_Tasks_AR.pptx', "ملف المهام · Part 02"))
print("slides", N)
