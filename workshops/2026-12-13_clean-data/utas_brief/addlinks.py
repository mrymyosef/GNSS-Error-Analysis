import docx, sys
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE as RT
d=docx.Document(sys.argv[1])
t=d.tables[-1]; cell=t.rows[0].cells[-1]
# find the cell containing the bio
for c in t.rows[0].cells:
    if 'مريم' in c.text: cell=c
def link_par(label,url):
    p=cell.add_paragraph(); pPr=p._p.get_or_add_pPr(); pPr.insert(0,OxmlElement('w:bidi'))
    p.alignment=WD_ALIGN_PARAGRAPH.RIGHT; p.paragraph_format.space_after=Pt(2)
    r=p.add_run(label+': '); r.bold=True; r.font.size=Pt(10.5)
    rp=r._r.get_or_add_rPr(); rp.append(OxmlElement('w:rtl')); rp.append(OxmlElement('w:bCs'))
    rid=d.part.relate_to(url,RT.HYPERLINK,is_external=True)
    h=OxmlElement('w:hyperlink'); h.set(qn('r:id'),rid)
    nr=OxmlElement('w:r'); pr=OxmlElement('w:rPr')
    col=OxmlElement('w:color'); col.set(qn('w:val'),'152B68'); pr.append(col)
    u=OxmlElement('w:u'); u.set(qn('w:val'),'single'); pr.append(u)
    sz=OxmlElement('w:sz'); sz.set(qn('w:val'),'20'); pr.append(sz)
    nr.append(pr); tx=OxmlElement('w:t'); tx.text=url; nr.append(tx); h.append(nr); p._p.append(h)
cell.paragraphs[-1].paragraph_format.space_after=Pt(6)
link_par('رابط الكورس','https://spss-maryam.pages.dev/#faq')
link_par('GitHub','https://github.com/mrymyosef?tab=repositories')
d.save(sys.argv[2])
