"""One Excel file per topic: start · tasks (with self-check) · data · cleaning log. Plus one answer key for the trainer."""
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule

OUT = '/tmp/claude-0/work/pro/out/xlsx'; import os; os.makedirs(OUT, exist_ok=True)
data = pd.read_csv('/home/user/GNSS-Error-Analysis/diabetes_cleaning/code_posts/diabetes.csv'); data.insert(0, 'CaseID', range(1, 769))
practice = pd.read_csv('/tmp/claude-0/work/dup/diabetes_practice.csv')

NAVY, INK, CREAM, INPUT, GREY, LIGHT, RUST, GREEN = "1E3B8B", "14162E", "FBF1C7", "FFF4B8", "5B6275", "E4EAFA", "9A3412", "1E7B3A"
F = lambda **k: Font(name="Arial", **k); fill = lambda c: PatternFill("solid", fgColor=c)
thin = Side(style="thin", color="D9DDEA"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
R = Alignment(horizontal="right", vertical="center", wrap_text=True, readingOrder=2)
C = Alignment(horizontal="center", vertical="center", wrap_text=True)
L = Alignment(horizontal="left", vertical="center", wrap_text=True)

# (no, section, task, SPSS path, answer, tolerance, format)   tolerance None = free text
TOPICS = {
 "01": ("القيم المفقودة", "Missing Values", "كم مفقود، ولماذا، وكيف تتعامل معه وتكتبه في المنهجية.", [
   ("1", "وصف الفقد", "عرّف الصفر كقيمة مفقودة في الأعمدة الخمسة. كم قيمة صارت مفقودة؟", "Variable View › Missing › Discrete missing values = 0", 652, 0, "0"),
   ("2", "وصف الفقد", "كم قيمة مفقودة في Insulin؟", "Analyze › Descriptive Statistics › Frequencies", 374, 0, "0"),
   ("3", "وصف الفقد", "كم قيمة مفقودة في SkinThickness؟", "Frequencies", 227, 0, "0"),
   ("4", "وصف الفقد", "كم صف فيه قيمة مفقودة واحدة على الأقل؟", "Compute nmiss = NMISS(Glucose, BloodPressure, SkinThickness, Insulin, BMI)", 376, 0, "0"),
   ("5", "وصف الفقد", "كم حالة ينقصها SkinThickness وInsulin فقط (أكثر نمط)؟", "Crosstabs: MISSING(SkinThickness) × MISSING(Insulin)", 192, 0, "0"),
   ("6", "سبب الفقد", "متوسط العمر للحالات اللي Insulin فيها مفقود", "Compute ins_miss = MISSING(Insulin) · Means by ins_miss", 35.8, 0.1, "0.0"),
   ("7", "سبب الفقد", "متوسط العمر للحالات اللي Insulin فيها موجود", "Means by ins_miss", 30.8, 0.1, "0.0"),
   ("8", "سبب الفقد", "نسبة المصابين بالسكري بين مفقودي Insulin (%)", "Crosstabs: ins_miss × Outcome · Row %", 0.369, 0.002, "0.0%"),
   ("9", "المعالجة", "كم حالة مكتملة في الأعمدة الخمسة؟", "Select Cases: nmiss = 0", 392, 0, "0"),
   ("10", "المعالجة", "متوسط عمر الحالات المكتملة", "Descriptives · Age", 30.9, 0.1, "0.0"),
   ("11", "المعالجة", "عوّض Insulin المفقود بالمتوسط. كم الانحراف المعياري الجديد؟", "Transform › Replace Missing Values › Series mean", 85.0, 0.1, "0.0"),
   ("12", "التقرير", "اكتب فقرة المنهجية في أربع جمل", "الترميز · الكمية · الارتباط · العدد النهائي", None, None, "@")]),
 "02": ("القيم المتطرفة", "Outliers", "اكتشف القيم المتطرفة، وقرّر ماذا تفعل بها، وأثبت أن نتيجتك ثابتة.", [
   ("1", "متغير واحد", "ابدأ بتعريف الصفر كقيمة مفقودة. ما وسيط Insulin؟", "Analyze › Descriptive Statistics › Explore", 125, 0, "0"),
   ("2", "متغير واحد", "الربيعي الأول (Q1) لـ Insulin", "Explore › Statistics › Percentiles", 76.25, 0.5, "0.00"),
   ("3", "متغير واحد", "الربيعي الثالث (Q3) لـ Insulin", "Explore › Statistics › Percentiles", 190, 0.5, "0"),
   ("4", "متغير واحد", "كم قيمة Insulin فوق الحد 360.6؟", "Data › Select Cases › If: Insulin > 360.6", 24, 0, "0"),
   ("5", "متغير واحد", "كم قيمة |z| > 3.29 في Insulin؟", "Descriptives › Save standardized values as variables", 5, 0, "0"),
   ("6", "متغير واحد", "كم قيمة |z| > 3.29 في BloodPressure؟", "Descriptives › Save standardized values", 5, 0, "0"),
   ("7", "تركيبات", "كم حالة مسافة Mahalanobis فيها أكبر من 20.52؟", "Regression › Linear › Save › Mahalanobis", 7, 0, "0"),
   ("8", "تركيبات", "ما رقم الحالة (CaseID) صاحبة أعلى مسافة؟", "Data › Sort Cases (MAH_1, Descending)", 14, 0, "0"),
   ("9", "القرار", "معامل الارتباط بين Glucose وInsulin مع كل الحالات", "Analyze › Correlate › Bivariate", 0.581, 0.005, "0.000"),
   ("10", "القرار", "معامل الارتباط نفسه بدون الـ24 قيمة", "Select Cases: Insulin <= 360.6", 0.559, 0.005, "0.000"),
   ("11", "القرار", "التواء Insulin بعد أخذ اللوغاريتم", "Compute ln_ins = LN(Insulin) · Descriptives › Skewness", -0.11, 0.02, "0.00"),
   ("12", "القرار", "الحالة 446: Skin 63 مع Insulin 14. وش قرارك ولماذا؟", "تُحذف؟ تُبقى؟ تُراجع؟", None, None, "@")]),
 "03": ("الأصفار المستحيلة", "Impossible Zeros", "بعض الأصفار قيم حقيقية، وبعضها معناه «ما انقاس». فرّق بينها قبل أي حساب.", [
   ("1", "أين الأصفار", "كم صفر في Insulin؟", "Analyze › Descriptive Statistics › Frequencies", 374, 0, "0"),
   ("2", "أين الأصفار", "كم صفر في SkinThickness؟", "Frequencies", 227, 0, "0"),
   ("3", "أين الأصفار", "كم صفر في الأعمدة الخمسة كلها؟", "Glucose · BloodPressure · SkinThickness · Insulin · BMI", 652, 0, "0"),
   ("4", "أين الأصفار", "كم امرأة عدد مرات حملها 0؟ (صفر صحيح، لا تغيّره)", "Frequencies · Pregnancies", 111, 0, "0"),
   ("5", "المعالجة", "متوسط Insulin مع الأصفار", "Descriptives", 79.8, 0.1, "0.0"),
   ("6", "المعالجة", "متوسط Insulin بعد تعريف الصفر كقيمة مفقودة", "Variable View › Missing › 0 · Descriptives", 155.5, 0.1, "0.0"),
   ("7", "المعالجة", "عدد القيم الفعلية (N) في Insulin بعد التعريف", "Descriptives › N", 394, 0, "0"),
   ("8", "التوثيق", "اكتب جملة المنهجية عن الأصفار", "ورقة «سجل التنظيف»", None, None, "@")]),
 "04": ("القيم المكررة", "Duplicate Cases", "نفس الحالة مُدخلة مرتين تكبّر العينة. اكتشف النسخ، وقارنها، ثم قرّر.", [
   ("1", "اكتشاف التكرار", "كم صف في الملف التدريبي؟", "ورقة «البيانات»", 779, 0, "0"),
   ("2", "اكتشاف التكرار", "كم صف إضافي يتكرر فيه CaseID؟", "Data › Identify Duplicate Cases · Match: CaseID", 9, 0, "0"),
   ("3", "اكتشاف التكرار", "كم صف إضافي قيمه متطابقة (بدون CaseID)؟", "Identify Duplicate Cases · Match: كل المتغيرات ما عدا CaseID", 8, 0, "0"),
   ("4", "اكتشاف التكرار", "كم نسخة مطابقة تماماً (نفس CaseID ونفس القيم)؟", "Match: كل المتغيرات مع CaseID", 6, 0, "0"),
   ("5", "القرار", "كم حالة نسختاها مختلفتان في قيمة واحدة؟", "قارن النسختين لكل CaseID مكرر", 3, 0, "0"),
   ("6", "القرار", "الحالة 77: أكبر قيمة BMI مسجّلة لها", "Data › Select Cases · CaseID = 77", 42.6, 0.05, "0.0"),
   ("7", "القرار", "كم صف يبقى بعد التنظيف؟", "احذف النسخ الزائدة بعد المراجعة", 768, 0, "0"),
   ("8", "التوثيق", "اكتب في سجل التنظيف قرارك لكل نوع من التكرار", "ورقة «سجل التنظيف»", None, None, "@")])}

def data_sheet(wb, name, df, note):
    ws = wb.create_sheet(name)
    for j, h in enumerate(df.columns):
        c = ws.cell(1, j + 1, h); c.font = F(bold=True, color="FFFFFF"); c.fill = fill(NAVY); c.alignment = C
        ws.column_dimensions[chr(65 + j)].width = 24 if h == "DiabetesPedigreeFunction" else 14
    for i, row in enumerate(df.itertuples(index=False)):
        for j, v in enumerate(row):
            c = ws.cell(i + 2, j + 1, v.item() if hasattr(v, "item") else v); c.font = F(size=11)
            c.number_format = {"BMI": "0.0", "DiabetesPedigreeFunction": "0.000"}.get(df.columns[j], "0")
    ws.freeze_panes = "B2"; ws.auto_filter.ref = f"A1:J{len(df) + 1}"
    ws.cell(1, 12, note).font = F(size=10, italic=True, color=GREY)
    ws.column_dimensions["L"].width = 70

def log_sheet(wb):
    g = wb.create_sheet("سجل التنظيف"); g.sheet_view.rightToLeft = True; g.sheet_view.showGridLines = False
    cols = ["#", "الخطوة", "المتغير", "القاعدة", "العدد", "القرار", "السبب", "أمر SPSS (من زر Paste)"]
    for col, wd in zip("ABCDEFGHI", [3, 5, 20, 18, 26, 10, 18, 30, 40]): g.column_dimensions[col].width = wd
    g.merge_cells("B2:I2"); g["B2"] = "سجل التنظيف · كل قرار مكتوب، وكل رقم معدود"; g["B2"].font = F(bold=True, size=16, color=NAVY); g["B2"].alignment = R
    for j, h in enumerate(cols):
        c = g.cell(4, j + 2, h); c.font = F(bold=True, color="FFFFFF"); c.fill = fill(NAVY); c.alignment = C; c.border = BOX
    ex = [1, "مثال: الأصفار ← مفقود", "Insulin", "0 = قيمة مفقودة", 374, "Missing value", "مستحيل طبياً", "MISSING VALUES Insulin (0)."]
    for j, v in enumerate(ex):
        c = g.cell(5, j + 2, v); c.fill = fill(CREAM); c.font = F(size=11, italic=True); c.border = BOX; c.alignment = L if j == 7 else (C if j in (0, 4) else R)
    for i in range(10):
        r = 6 + i
        for j in range(8):
            c = g.cell(r, j + 2); c.border = BOX; c.font = F(size=11); c.alignment = L if j == 7 else (C if j in (0, 4) else R)
            if j: c.fill = fill(INPUT)
        g.cell(r, 2, i + 2); g.row_dimensions[r].height = 30
    g.row_dimensions[5].height = 30

def topic_book(code, key=False):
    ar, en, sub, tasks = TOPICS[code]
    wb = Workbook(); s = wb.active; s.title = "ابدأ هنا"; s.sheet_view.rightToLeft = True; s.sheet_view.showGridLines = False
    s.column_dimensions["A"].width = 3; s.column_dimensions["B"].width = 100
    lines = [(f"{ar} · {en}", F(bold=True, size=20, color=NAVY)), (sub, F(size=13, color=GREY)), ("", None),
             ("كل شيء في هذا الملف", F(bold=True, size=14, color=INK)),
             ("ورقة «المهام»: اكتب إجابتك في الخانة الصفراء، وعمود «تحقق» يقول لك إذا الرقم صحيح.", F(size=12)),
             ("ورقة «البيانات»: الملف العام Pima Indians Diabetes Database، 768 حالة." , F(size=12))]
    if code == "04":
        lines[-1] = ("ورقة «البيانات»: نسخة تدريبية من الملف العام أُضيف لها 11 صفاً مكرراً عمداً (779 صفاً). لا تُستخدم للتحليل أو النشر.", F(size=12, color=RUST))
    lines += [("ورقة «سجل التنظيف»: اكتب فيها كل قرار تتخذه.", F(size=12)), ("", None),
              ("الطريقة", F(bold=True, size=14, color=INK)),
              ("1. افتح ورقة البيانات في SPSS: File › Import Data › Excel، واختر الورقة.", F(size=12)),
              ("2. احفظ نسخة باسم جديد، وخلّ الملف الأصلي كما هو.", F(size=12)),
              ("3. في كل نافذة اضغط Paste بدل OK، واحفظ ملف الـ Syntax.", F(size=12)),
              ("4. حل المهام بالترتيب.", F(size=12)), ("", None),
              ("Maryam Alburai · Senior Data Analyst · بيانات عامة منشورة (Smith et al., 1988)", F(size=10, color=GREY))]
    if key: lines.insert(0, ("مفتاح الإجابات · للمدرّبة فقط", F(bold=True, size=14, color=RUST)))
    for i, (t, f) in enumerate(lines):
        if t: c = s.cell(2 + i, 2, t); c.font = f; c.alignment = R
    # tasks
    w = wb.create_sheet("المهام"); w.sheet_view.rightToLeft = True; w.sheet_view.showGridLines = False
    for col, wd in zip("ABCDEFGH", [3, 6, 24, 58, 50, 16, 16, 10]): w.column_dimensions[col].width = wd
    w.merge_cells("B2:G2"); w["B2"] = f"المهام · {ar}"; w["B2"].font = F(bold=True, size=18, color=NAVY); w["B2"].alignment = R
    for j, h in enumerate(["#", "القسم", "المهمة", "المسار في SPSS", "إجابتك", "تحقق"]):
        c = w.cell(4, j + 2, h); c.font = F(bold=True, color="FFFFFF"); c.fill = fill(NAVY); c.alignment = C; c.border = BOX
    for i, (n, sec, t, path, ans, tol, fmt) in enumerate(tasks):
        r = 5 + i
        vals = [n, sec, t, path, (ans if key else None), None]
        for j, v in enumerate(vals):
            c = w.cell(r, j + 2, v); c.border = BOX; c.font = F(size=11, color=GREY) if j == 3 else F(size=11)
            c.alignment = C if j in (0, 4, 5) else (L if j == 3 else R)
        a = w.cell(r, 6); a.fill = fill(INPUT); a.number_format = fmt
        if key and ans is None: a.value = "انظر العرض"
        if ans is not None:
            w.cell(r, 8, ans).number_format = fmt
            v = f'IF(F{r}>1,F{r}/100,F{r})' if fmt == "0.0%" else f'F{r}'
            w.cell(r, 7).value = f'=IF(F{r}="","",IF(ISNUMBER(F{r}),IF(ABS({v}-H{r})<={tol},"✓ صحيح","↺ راجع خطوتك"),"اكتب رقماً"))'
        else:
            w.cell(r, 7).value = "—"
        w.row_dimensions[r].height = 36
    w.column_dimensions["H"].hidden = True
    last = 4 + len(tasks)
    w.conditional_formatting.add(f"G5:G{last}", FormulaRule(formula=['LEFT(G5,1)="✓"'], font=Font(name="Arial", bold=True, color=GREEN)))
    w.conditional_formatting.add(f"G5:G{last}", FormulaRule(formula=['LEFT(G5,1)="↺"'], font=Font(name="Arial", bold=True, color=RUST)))
    w.freeze_panes = "A5"
    if code == "04":
        data_sheet(wb, "البيانات", practice, "TRAINING COPY · 11 duplicate rows added on purpose · not for analysis or publication")
    else:
        data_sheet(wb, "البيانات", data, "Pima Indians Diabetes Database · 768 cases · public data · zeros kept as in the original file")
    log_sheet(wb)
    for ws in wb.worksheets:
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.active = 1
    return wb

for code in TOPICS:
    topic_book(code).save(f"{OUT}/{code}_exercise.xlsx")
    topic_book(code, key=True).save(f"{OUT}/{code}_key.xlsx")
print("ok")
