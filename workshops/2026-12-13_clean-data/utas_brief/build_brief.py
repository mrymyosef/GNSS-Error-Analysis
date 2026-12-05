from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY=RGBColor(0x15,0x2B,0x68); MUT=RGBColor(0x5A,0x60,0x72); WHITE=RGBColor(255,255,255)
INK=RGBColor(0x1B,0x1E,0x2B)
d=Document()
s=d.sections[0]; s.page_width=Cm(21); s.page_height=Cm(29.7)
s.left_margin=s.right_margin=Cm(2); s.top_margin=Cm(1.6); s.bottom_margin=Cm(1.6)
st=d.styles['Normal']; st.font.name='Arial'; st.font.size=Pt(11); st.font.color.rgb=INK
st.element.rPr.rFonts.set(qn('w:cs'),'Arial')
z=OxmlElement('w:szCs'); z.set(qn('w:val'),'22'); st.element.rPr.append(z)
st.paragraph_format.space_after=Pt(4); st.paragraph_format.line_spacing=1.15
W=Cm(17)

def bidi(p):
    p._p.get_or_add_pPr().insert(0,OxmlElement('w:bidi'))
def run(p,t,bold=False,size=None,color=None,rtl=True):
    r=p.add_run(t); r.bold=bold; rPr=r._r.get_or_add_rPr()
    if rtl: rPr.append(OxmlElement('w:rtl'))
    if bold: rPr.append(OxmlElement('w:bCs'))
    if size:
        r.font.size=Pt(size); q=OxmlElement('w:szCs'); q.set(qn('w:val'),str(int(size*2))); rPr.append(q)
    if color is not None: r.font.color.rgb=color
    return r
def para(container,t='',bold=False,size=None,color=None,align=WD_ALIGN_PARAGRAPH.RIGHT,after=4,before=0,rtl=True,first=False):
    p=container.paragraphs[0] if first else container.add_paragraph()
    if rtl: bidi(p)
    p.alignment=align; p.paragraph_format.space_after=Pt(after); p.paragraph_format.space_before=Pt(before)
    if t: run(p,t,bold,size,color,rtl)
    return p
def P(*a,**k): return para(d,*a,**k)
def bottom_border(p,color='D5DAE6'):
    pPr=p._p.get_or_add_pPr(); b=OxmlElement('w:pBdr'); e=OxmlElement('w:bottom')
    for k,v in (('val','single'),('sz','6'),('space','4'),('color',color)): e.set(qn('w:'+k),v)
    b.append(e); pPr.append(b)
def H(t):
    p=P(t,True,14,NAVY,before=10,after=5); bottom_border(p)
def shade(cell,hexc):
    tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd')
    sh.set(qn('w:val'),'clear'); sh.set(qn('w:fill'),hexc); tcPr.append(sh)
def margins(cell,top=100,side=140):
    tcPr=cell._tc.get_or_add_tcPr(); m=OxmlElement('w:tcMar')
    for k,v in (('top',top),('bottom',top),('start',side),('end',side),('left',side),('right',side)):
        e=OxmlElement('w:'+k); e.set(qn('w:w'),str(v)); e.set(qn('w:type'),'dxa'); m.append(e)
    tcPr.append(m)
def borders(t,color='D5DAE6',inside=True,outer=True):
    tblPr=t._tbl.tblPr; b=OxmlElement('w:tblBorders')
    for k in ('top','left','bottom','right','insideH','insideV'):
        e=OxmlElement('w:'+k)
        on=(inside if k.startswith('inside') else outer)
        e.set(qn('w:val'),'single' if on else 'nil'); e.set(qn('w:sz'),'4'); e.set(qn('w:color'),color)
        b.append(e)
    tblPr.append(b)
def table(nrows,widths):
    t=d.add_table(rows=nrows,cols=len(widths)); t.alignment=WD_TABLE_ALIGNMENT.CENTER; t.autofit=False
    t._tbl.tblPr.append(OxmlElement('w:bidiVisual'))
    for j,w in enumerate(widths):
        t.columns[j].width=w
        for c in t.columns[j].cells: c.width=w; margins(c)
    return t
def bullet(t,lead=None):
    p=P(after=3); p.paragraph_format.right_indent=Cm(0.3)
    run(p,'•  ',color=NAVY)
    if lead: run(p,lead+': ',bold=True)
    run(p,t); return p

# ---------- cover band ----------
t=table(1,[W]); borders(t,outer=False,inside=False)
c=t.cell(0,0); shade(c,'152B68'); margins(c,top=200,side=360)
para(c,'ورشة عمل · البيانات المفقودة',size=10,color=RGBColor(0xC9,0xD2,0xEA),first=True,after=4)
para(c,'تحذف الناقص، أو تفهمه؟',True,24,WHITE,after=2)
para(c,'القيم المفقودة في SPSS مع Claude',True,15,RGBColor(0xF2,0xD8,0x7A),after=8)
para(c,'Missing Values · Best AI Tools for Data Analysis: SPSS and Claude, which one is accurate?',size=10,color=RGBColor(0xC9,0xD2,0xEA),rtl=False,align=WD_ALIGN_PARAGRAPH.RIGHT,after=0)
P(after=2)

# ---------- key facts ----------
facts=[('الموعد','يُحدَّد بالاتفاق'),('المدة','35 إلى 45 دقيقة'),('طريقة التقديم','أونلاين عبر Zoom'),('الفئة','طلاب الماجستير والدكتوراه')]
t=table(2,[Cm(4.25)]*4); borders(t,inside=False)
for j,(k,v) in enumerate(facts):
    shade(t.cell(0,j),'EEF1F8'); shade(t.cell(1,j),'EEF1F8')
    para(t.cell(0,j),k,size=9,color=MUT,first=True,after=0,align=WD_ALIGN_PARAGRAPH.CENTER)
    para(t.cell(1,j),v,True,11,NAVY,first=True,after=0,align=WD_ALIGN_PARAGRAPH.CENTER)

# ---------- idea ----------
H('فكرة الورشة')
P('البيانات المفقودة ليست تفصيلاً في التنظيف: طريقة التعامل معها قد تغيّر من يبقى في عينتك.')
P('نكتشف كم الناقص ولماذا هو ناقص في ملف حقيقي، ونختار طريقة معالجة يمكن الدفاع عنها، ونكتب فقرة Methods بالأرقام، ثم نسأل Claude ونراجع إجابته في SPSS.')

# ---------- outcomes (slide 2) ----------
H('مخرجات التعلّم')
t=table(5,[Cm(8.5),Cm(8.5)]); borders(t,inside=False,outer=False)
cols=[('الفهم',['يتعرّف على القيم المفقودة بكل أشكالها','يفرّق بين MCAR و MAR و MNAR','يشرح ماذا يفعل الحذف (Listwise deletion) بالعينة','يعرف لماذا التعويض بالمتوسط فخ']),
      ('التطبيق في SPSS',['يصف كم الناقص وأين يقع','يقارن الحالات التي فيها نقص بالحالات المكتملة','يختار طريقة معالجة ويبرّرها','يكتب فقرة البيانات المفقودة في Methods'])]
for j,(hd,items) in enumerate(cols):
    para(t.cell(0,j),hd,True,11,NAVY,first=True,after=0)
    for i,it in enumerate(items,1):
        p=para(t.cell(i,j),first=True,after=0); run(p,'✓  ',color=NAVY); run(p,it,size=10.5)

# ---------- axes (deck sections) ----------
H('محاور الورشة')
rows=[('1','شكل القيم المفقودة','ليست دائماً خانة فارغة · كم الناقص في كل متغير · الفقد يأتي بأنماط','8 د'),
      ('2','لماذا هي مفقودة؟','MCAR و MAR و MNAR · اختبرها ببياناتك','7 د'),
      ('3','معالجة البيانات المفقودة','الحذف يغيّر عينتك · لماذا التعويض بالمتوسط فخ · اختر طريقة تدافع عنها · التطبيق في SPSS · فقرة Methods','13 د'),
      ('4','اسأل Claude، ثم راجع','اطلب بوضوح، ثم تحقق من الرقم في SPSS','7 د'),
      ('5','تطبيق عملي وأسئلة','تدقيق البيانات المفقودة في ملف حقيقي','10 د')]
t=table(len(rows)+2,[Cm(1.1),Cm(13.6),Cm(2.3)]); borders(t,inside=True,outer=True)
for j,h in enumerate(['#','المحور','الوقت']):
    shade(t.cell(0,j),'152B68'); para(t.cell(0,j),h,True,10.5,WHITE,first=True,after=0,align=WD_ALIGN_PARAGRAPH.CENTER if j!=1 else WD_ALIGN_PARAGRAPH.RIGHT)
for i,(n,ti,sub,m) in enumerate(rows,1):
    para(t.cell(i,0),n,True,11,NAVY,first=True,after=0,align=WD_ALIGN_PARAGRAPH.CENTER)
    para(t.cell(i,1),ti,True,11,first=True,after=1)
    para(t.cell(i,1),sub,size=9.5,color=MUT,after=0)
    para(t.cell(i,2),m,first=True,after=0,align=WD_ALIGN_PARAGRAPH.CENTER)
    for j in range(3): t.cell(i,j).vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
last=len(rows)+1
for j in range(3): shade(t.cell(last,j),'EEF1F8')
para(t.cell(last,1),'المجموع',True,11,first=True,after=0)
para(t.cell(last,2),'45 د',True,10,first=True,after=0,align=WD_ALIGN_PARAGRAPH.CENTER)

# ---------- methods (slides 11-13) ----------
H('طرق المعالجة والتعويض')
bullet('الخيار الافتراضي في SPSS. في ملف الورشة تبقى 392 حالة من 768، والحالات المتبقية أصغر عمراً.','الحذف الكامل (Listwise deletion)')
bullet('يحتفظ بحالات أكثر، لكن كل رقم يُحسب على مجموعة مختلفة.','الحذف الزوجي (Pairwise deletion)')
bullet('المتوسط يبقى 155.5، لكن الانحراف المعياري ينخفض من 118.8 إلى 85.0، والارتباط مع الجلوكوز من 0.58 إلى 0.42. لا يُنصح به في التحليل.','التعويض بالمتوسط (Mean imputation)')
bullet('الأنسب عندما يكون الفقد MAR كما في ملف الورشة، مع إدخال المتغيرات المرتبطة بالفقد مثل العمر.','التعويض المتعدد (Multiple imputation)')
bullet('عند الشك في MNAR: تحليل رئيسي، ثم بيان كيف قد تتغير النتائج.','تحليل الحساسية (Sensitivity analysis)')

# ---------- data ----------
H('ملف التطبيق')
P('ملف عام فيه 768 حالة، اسمه Pima Indians Diabetes Database. لا تُستخدم أي بيانات عملاء.')
pic=P(align=WD_ALIGN_PARAGRAPH.CENTER,after=2); pic.add_run().add_picture('missing_chart.jpg',width=Cm(8.5))
P('نسبة القيم المفقودة في كل متغير من الملف',size=9,color=MUT,align=WD_ALIGN_PARAGRAPH.CENTER)
P('المطلوب من المشاركين: جهاز لابتوب عليه برنامج SPSS.',before=4)

# ---------- presenter ----------
H('مقدّمة الورشة')
t=table(1,[Cm(4.2),Cm(12.8)]); borders(t,inside=False,outer=False)
p=para(t.cell(0,0),first=True,after=0,align=WD_ALIGN_PARAGRAPH.CENTER); p.add_run().add_picture('me.jpg',width=Cm(3.6))
c=t.cell(0,1); c.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
para(c,'مريم البرعي',True,15,NAVY,first=True,after=0)
para(c,'Maryam Alburai · Senior Data Analyst',size=10,color=MUT,rtl=False,align=WD_ALIGN_PARAGRAPH.RIGHT,after=6)
para(c,'محللة بيانات أولى، تعمل مع طلاب الدراسات العليا على التحليل الإحصائي لرسائلهم.',size=10.5,after=3)
para(c,'قدّمت ورشة «Analyse Your Data with Confidence Using SPSS & Claude» مع كرسي الإيسيسكو لأخلاقيات الذكاء الاصطناعي في جامعة التقنية والعلوم التطبيقية (10 نوفمبر 2026).',size=10.5,after=0)

d.save('ورشة_القيم_المفقودة_التفاصيل.docx')
