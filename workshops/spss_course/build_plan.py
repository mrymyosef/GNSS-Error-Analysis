from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1E, 0x3B, 0x8B); INK = RGBColor(0x14, 0x16, 0x2E); BODY = RGBColor(0x4A, 0x4F, 0x63); ORANGE = RGBColor(0xC2, 0x41, 0x0C)
FONT = "Arial"
doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2); s.top_margin = s.bottom_margin = Cm(1.8)
    s._sectPr.append(OxmlElement('w:bidi'))
st = doc.styles['Normal']; st.font.name = FONT; st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn('w:cs'), FONT); st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)

def rtl(p):
    pPr = p._p.get_or_add_pPr(); b = OxmlElement('w:bidi'); pPr.append(b)
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
def run(p, text, bold=False, size=11, color=INK):
    r = p.add_run(text); r.bold = bold; r.font.size = Pt(size); r.font.color.rgb = color; r.font.name = FONT
    rPr = r._r.get_or_add_rPr(); rPr.rFonts.set(qn('w:cs'), FONT)
    cs = OxmlElement('w:rtl'); rPr.append(cs)
    if bold:
        bc = OxmlElement('w:bCs'); rPr.append(bc)
    szcs = OxmlElement('w:szCs'); szcs.set(qn('w:val'), str(size * 2)); rPr.append(szcs)
    return r
def para(text="", bold=False, size=11, color=INK, space=4, center=False):
    p = doc.add_paragraph(); rtl(p)
    if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space)
    if text: run(p, text, bold, size, color)
    return p
def heading(text):
    p = para(text, True, 15, NAVY, space=6); p.paragraph_format.space_before = Pt(12)
    # bottom border
    pPr = p._p.get_or_add_pPr(); bdr = OxmlElement('w:pBdr'); b = OxmlElement('w:bottom')
    for k, v in (('val', 'single'), ('sz', '8'), ('space', '2'), ('color', 'F7C948')): b.set(qn('w:' + k), v)
    bdr.append(b); pPr.append(bdr)
def bullet(text, bold_prefix=None):
    p = doc.add_paragraph(); rtl(p); p.paragraph_format.space_after = Pt(3); p.paragraph_format.right_indent = Cm(0.4)
    run(p, "■  ", False, 7, RGBColor(0xF7, 0xC9, 0x48))
    if bold_prefix: run(p, bold_prefix, True)
    run(p, text)
def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexcolor); tcPr.append(sh)
def table(rows, widths, header=True):
    t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = t._tbl.tblPr; bv = OxmlElement('w:bidiVisual'); tblPr.append(bv)
    t.autofit = False
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    tw = OxmlElement('w:tblW'); tw.set(qn('w:w'), str(int(sum(widths) * 567))); tw.set(qn('w:type'), 'dxa'); tblPr.append(tw)
    grid = t._tbl.tblGrid
    for gc, w in zip(grid.findall(qn('w:gridCol')), widths): gc.set(qn('w:w'), str(int(w * 567)))
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.width = Cm(widths[j]); c.text = ""
            lines = val if isinstance(val, list) else [val]
            for k, line in enumerate(lines):
                p = c.paragraphs[0] if k == 0 else c.add_paragraph(); rtl(p); p.paragraph_format.space_after = Pt(1)
                if header and i == 0:
                    run(p, line, True, 11, RGBColor(0xFF, 0xFF, 0xFF))
                elif isinstance(val, list) and k > 0:
                    run(p, "• " + line, False, 10.5)
                else:
                    run(p, line, j == 0 or (isinstance(val, list) and k == 0), 10.5, NAVY if j == 0 else INK)
            if header and i == 0: shade(c, "1E3B8B")
            elif j == 0: shade(c, "EEF2FC")
    doc.add_paragraph()
    return t

# ---------- Title ----------
para("دورة SPSS من الصفر للاحتراف", True, 24, INK, 2, center=True)
para("تنظيف البيانات · التحليل الإحصائي · كتابة النتائج · مع Claude", True, 13, ORANGE, 2, center=True)
para("المدرّبة: Maryam Alburai · Senior Data Analyst · ‎@mrym_data", False, 11, BODY, 10, center=True)

heading("الهدف العام للدورة")
para("تهدف الدورة إلى تمكين المشاركين من تحليل بيانات أبحاثهم في برنامج SPSS بدقة، بدءاً من تنظيف البيانات وتجهيزها، مروراً باختيار الاختبار الإحصائي المناسب وتفسير نتائجه، وانتهاءً بكتابة فصل النتائج وفق نظام APA. ويتعلّم المشارك كيف يستخدم Claude مساعداً في المراجعة والكتابة، مع التحقق من كل رقم في SPSS.")

heading("أهداف الدورة")
para("يُتوقع في نهاية الدورة أن يتمكن المشارك من:")
for x in ["فهم المفاهيم الأساسية في الإحصاء وأنواع البيانات والمتغيرات والعينات.",
          "إدخال البيانات في SPSS واستيرادها من Excel وتعريف المتغيرات بشكل صحيح.",
          "تنظيف البيانات قبل التحليل: القيم المفقودة، والأصفار المستحيلة، والقيم الشاذة، والحالات المكررة، وتوثيق ذلك في سجل تنظيف.",
          "إجراء التحليل الوصفي وعرض البيانات في جداول ورسوم بيانية.",
          "فحص شروط الاختبارات واختيار الاختبار المعلمي أو اللامعلمي المناسب.",
          "اختبار الفرضيات وتفسير القيمة الاحتمالية وحجم الأثر.",
          "كتابة النتائج بنظام APA بلغة علمية واضحة.",
          "استخدام Claude في المراجعة والكتابة، والتحقق من مخرجاته في SPSS."]:
    bullet(x)

heading("الفئة المستهدفة")
table([["طلبة الدراسات العليا", "الباحثون", "أعضاء هيئة التدريس"],
       ["المعلمون", "العاملون في القطاع الصحي", "كل من يحلل بيانات استبانات أو تجارب"]], [5.5, 5.5, 5.5], header=False)

heading("ما يميّز الدورة")
for a, b in [("ملف بيانات حقيقي واحد طوال الدورة: ", "قاعدة بيانات صحية عامة (768 حالة)، يرى فيها المشارك بياناته تُنظَّف وتُحلَّل خطوة بخطوة."),
             ("يوم كامل لتنظيف البيانات: ", "لأن أي تحليل على بيانات غير نظيفة يعطي نتائج غير صحيحة."),
             ("كل اختبار ينتهي بفقرة نتائج: ", "يخرج المشارك بنص جاهز بنظام APA لكل اختبار."),
             ("Claude مساعداً لا بديلاً: ", "يسأل المشارك Claude، ثم يتحقق من كل رقم في SPSS."),
             ("ملفات تمرين بتصحيح ذاتي: ", "ملفات Excel تخبر المشارك فوراً إن كانت إجابته صحيحة أم يراجع خطوته.")]:
    bullet(b, a)

doc.add_page_break()
heading("محاور الدورة")
table([
 ["اليوم", "المواضيع", "المُخرَج العملي"],
 [["اليوم الأول", "أساسيات الإحصاء وSPSS"],
  ["مفاهيم الإحصاء الأساسية: الوصفي والاستدلالي", "أنواع البيانات (Qualitative vs. Quantitative) ومستويات القياس", "أنواع المتغيرات والعينات", "الفرضيات الإحصائية (H0 وH1)", "واجهة SPSS: Data View وVariable View", "تعريف المتغيرات: Labels وValues وMissing وMeasure", "استيراد البيانات من Excel وتجهيزها", "Data: Sort Cases وSelect Cases وSplit File وMerge Files"],
  ["ملف SPSS معرَّف بالكامل وجاهز للتنظيف"]],
 [["اليوم الثاني", "تنظيف البيانات"],
  ["القيم المفقودة: اكتشافها، وأنماطها، وطرق التعامل معها", "الأصفار المستحيلة: متى يكون الصفر قيمة ومتى يكون خانة فارغة", "القيم الشاذة: Boxplot وz-scores وقاعدة IQR، والقرار حالة بحالة", "الحالات المكررة: Identify Duplicate Cases", "Transform: Compute Variable وRecode into Same/Different Variables", "سجل التنظيف وكتابة فقرة المنهجية"],
  ["ملف نظيف + سجل تنظيف + فقرة منهجية"]],
 [["اليوم الثالث", "الإحصاء الوصفي والرسوم"],
  ["مقاييس النزعة المركزية: Mean وMedian وMode", "مقاييس التشتت: Standard Deviation وVariance وIQR", "الجداول التكرارية Frequencies والجداول التقاطعية Crosstabs", "الرسوم البيانية: Bar وPie وHistogram وBoxplot", "تعديل جداول المخرجات ونسخها إلى Word", "ثبات الاستبانة: Cronbach's Alpha", "فحص التوزيع الطبيعي: Shapiro-Wilk وQ-Q Plot"],
  ["جدول وصفي بنظام APA + قرار: اختبار معلمي أم لامعلمي"]],
 [["اليوم الرابع", "اختبار الفرضيات"],
  ["القيمة الاحتمالية (p-value) وحجم الأثر (Effect Size)", "اختبار (ت) لعينة واحدة One-Sample T-Test", "اختبار (ت) لعينتين مستقلتين Independent Samples T-Test", "اختبار (ت) لعينتين مرتبطتين Paired Samples T-Test", "تحليل التباين الأحادي One-Way ANOVA والاختبارات البعدية Post-Hoc", "اختبار كاي تربيع Chi-Square", "البدائل اللامعلمية: Mann-Whitney وWilcoxon وKruskal-Wallis"],
  ["فقرة نتائج بنظام APA لكل اختبار"]],
 [["اليوم الخامس", "العلاقات وكتابة النتائج"],
  ["معامل ارتباط بيرسون Pearson وسبيرمان Spearman", "الانحدار الخطي البسيط Simple Regression", "الانحدار الخطي المتعدد Multiple Regression وشروطه", "كتابة فصل النتائج بنظام APA", "Claude في المراجعة: ماذا تطلب منه، وماذا تراجع بعده", "المشروع الختامي: تنظيف وتحليل وكتابة على ملف حقيقي"],
  ["فصل نتائج مختصر + ملف Syntax + سجل تنظيف"]],
], [3.2, 9.6, 4.2])

heading("مواضيع اختيارية متقدّمة")
para("تُضاف حسب مستوى المشاركين أو في دورة متقدمة لاحقة:", False, 11, BODY)
for x in ["تحليل التباين الثنائي Two-Way ANOVA", "تحليل التباين المتعدد MANOVA", "الاستجابات المتعددة Multiple Response", "الانحدار اللوجستي Logistic Regression"]:
    bullet(x)

heading("الأنشطة والأدوات المستخدمة")
for x in ["عروض تقديمية لكل محور (مرفقة بشرح الخطوات في SPSS)",
          "ملف بيانات حقيقي بصيغتي Excel وSPSS",
          "ملفات تمرين Excel بتصحيح ذاتي لكل محور، ومفتاح إجابات",
          "تطبيق مباشر في SPSS مع المدرّبة خطوة بخطوة",
          "أسئلة جاهزة لـ Claude لكل محور، مع الأرقام التي يتحقق منها المشارك",
          "دراسات حالة من أبحاث صحية وتربوية",
          "مشروع ختامي فردي"]:
    bullet(x)

heading("عدد الأيام ولغة التدريب")
bullet("5 أيام تدريبية.")
bullet("التقديم باللغة العربية، والمصطلحات الإحصائية باللغة الإنجليزية.")
bullet("المتطلبات: جهاز حاسوب مثبّت عليه SPSS (يكفي الإصدار التجريبي)، وحساب Claude.")

heading("طرق التقييم")
for x in ["اختبار قبلي وبعدي لقياس أثر الدورة.",
          "ملفات التمرين اليومية بالتصحيح الذاتي.",
          "تقييم المشروع الختامي: صحة التنظيف، واختيار الاختبار، ودقة الأرقام، وجودة الكتابة.",
          "شهادة حضور لمن يكمل أيام الدورة الخمسة."]:
    bullet(x)

doc.save("خطة_دورة_SPSS.docx")
print("saved")
