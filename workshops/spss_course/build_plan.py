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
             ("محور كامل لتنظيف البيانات: ", "لأن أي تحليل على بيانات غير نظيفة يعطي نتائج غير صحيحة."),
             ("شرح مفصّل بمستوى الدراسات العليا: ", "كل اختبار يُشرح بست خطوات: متى أستخدمه، وشروطه، وتطبيقه، وقراءة مخرجاته، وكتابته بنظام APA، وأخطاؤه الشائعة."),
             ("كل اختبار ينتهي بفقرة نتائج: ", "يخرج المشارك بنص جاهز بنظام APA لكل اختبار."),
             ("Claude مساعداً لا بديلاً: ", "يسأل المشارك Claude، ثم يتحقق من كل رقم في SPSS."),
             ("ملفات تمرين بتصحيح ذاتي: ", "ملفات Excel تخبر المشارك فوراً إن كانت إجابته صحيحة أم يراجع خطوته.")]:
    bullet(b, a)


doc.add_page_break()
heading("منهجية الشرح في كل محور")
para("كل اختبار أو أسلوب إحصائي يُشرح بست خطوات ثابتة، حتى يخرج الباحث قادراً على استخدامه في رسالته وليس فقط تشغيله:", False, 11, BODY)
table([["الخطوة", "ماذا يتعلّم الباحث"],
       ["1. متى أستخدمه؟", "نوع سؤال البحث أو الفرضية التي يجيب عنها، ونوع المتغيرات المطلوبة"],
       ["2. الشروط", "ما يجب فحصه قبل الاختبار، وكيف يُفحص في SPSS، وماذا أفعل إن لم يتحقق الشرط"],
       ["3. التطبيق في SPSS", "الخطوات من القوائم على الملف الحقيقي، مع الخيارات المهمة في كل نافذة"],
       ["4. قراءة المخرجات", "أي جدول يُقرأ، وأي رقم يهم، وكيف يُتخذ القرار الإحصائي"],
       ["5. الكتابة بنظام APA", "جدول ونص النتيجة كما يُكتب في فصل النتائج، مع حجم الأثر"],
       ["6. أخطاء شائعة", "أخطاء يقع فيها الباحثون وتلاحظها لجان المناقشة، وكيف تُتجنّب"]], [4.5, 12.5])

heading("محاور الدورة بالتفصيل")
para("ثمانية محاور. كل محور جلسة أو جلستان بحسب مدة الدورة [عدد الساعات]، ولكل محور ملف تمرين بتصحيح ذاتي.", False, 11, BODY)

MODS = [
 ("المحور 1", "الإحصاء للباحث: من سؤال البحث إلى الاختبار المناسب",
  ["دور الإحصاء في البحث العلمي: الإحصاء الوصفي والاستدلالي",
   "أنواع البيانات (كمي ونوعي) ومستويات القياس: اسمي، ترتيبي، فئوي، نسبي",
   "المتغير المستقل والتابع والضابط، وصياغة الفرضيات الصفرية والبديلة",
   "مجتمع الدراسة والعينة: أنواع العينات، وحجم العينة وكيف يُبرَّر في الرسالة",
   "مستوى الدلالة (α)، والقيمة الاحتمالية، وأخطاء النوع الأول والثاني",
   "خريطة اختيار الاختبار: من نوع السؤال ونوع المتغيرات إلى الاختبار المناسب"],
  "خريطة اختيار الاختبار لفرضيات بحث المشارك نفسه"),
 ("المحور 2", "SPSS وتجهيز ملف البيانات",
  ["واجهة SPSS: Data View وVariable View ونافذة المخرجات",
   "تعريف المتغيرات: الاسم، والنوع، وLabels، وValues، وMissing، وMeasure",
   "ترميز الاستبانة: البنود، والمقاييس (ليكرت)، والبنود العكسية",
   "استيراد البيانات من Excel وGoogle Forms وتجهيزها",
   "Transform: حساب الدرجة الكلية والأبعاد بـ Compute، وإعادة الترميز بـ Recode",
   "Data: Sort وSelect Cases وSplit File وMerge Files",
   "حفظ ملف Syntax لكل خطوة، ليكون التحليل قابلاً للمراجعة والتكرار"],
  "ملف SPSS معرَّف بالكامل، مع الدرجات الكلية والأبعاد"),
 ("المحور 3", "تنظيف البيانات قبل التحليل",
  ["القيم المفقودة: كيف تُكتشف، وأنماطها (MCAR وMAR وMNAR)، ومتى يُحذف ومتى يُعوَّض",
   "الأصفار المستحيلة والرموز مثل 99: متى يكون الرقم قيمة ومتى يكون خانة فارغة",
   "القيم الشاذة: Boxplot وz-scores وقاعدة IQR وMahalanobis، والقرار حالة بحالة",
   "الحالات المكررة: Identify Duplicate Cases، ومقارنة النسخ قبل الحذف",
   "فحص الاتساق المنطقي بين الأعمدة (عمر وعدد سنوات خبرة، مثلاً)",
   "سجل التنظيف، وكيف تُكتب فقرة معالجة البيانات في فصل المنهجية"],
  "ملف نظيف + سجل تنظيف + فقرة منهجية جاهزة"),
 ("المحور 4", "الإحصاء الوصفي وفحص التوزيع",
  ["مقاييس النزعة المركزية والتشتت، ومتى نستخدم الوسيط بدل المتوسط",
   "التكرارات والنسب المئوية لوصف خصائص العينة (الجدول الديموغرافي)",
   "الجداول التقاطعية Crosstabs",
   "الرسوم البيانية المناسبة لكل نوع متغير: Bar وPie وHistogram وBoxplot",
   "فحص التوزيع الطبيعي: Shapiro-Wilk وKolmogorov-Smirnov، والالتواء والتفلطح، وQ-Q Plot",
   "قرار: اختبار معلمي أم لامعلمي، وكيف يُبرَّر في الرسالة",
   "تنسيق جداول المخرجات ونقلها إلى Word بنظام APA"],
  "جدول خصائص العينة + جدول وصفي + قرار نوع الاختبار"),
 ("المحور 5", "صدق وثبات أداة الدراسة",
  ["الفرق بين الصدق والثبات، وأنواع كل منهما في الرسائل العلمية",
   "صدق الاتساق الداخلي: ارتباط البند بالبعد وبالدرجة الكلية",
   "الثبات بمعامل ألفا كرونباخ، وقراءة Item-Total Statistics وحذف البنود الضعيفة",
   "التجزئة النصفية Split-Half",
   "مدخل إلى التحليل العاملي الاستكشافي EFA: متى نحتاجه",
   "كتابة فقرة صدق الأداة وثباتها في فصل المنهجية"],
  "جداول الصدق والثبات + فقرة الأداة"),
 ("المحور 6", "اختبار الفروق بين المجموعات",
  ["اختبار (ت) لعينة واحدة، ولعينتين مستقلتين، ولعينتين مرتبطتين",
   "تحليل التباين الأحادي One-Way ANOVA والاختبارات البعدية (Tukey وScheffe وGames-Howell)",
   "حجم الأثر: Cohen's d ومربع إيتا، وكيف يُفسَّر",
   "البدائل اللامعلمية: Mann-Whitney وWilcoxon وKruskal-Wallis",
   "اختبار كاي تربيع Chi-Square للاستقلال، ومعامل Cramér's V",
   "لكل اختبار: الشروط، والتطبيق، وقراءة المخرجات، وفقرة APA، والأخطاء الشائعة"],
  "فقرة نتائج بنظام APA لكل فرضية فروق"),
 ("المحور 7", "العلاقات والتنبؤ",
  ["معامل ارتباط بيرسون وسبيرمان: الاتجاه والقوة والدلالة",
   "الانحدار الخطي البسيط: المعادلة ومعامل التحديد R²",
   "الانحدار الخطي المتعدد: اختيار المتغيرات وطرق الإدخال",
   "شروط الانحدار: الخطية، والتوزيع الطبيعي للبواقي، والتجانس، والتعددية الخطية (VIF)",
   "قراءة جداول Model Summary وANOVA وCoefficients",
   "كتابة نتائج الارتباط والانحدار في جدول ونص بنظام APA"],
  "جدول ونص نتائج الارتباط والانحدار"),
 ("المحور 8", "كتابة فصل النتائج والمشروع الختامي",
  ["هيكل فصل النتائج: من وصف العينة إلى الإجابة عن كل سؤال أو فرضية",
   "تنسيق الجداول والأشكال بنظام APA (الإصدار السابع)",
   "الفرق بين عرض النتائج ومناقشتها",
   "Claude مساعداً: ماذا تطلب منه، وكيف تتحقق من كل رقم في SPSS، وكيف توثّق استخدامه حسب سياسة جامعتك",
   "المشروع الختامي: ملف حقيقي يُنظَّف ويُحلَّل وتُكتب نتائجه، ويُعرض ويُناقش"],
  "فصل نتائج مختصر + ملف Syntax + سجل تنظيف"),
]
for code, title, items, out in MODS:
    p = para("", space=2); p.paragraph_format.space_before = Pt(10)
    run(p, code + " · ", True, 13, ORANGE); run(p, title, True, 13, NAVY)
    for it in items: bullet(it)
    p = para("", space=8); run(p, "المُخرَج: ", True, 11, ORANGE); run(p, out, False, 11, INK)

heading("مواضيع اختيارية متقدّمة")
para("تُضاف حسب مستوى المشاركين، أو في دورة متقدمة لاحقة:", False, 11, BODY)
for x in ["تحليل التباين الثنائي Two-Way ANOVA وتحليل التغاير ANCOVA", "تحليل التباين المتعدد MANOVA", "الانحدار اللوجستي Logistic Regression", "التحليل العاملي التوكيدي CFA ونمذجة المعادلات البنائية SEM", "الاستجابات المتعددة Multiple Response"]:
    bullet(x)

heading("الأنشطة والأدوات المستخدمة")
for x in ["عروض تقديمية لكل محور، مع خطوات SPSS مصوّرة",
          "ملف بيانات حقيقي بصيغتي Excel وSPSS، يُستخدم من أول محور لآخر محور",
          "ملفات تمرين Excel بتصحيح ذاتي لكل محور، ومفتاح إجابات",
          "نماذج جاهزة لفقرات النتائج بنظام APA لكل اختبار",
          "تطبيق مباشر في SPSS مع المدرّبة خطوة بخطوة",
          "تطبيق المشارك على بيانات بحثه الخاص (اختياري)",
          "أسئلة جاهزة لـ Claude لكل محور، مع الأرقام التي يتحقق منها المشارك",
          "مشروع ختامي فردي"]:
    bullet(x)

heading("مدة الدورة ولغة التدريب")
bullet("8 محاور، بمعدل جلسة أو جلستين لكل محور [عدد الساعات وطريقة التقديم].")
bullet("التقديم باللغة العربية، والمصطلحات الإحصائية باللغة الإنجليزية.")
bullet("المتطلبات: جهاز حاسوب مثبّت عليه SPSS (يكفي الإصدار التجريبي)، وحساب Claude.")

heading("طرق التقييم")
for x in ["اختبار قبلي وبعدي لقياس أثر الدورة.",
          "ملفات التمرين في نهاية كل محور بالتصحيح الذاتي.",
          "تقييم المشروع الختامي: صحة التنظيف، واختيار الاختبار وفحص شروطه، ودقة الأرقام، وجودة الكتابة بنظام APA.",
          "شهادة حضور لمن يكمل محاور الدورة."]:
    bullet(x)

doc.save("خطة_دورة_SPSS.docx")
print("saved")
