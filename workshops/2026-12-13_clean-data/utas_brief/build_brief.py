from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY=RGBColor(0x15,0x2B,0x68); MUT=RGBColor(0x55,0x5B,0x6E)
d=Document()
s=d.sections[0]; s.page_width=Cm(21); s.page_height=Cm(29.7)
for m in ('left_margin','right_margin'): setattr(s,m,Cm(2.2))
s.top_margin=s.bottom_margin=Cm(2)
st=d.styles['Normal']; st.font.name='Arial'; st.font.size=Pt(12)
st.element.rPr.rFonts.set(qn('w:cs'),'Arial')
szcs=OxmlElement('w:szCs'); szcs.set(qn('w:val'),'24'); st.element.rPr.append(szcs)

def rtl_par(p):
    pPr=p._p.get_or_add_pPr(); b=OxmlElement('w:bidi'); pPr.insert(0,b)
    p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
def run(p,t,bold=False,size=None,color=None):
    r=p.add_run(t); r.bold=bold
    rPr=r._r.get_or_add_rPr(); x=OxmlElement('w:rtl'); rPr.append(x)
    if bold: rPr.append(OxmlElement('w:bCs'))
    if size:
        r.font.size=Pt(size); z=OxmlElement('w:szCs'); z.set(qn('w:val'),str(int(size*2))); rPr.append(z)
    if color: r.font.color.rgb=color
    return r
def P(t='',bold=False,size=None,color=None,after=6,align=None):
    p=d.add_paragraph(); rtl_par(p); p.paragraph_format.space_after=Pt(after)
    if align: p.alignment=align
    if t: run(p,t,bold,size,color)
    return p
def H(t): 
    p=P(t,True,15,NAVY,after=4); p.paragraph_format.space_before=Pt(14)
def bullet(t):
    p=P('• '+t,after=3); p.paragraph_format.right_indent=Cm(0.4)
def shade(cell,hexc):
    tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd')
    sh.set(qn('w:val'),'clear'); sh.set(qn('w:fill'),hexc); tcPr.append(sh)
def table(rows,widths,header=True):
    t=d.add_table(rows=len(rows),cols=len(rows[0])); t.style='Table Grid'
    t.alignment=WD_TABLE_ALIGNMENT.CENTER
    t.autofit=False
    for j,w in enumerate(widths): t.columns[j].width=w
    tblPr=t._tbl.tblPr; bv=OxmlElement('w:bidiVisual'); tblPr.append(bv)
    for i,row in enumerate(rows):
        for j,val in enumerate(row):
            c=t.cell(i,j); c.width=widths[j]; c.text=''
            p=c.paragraphs[0]; rtl_par(p); p.paragraph_format.space_after=Pt(2)
            hd= header and i==0
            run(p,val,bold=hd or (not header and j==0),size=11,color=RGBColor(255,255,255) if hd else None)
            if hd: shade(c,'152B68')
            elif not header and j==0: shade(c,'EEF1F8')
    return t

P('ورشة عمل',size=11,color=MUT,after=0)
P('تحذف الناقص، أو تفهمه؟ القيم المفقودة في SPSS مع Claude',True,20,NAVY,after=2)
p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.RIGHT; p.paragraph_format.space_after=Pt(12)
r=p.add_run('Best AI Tools for Data Analysis: SPSS and Claude, which one is accurate?'); r.font.size=Pt(12); r.font.color.rgb=MUT

table([
 ['الموعد','يُحدَّد بالاتفاق'],
 ['المدة','ساعة واحدة (60 دقيقة)'],
 ['طريقة التقديم','أونلاين عبر Zoom'],
 ['الفئة المستهدفة','طلاب الماجستير والدكتوراه والباحثون الذين يحللون بياناتهم في SPSS'],
 ['مقدّمة الورشة','مريم البرعي (Maryam Alburai)، محللة بيانات أولى (Senior Data Analyst)'],
],[Cm(4.2),Cm(12.4)],header=False)

H('فكرة الورشة')
P('القيم المفقودة لا تظهر دائماً كخانة فارغة. كثيراً ما تُكتب صفراً أو 99، فيحسبها SPSS كقيمة حقيقية دون أي تحذير.')
P('وحتى بعد اكتشافها، طريقة التعامل معها تغيّر النتائج: حذف كل صف ناقص يغيّر العينة، والتعويض بالمتوسط يضعف العلاقات بين المتغيرات.')
P('في هذه الورشة نكتشف القيم المفقودة في ملف حقيقي، ونصفها، ونختار طريقة معالجة يمكن الدفاع عنها، ثم نستخدم Claude لنفس الخطوات ونراجع ما يخرجه.')

H('مخرجات التعلّم')
P('في نهاية الورشة يستطيع المشارك أن:',after=3)
for t in ['يكتشف القيم المفقودة بكل أشكالها: الخانة الفارغة، والأكواد، والأصفار.',
          'يصف كم القيم المفقودة وأين تقع، ويقرأ أنماطها.',
          'يفرّق بين MCAR و MAR و MNAR، ويختبر ارتباط الفقد بمتغيرات أخرى.',
          'يشرح ماذا يفعل الحذف (Listwise deletion) بالعينة، ولماذا التعويض بالمتوسط فخ.',
          'يعرف ماذا يطلب من Claude، وماذا يراجع في إجابته قبل أن يعتمدها.',
          'يكتب فقرة البيانات المفقودة في قسم Methods بالأرقام.']: bullet(t)

H('محاور الورشة')
table([['#','المحور','الوقت'],
 ['1','القيم المفقودة المتخفية: الفراغ، والأكواد، والأصفار','10 دقائق'],
 ['2','كم الناقص وأين؟ النسب والأنماط','10 دقائق'],
 ['3','لماذا هي مفقودة؟ MCAR و MAR و MNAR','10 دقائق'],
 ['4','طرق المعالجة وكلفة كل طريقة','10 دقائق'],
 ['5','ماذا تطلب من Claude، وماذا تراجع بعده','10 دقائق'],
 ['6','فقرة البيانات المفقودة في Methods، ثم الأسئلة','10 دقائق'],
 ['','المجموع','60 دقيقة']],[Cm(1.2),Cm(11.4),Cm(4)])

H('ملف التطبيق')
P('كل الأمثلة على ملف عام واحد فيه 768 حالة، اسمه Pima Indians Diabetes Database. لا تُستخدم أي بيانات عملاء.')
P('مثال من الملف: قيمة الإنسولين مفقودة في 48.7% من الحالات، والحالات المكتملة في كل القياسات 392 فقط من 768.')
pic=P(align=WD_ALIGN_PARAGRAPH.CENTER); pic.add_run().add_picture('missing_chart.jpg',width=Cm(9))
P('نسبة القيم المفقودة في كل متغير من الملف',size=10,color=MUT,align=WD_ALIGN_PARAGRAPH.CENTER)

H('المطلوب من المشاركين')
bullet('جهاز لابتوب عليه برنامج SPSS.')
bullet('ملف التمرين يُرسل قبل الورشة.')

H('مقدّمة الورشة')
pic=P(align=WD_ALIGN_PARAGRAPH.CENTER); pic.add_run().add_picture('me.jpg',width=Cm(4.2))
P('مريم البرعي',True,14,NAVY,after=0,align=WD_ALIGN_PARAGRAPH.CENTER)
p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(8)
r=p.add_run('Maryam Alburai · Senior Data Analyst'); r.font.size=Pt(11); r.font.color.rgb=MUT
P('محللة بيانات أولى، تعمل مع طلاب الدراسات العليا على التحليل الإحصائي لرسائلهم باستخدام SPSS و R و Python.')
P('قدّمت ورشة «Analyse Your Data with Confidence Using SPSS & Claude» بتنظيم كرسي الإيسيسكو لأخلاقيات الذكاء الاصطناعي في جامعة التقنية والعلوم التطبيقية، بتاريخ 10 نوفمبر 2026.')
P('يوتيوب: youtube.com/@mrym_data',size=11,color=MUT)
d.save('ورشة_القيم_المفقودة_التفاصيل.docx')
