import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter as L
from openpyxl.cell.rich_text import CellRichText, TextBlock
from openpyxl.cell.text import InlineFont

rows=[list(map(float,r)) for r in csv.reader(open('/tmp/claude-0/dl/pima.csv'))]
COLS=["Pregnancies","Glucose","BloodPressure","SkinThickness","Insulin","BMI","DiabetesPedigreeFunction","Age","Outcome"]
# Data columns: A=ID, B..J = COLS
CL={c:L(i+2) for i,c in enumerate(COLS)}   # Pregnancies->B ... Outcome->J
ZC=["Glucose","BloodPressure","SkinThickness","Insulin","BMI"]  # C..G
NAVY="1F2A88"; SLATE="8A90A8"; PINK="F8E1DC"; RUST="9A3412"; CREAM="FAF0C8"; GOLD="F2D86B"; LIGHT="EEF1FA"; CHIP="E6E9F8"; GREY="5B6275"; INK="141A3A"; ZEB="F5F6FB"
fill=lambda c:PatternFill("solid",fgColor=c)
F=lambda **k:Font(name="Arial",**k)
thin=Side(style="thin",color="E1E4EE"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
RING=Side(style="medium",color=RUST); RB=Border(left=RING,right=RING,top=RING,bottom=RING)
CEN=Alignment(horizontal="center",vertical="center",wrap_text=True)
RTL=Alignment(horizontal="right",vertical="center",wrap_text=True,readingOrder=2)
LFT=Alignment(horizontal="left",vertical="center",indent=1)
N=len(rows); LAST=N+1
R=lambda c:f"Data_Raw!${CL[c]}$2:${CL[c]}${LAST}"
C=lambda c:f"Data_Clean!${CL[c]}$2:${CL[c]}${LAST}"

wb=Workbook()
idx=wb.active; idx.title="00_Index"
sheets={}
for nm in ["01_Zeros","02_Outliers","03_Implausible","04_Consistency","05_Mean_Median","06_Sample_Size","07_Cleaning_Log"]:
    sheets[nm]=wb.create_sheet(nm)
raw=wb.create_sheet("Data_Raw"); cln=wb.create_sheet("Data_Clean")

# ---------------- data sheets
def hdr(ws,names):
    for j,h in enumerate(names):
        c=ws.cell(1,j+1,h); c.font=F(bold=True,color=GREY); c.fill=fill(LIGHT); c.alignment=CEN; c.border=BOX
    ws.row_dimensions[1].height=34; ws.freeze_panes="B2"
hdr(raw,["ID"]+COLS)
for i,r in enumerate(rows):
    rr=i+2; raw.cell(rr,1,i+1).font=F(color=SLATE)
    for j,v in enumerate(r):
        x=raw.cell(rr,j+2,v if COLS[j] in("BMI","DiabetesPedigreeFunction") else int(v)); x.font=F()
        x.number_format={"BMI":"0.0","DiabetesPedigreeFunction":"0.000"}.get(COLS[j],"0")
raw.conditional_formatting.add(f"C2:G{LAST}",CellIsRule(operator="equal",formula=["0"],fill=fill(PINK),font=Font(name="Arial",bold=True,color=RUST)))
for j in range(1,11): raw.column_dimensions[L(j)].width=15 if j>1 else 7
raw.column_dimensions["H"].width=24; raw.auto_filter.ref=f"A1:J{LAST}"

hdr(cln,["ID"]+COLS+["Insulin_outlier","Check_source","Row_check"])
for rr in range(2,LAST+1):
    cln.cell(rr,1,f"=Data_Raw!A{rr}").font=F(color=SLATE)
    for c in COLS:
        col=CL[c]
        v=f'=IF(Data_Raw!{col}{rr}=0,"NA",Data_Raw!{col}{rr})' if c in ZC else f"=Data_Raw!{col}{rr}"
        x=cln[f"{col}{rr}"]; x.value=v; x.font=F(); x.number_format={"BMI":"0.0","DiabetesPedigreeFunction":"0.000"}.get(c,"0")
    cln[f"K{rr}"]=f"=IF(ISNUMBER(F{rr}),F{rr}>$P$5,FALSE)"
    cln[f"L{rr}"]=f"=OR(AND(ISNUMBER(E{rr}),E{rr}>80),AND(ISNUMBER(D{rr}),D{rr}<40))"
    cln[f"M{rr}"]=f'=IF(AND(Data_Raw!C{rr}=0,Data_Raw!F{rr}>0),"Glucose→NA",IF(AND(Data_Raw!I{rr}<=22,Data_Raw!B{rr}>=7),"verify",""))'
    for k in "KLM": cln[f"{k}{rr}"].font=F(); cln[f"{k}{rr}"].alignment=CEN
cln.conditional_formatting.add(f"C2:G{LAST}",FormulaRule(formula=['C2="NA"'],fill=fill(CREAM),font=Font(name="Arial",bold=True)))
cln.conditional_formatting.add(f"K2:L{LAST}",FormulaRule(formula=['K2=TRUE'],fill=fill(GOLD),font=Font(name="Arial",bold=True)))
cln.conditional_formatting.add(f"M2:M{LAST}",FormulaRule(formula=['M2<>""'],fill=fill(GOLD),font=Font(name="Arial",bold=True)))
for j in range(1,14): cln.column_dimensions[L(j)].width=15 if j>1 else 7
cln.column_dimensions["H"].width=24; cln.auto_filter.ref=f"A1:M{LAST}"
cln["O1"]="Insulin IQR rule"; cln["O1"].font=F(bold=True,color=NAVY)
for k,(lab,fml) in enumerate([("Q1",f"=QUARTILE($F$2:$F${LAST},1)"),("Q3",f"=QUARTILE($F$2:$F${LAST},3)"),("IQR","=P3-P2"),("Upper fence (Q3 + 1.5·IQR)","=P3+1.5*P4")]):
    cln[f"O{k+2}"]=lab; cln[f"P{k+2}"]=fml; cln[f"P{k+2}"].number_format="0.000"; cln[f"O{k+2}"].font=F(); cln[f"P{k+2}"].font=F(bold=True)
cln.column_dimensions["O"].width=28; cln.column_dimensions["P"].width=12
cln["O7"]="Rules: 0 → NA in Glucose, BP, Skin, Insulin, BMI · Check_source = Skin > 80 or BP < 40 · Row_check = Glucose 0 with Insulin > 0, or Age ≤ 22 with ≥ 7 pregnancies"
cln["O7"].font=F(size=9,italic=True,color=GREY)

# ---------------- idea sheet builder
UP="Data_Clean!$P$5"
def idea(ws,num,title_ar,sub,before,after,chips,flaw_rows,notes,verdict,widths):
    """before/after = dict(band, right, head, rows=[[(value,style,fmt)]]) ; flaw_rows: same rows w/ ring styles"""
    ws.sheet_view.showGridLines=False
    ncol=max(len(before["head"]),len(after["head"]))
    ws.column_dimensions["A"].width=3
    for j,w in enumerate(widths): ws.column_dimensions[L(j+2)].width=w
    last=L(ncol+1)
    ws["B2"]="@mrym_data"; ws["B2"].font=F(bold=True,size=16,color=NAVY)
    ws[f"{last}2"]=f"DATA · CLEANING · {num:02d}"; ws[f"{last}2"].font=F(bold=True,size=10,color=SLATE); ws[f"{last}2"].alignment=Alignment(horizontal="right")
    ws.merge_cells(f"B4:{last}4"); ws["B4"]=title_ar; ws["B4"].font=F(bold=True,size=24,color=INK); ws["B4"].alignment=Alignment(horizontal="center",vertical="center",readingOrder=2)
    ws.row_dimensions[4].height=44
    ws.merge_cells(f"B5:{last}5"); ws["B5"]=sub; ws["B5"].font=F(size=11,color=GREY); ws["B5"].alignment=Alignment(horizontal="center")
    r=7
    def block(spec,bandcol,r,ring=False):
        n=len(spec["head"]); lastc=L(n+1)
        mid=L(max(2,n-1)+1) if n>2 else "B"
        ws.merge_cells(f"B{r}:{L(n-1)}{r}") if n>3 else None
        ws.merge_cells(f"{L(n)}{r}:{lastc}{r}")
        ws[f"B{r}"]=spec["band"]; ws[f"{L(n)}{r}"]=spec["right"]; lastc=L(n)
        for j in range(n): ws.cell(r,j+2).fill=fill(bandcol)
        ws[f"B{r}"].font=F(bold=True,size=12,color="FFFFFF"); ws[f"B{r}"].alignment=LFT
        ws[f"{lastc}{r}"].font=F(size=10,color="FFFFFF"); ws[f"{lastc}{r}"].alignment=Alignment(horizontal="right",vertical="center",indent=1)
        ws.row_dimensions[r].height=28; r+=1
        for j,h in enumerate(spec["head"]):
            c=ws.cell(r,j+2,h); c.font=F(bold=True,color=GREY); c.fill=fill(LIGHT); c.alignment=CEN; c.border=BOX
        ws.row_dimensions[r].height=26; r+=1
        for k,row in enumerate(spec["rows"]):
            for j,(v,st,fm) in enumerate(row):
                c=ws.cell(r,j+2,v); c.alignment=CEN; c.border=BOX; c.number_format=fm or "General"
                c.font=F(size=11)
                if k%2: c.fill=fill(ZEB)
                if st=="id": c.font=F(color=SLATE); c.fill=fill("F3F5FB")
                if st=="l": c.alignment=Alignment(horizontal="left",vertical="center",indent=1); c.font=F(bold=True)
                if st in("bad","bad ring"): c.fill=fill(PINK); c.font=F(bold=True,color=RUST,size=11)
                if st=="fix": c.fill=fill(CREAM); c.font=F(bold=True,size=11)
                if st=="mute": c.font=F(color="B4B9CC")
                if "ring" in st: c.border=RB
            ws.row_dimensions[r].height=22; r+=1
        return r
    r=block(before,SLATE,r)
    ws.merge_cells(f"B{r}:{last}{r}"); ws[f"B{r}"]="↓"; ws[f"B{r}"].font=F(bold=True,size=18,color=NAVY); ws[f"B{r}"].alignment=CEN; ws.row_dimensions[r].height=26; r+=1
    r=block(after,NAVY,r)
    r+=1
    # chips: one per line-pair, merged across
    for t,y in chips:
        ws.merge_cells(f"B{r}:{last}{r}"); c=ws[f"B{r}"]; c.value=t
        c.fill=fill(GOLD if y else CHIP); c.font=F(bold=True,size=11,color=INK if y else NAVY); c.alignment=CEN
        ws.row_dimensions[r].height=22; r+=1
    r+=2
    # flaw section
    ws.merge_cells(f"B{r}:{last}{r}"); ws[f"B{r}"]="وين الخلل؟"; ws[f"B{r}"].font=F(bold=True,size=20,color=INK); ws[f"B{r}"].alignment=Alignment(horizontal="center",readingOrder=2)
    for j in range(ncol): ws.cell(r,j+2).border=Border(top=Side(style="medium",color=RUST))
    ws.row_dimensions[r].height=38; r+=1
    r=block(flaw_rows,SLATE,r)
    r+=1
    for i,(a,b) in enumerate(notes):
        ws.merge_cells(f"B{r}:{last}{r}")
        ws[f"B{r}"]=CellRichText(TextBlock(InlineFont(rFont="Arial",b=True,sz=13,color=RUST),f"{'①②③'[i]}  "),TextBlock(InlineFont(rFont="Arial",b=True,sz=11,color=INK),a+"\n"),TextBlock(InlineFont(rFont="Arial",sz=10,color=GREY),b))
        ws[f"B{r}"].alignment=RTL
        for j in range(ncol): ws.cell(r,j+2).border=Border(bottom=Side(style="thin",color="E1E4EE"))
        ws.row_dimensions[r].height=44; r+=1
    r+=1
    ws.merge_cells(f"B{r}:{last}{r}"); ws[f"B{r}"]=verdict; ws[f"B{r}"].font=F(bold=True,size=14,color=RUST); ws[f"B{r}"].alignment=Alignment(horizontal="center",readingOrder=2)
    ws.row_dimensions[r].height=28; r+=2
    ws.merge_cells(f"B{r}:{last}{r}"); ws[f"B{r}"]="Pima Indians Diabetes Database · بيانات عامة منشورة · Smith et al. (1988)"; ws[f"B{r}"].font=F(size=9,color=SLATE); ws[f"B{r}"].alignment=CEN
    ws.page_setup.orientation="portrait"; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True

def ix(i,c,src="Data_Raw"): return f"=INDEX({src}!${CL[c]}$2:${CL[c]}${LAST},{i})"
FM={"BMI":"0.0","DiabetesPedigreeFunction":"0.000"}

# ===== 01 zeros
ids=list(range(1,9)); cs=["Glucose","BloodPressure","SkinThickness","Insulin","BMI","Age"]
z=lambda i,c: rows[i-1][COLS.index(c)]==0 and c in ZC
mk=lambda st_fn,src,ring=False:[[(i,"id",None)]+[(ix(i,c,src),st_fn(i,c),FM.get(c,"0")) for c in cs] for i in ids]
head=["#","Glucose","BP","Skin","Insulin","BMI","Age"]
idea(sheets["01_Zeros"],1,"نفس الملف قبل وبعد التنظيف","Zeros used as a hidden missing code · 0 → NA",
 dict(band="BEFORE · diabetes.csv",right="768 rows · first 8",head=head,rows=mk(lambda i,c:"bad" if z(i,c) else "","Data_Raw")),
 dict(band="AFTER · 0 recoded as NA",right="768 rows · first 8",head=head,rows=mk(lambda i,c:"fix" if z(i,c) else "","Data_Clean")),
 [(f'="Insulin = 0 in "&COUNTIF({R("Insulin")},0)&" of 768 rows ("&TEXT(COUNTIF({R("Insulin")},0)/768,"0.0%")&")"',0),
  (f'="BP = 0 in "&COUNTIF({R("BloodPressure")},0)&" rows  ·  BMI = 0 in "&COUNTIF({R("BMI")},0)&" rows  ·  Skin = 0 in "&COUNTIF({R("SkinThickness")},0)&" rows"',0),
  (f'="Mean Insulin: "&TEXT(AVERAGE({R("Insulin")}),"0.0")&"  →  "&TEXT(AVERAGE({C("Insulin")}),"0.0")',1)],
 dict(band="BEFORE · diabetes.csv",right="zeros = missing",head=head,rows=mk(lambda i,c:"bad ring" if z(i,c) else "","Data_Raw")),
 [("الصفر في Insulin وSkin وBP قياس ناقص، مو قيمة","مستحيل طبياً أن يكون ضغط الدم أو الإنسولين صفراً عند شخص حي"),
  ("المتوسط يتضاعف تقريباً بعد التحويل","79.8 → 155.5 لأن الأصفار كانت تسحبه لتحت")],
 "الصفر هنا مو قيمة.. هو قياس ناقص",[8,13,13,13,13,13,13])

# ===== 02 outliers
ids=[14,229,248,585,410,287,297,55]; cs=["Glucose","BloodPressure","BMI","Age","Insulin"]
out=lambda i: rows[i-1][4]>361
head=["#","Glucose","BP","BMI","Age","Insulin"]
bef=[[(i,"id",None)]+[(ix(i,c,"Data_Raw"),"bad" if c=="Insulin" and out(i) else "",FM.get(c,"0")) for c in cs] for i in ids]
aft=[[(i,"id",None)]+[(ix(i,c,"Data_Clean"),"fix" if c=="Insulin" and out(i) else "",FM.get(c,"0")) for c in cs]+[(f'=IF(INDEX(Data_Clean!$K$2:$K${LAST},{i}),"Outlier · kept","—")',"fix" if out(i) else "mute",None)] for i in ids]
fl=[[(i,"id",None)]+[(ix(i,c,"Data_Raw"),"bad ring" if (c=="Insulin" and out(i)) or (i==14 and c=="Glucose") else "",FM.get(c,"0")) for c in cs] for i in ids]
idea(sheets["02_Outliers"],2,"القيم المتطرفة قبل وبعد","Outlier · Insulin (µU/mL) · IQR rule",
 dict(band="BEFORE · Insulin sorted ↓",right="top 8 of 394",head=head,rows=bef),
 dict(band="AFTER · flagged, not deleted",right="IQR fence",head=head+["Flag"],rows=aft),
 [(f'=COUNTIF(Data_Clean!$K$2:$K${LAST},TRUE)&" values above Q3 + 1.5·IQR ("&TEXT({UP},"0.0")&")"',0),
  (f'="Median "&TEXT(MEDIAN({C("Insulin")}),"0")&"  ·  Max "&TEXT(MAX({C("Insulin")}),"0")&"  ·  Deleted: 0"',0),
  (f'="Flagged: "&COUNTIF(Data_Clean!$K$2:$K${LAST},TRUE)&" → sensitivity analysis"',1)],
 dict(band="BEFORE · Insulin sorted ↓",right="top 8 of 394",head=head,rows=fl),
 [("846 أعلى من الوسيط (125) بحوالي 7 مرات","وفي العمود 24 قيمة فوق الحد الأعلى 361"),
  ("لكن نفس الحالة (14) قيمة Glucose فيها 189","يعني الرقم ممكن يكون لمريض حقيقي، مو خطأ إدخال"),
  ("الحذف التلقائي يخفي حالات حقيقية","الحل: نعلّم القيمة، ونحلّل مع وبدون، ونوثّق")],
 "القيمة المتطرفة لا تُحذف تلقائياً",[8,13,13,13,13,13,18])

# ===== 03 implausible
ids=[2,4,7,19,126,580,598,600]; cs=["Glucose","BloodPressure","SkinThickness","BMI","Age"]
bad3=lambda i,c:(c=="BloodPressure" and 0<rows[i-1][2]<40) or (c=="SkinThickness" and rows[i-1][3]>80)
head=["#","Glucose","BP","Skin","BMI","Age"]
idea(sheets["03_Implausible"],3,"القيم المستبعدة قبل وبعد","Plausibility check · SkinThickness · BloodPressure",
 dict(band="BEFORE · diabetes.csv",right="no error raised",head=head,rows=[[(i,"id",None)]+[(ix(i,c,"Data_Raw"),"bad" if bad3(i,c) else "",FM.get(c,"0")) for c in cs] for i in ids]),
 dict(band="AFTER · ⚑ flagged for source check",right="not used until verified",head=head,rows=[[(i,"id",None)]+[(ix(i,c,"Data_Clean"),"fix" if bad3(i,c) else "",('0" ⚑"' if bad3(i,c) else FM.get(c,"0"))) for c in cs] for i in ids]),
 [(f'="Skin max = "&MAX({C("SkinThickness")})&" mm · next highest "&LARGE({C("SkinThickness")},2)',0),
  (f'="BP < 40 in "&COUNTIF({C("BloodPressure")},"<40")&" rows · min = "&MIN({C("BloodPressure")})',0),
  (f'="Typical BP "&QUARTILE({C("BloodPressure")},1)&" – "&QUARTILE({C("BloodPressure")},3)&"  ·  Skin "&QUARTILE({C("SkinThickness")},1)&" – "&QUARTILE({C("SkinThickness")},3)',0),
  (f'="⚑ "&COUNTIF(Data_Clean!$L$2:$L${LAST},TRUE)&" values → verify source"',1)],
 dict(band="BEFORE · diabetes.csv",right="no error raised",head=head,rows=[[(i,"id",None)]+[(ix(i,c,"Data_Raw"),"bad ring" if bad3(i,c) else "",FM.get(c,"0")) for c in cs] for i in ids]),
 [("سُمك جلد 99 مم، والقيمة اللي بعدها 63","فجوة 36 مم عن باقي العمود، والمعتاد 22–36"),
  ("ضغط انبساطي 24، وثلاث قراءات بين 30 و38","المعتاد في الملف 64–80"),
  ("البرنامج ما اعتبرها خطأ","أرقام موجبة وبنفس النوع، فتمرّ بدون أي تنبيه")],
 "سليم برمجياً مو بالضرورة سليم طبياً",[8,13,13,13,13,13])

# ===== 04 consistency
ids=[180,181,182,183,730,731,732,733]; cs=["Pregnancies","Glucose","BloodPressure","Insulin","BMI","Age"]
b4=lambda i,c:(i==183 and c in("Glucose","Insulin")) or (i==732 and c in("Pregnancies","Age"))
head=["#","Preg","Glucose","BP","Insulin","BMI","Age"]
def aft4(i,c):
    if i==183 and c=="Glucose": return (ix(i,c,"Data_Clean"),"fix","0")
    if i==732 and c in("Pregnancies","Age"): return (ix(i,c,"Data_Clean"),"fix",'0" ⚑"')
    if c=="Insulin" and rows[i-1][4]==0: return (ix(i,c,"Data_Clean"),"mute","0")
    return (ix(i,c,"Data_Clean"),"",FM.get(c,"0"))
idea(sheets["04_Consistency"],4,"اتساق الصف قبل وبعد","Consistency check · row-level rules",
 dict(band="BEFORE · each column passes",right="rows 180–183 · 730–733",head=head,rows=[[(i,"id",None)]+[(ix(i,c,"Data_Raw"),"bad" if b4(i,c) else ("mute" if c=="Insulin" and rows[i-1][4]==0 else ""),FM.get(c,"0")) for c in cs] for i in ids]),
 dict(band="AFTER · row-level rules applied",right="⚑ = verify source",head=head+["Row_check"],rows=[[(i,"id",None)]+[aft4(i,c) for c in cs]+[(f"=INDEX(Data_Clean!$M$2:$M${LAST},{i})","fix" if i in(183,732) else "",None)] for i in ids]),
 [(f'="Glucose 0 with Insulin > 0: "&COUNTIF(Data_Clean!$M$2:$M${LAST},"Glucose→NA")&" row → NA"',0),
  (f'="Age ≤ 22 with ≥ 7 pregnancies: "&COUNTIF(Data_Clean!$M$2:$M${LAST},"verify")&" row → ⚑"',0),
  ("Consistency check = rules across columns",1)],
 dict(band="BEFORE · each column passes",right="rows 180–183 · 730–733",head=head,rows=[[(i,"id",None)]+[(ix(i,c,"Data_Raw"),"bad ring" if b4(i,c) else "",FM.get(c,"0")) for c in cs] for i in ids]),
 [("الحالة 183: Glucose = 0 مع Insulin = 23","تحليل الدم أُجري، فالصفر هنا خانة لم تُعبّأ ← NA"),
  ("الحالة 732: عمر 22 مع 8 مرات حمل","غير معتاد وليس مستحيلاً ← يستحق مراجعة المصدر"),
  ("كل خانة لحالها تمرّ من الفحص","الخلل يظهر فقط لما نقرأ الصف كاملاً")],
 "اقرأ الصف مو العمود بس",[8,12,12,12,12,12,12,16])

# ===== 05 mean / median
head=["Variable","n","Summary","Skewness"]
def ms(c): return f'TEXT(AVERAGE({C(c)}),"0.0")&" ± "&TEXT(STDEV({C(c)}),"0.0")'
def md(c): return f'TEXT(MEDIAN({C(c)}),"0")&" ("&TEXT(QUARTILE({C(c)},1),"0")&"–"&TEXT(QUARTILE({C(c)},3),"0")&") †"'
def r5(c,st_sum,st_sk,after=False):
    summ=f'=IF(ABS(SKEW({C(c)}))>1,{md(c)},{ms(c)})' if after else "="+ms(c)
    return [(c,"l",None),(f"=COUNT({C(c)})","","0"),(summ,st_sum,None),(f"=SKEW({C(c)})",st_sk,"0.00")]
idea(sheets["05_Mean_Median"],5,"الجدول الوصفي قبل وبعد","Descriptive statistics after cleaning · Insulin",
 dict(band="BEFORE · Table 1",right="mean ± SD for all",head=head,rows=[r5(c,"bad" if c=="Insulin" else "","bad" if c=="Insulin" else "") for c in ZC]),
 dict(band="AFTER · Table 1",right="† median (IQR) if |skew| > 1",head=head,rows=[r5(c,"fix" if c=="Insulin" else "","",True) for c in ZC]),
 [(f'="Insulin: mean "&TEXT(AVERAGE({C("Insulin")}),"0.0")&" vs median "&TEXT(MEDIAN({C("Insulin")}),"0")',0),
  (f'="Skewness "&TEXT(SKEW({C("Insulin")}),"0.00")&"  ·  "&TEXT(COUNTIF({C("Insulin")},">"&AVERAGE({C("Insulin")}))/COUNT({C("Insulin")}),"0%")&" of cases above the mean"',0),
  ("Skewed → median (IQR)",1)],
 dict(band="BEFORE · Table 1",right="mean ± SD for all",head=head,rows=[r5(c,"bad ring" if c=="Insulin" else "","bad ring" if c=="Insulin" else "") for c in ZC]),
 [("SD = 118.8 تقريباً بحجم المتوسط","علامة إن التوزيع مو متماثل"),
  ("Skewness = 2.17، والباقي أقل من 0.7","القيم العالية تسحب المتوسط لفوق"),
  ("المتوسط 155.5 أعلى من 63% من الحالات","فما يمثّل الحالة النموذجية، والوسيط 125 أدق")],
 "المتوسط سليم حسابياً لكنه مضلّل هنا",[22,12,26,14])

# ===== 06 sample size
head=["Variable","n","% of 768"]
def cc(src):
    s="Data_Raw" if src=="raw" else "Data_Clean"
    return "SUMPRODUCT("+"*".join(f"ISNUMBER({s}!${CL[c]}$2:${CL[c]}${LAST})" for c in ZC)+")" if src!="raw" else \
           "SUMPRODUCT("+"*".join(f"ISNUMBER({s}!${CL[c]}$2:${CL[c]}${LAST})" for c in ZC)+")"
hot=("SkinThickness","Insulin","All 5 complete")
def r6(c,src,st):
    f=(f"=COUNT({R(c)})" if src=="raw" else f"=COUNT({C(c)})") if c!="All 5 complete" else "="+cc(src)
    return [(c,"l",None),(f,st if c in hot else "","0"),(None,st if c in hot else "","0.0%")]
def fixpct(rows_,start):
    return rows_
b6=[r6(c,"raw","bad") for c in ZC+["All 5 complete"]]; a6=[r6(c,"clean","fix") for c in ZC+["All 5 complete"]]; f6=[r6(c,"raw","bad ring") for c in ZC+["All 5 complete"]]
idea(sheets["06_Sample_Size"],6,"حجم العينة قبل وبعد","Sample size after cleaning · complete-case analysis",
 dict(band="BEFORE · Methods",right="n = 768 for every variable",head=head,rows=b6),
 dict(band="AFTER · Methods",right="n after 0 → NA",head=head,rows=a6),
 [("Reported n: 768",0),(f'="Complete cases: "&{cc("clean")}&" ("&TEXT({cc("clean")}/768,"0.0%")&")"',1),
  (f'="Insulin: "&COUNT({C("Insulin")})&"  ·  Skin: "&COUNT({C("SkinThickness")})&"  ·  report both numbers in Methods"',0)],
 dict(band="BEFORE · Methods",right="n = 768 for every variable",head=head,rows=f6),
 [("Insulin مكتوب 768، والقيم الفعلية 394","الأصفار انحسبت كقياسات وهي ناقصة"),
  ("التحليل الكامل يدخل فيه 392 حالة بس","يعني نصف العينة تقريباً، مو 768"),
  ("الرقم الحقيقي يُعرف بعد التنظيف","فنذكر العددين في Methods: الكلي والمُحلَّل")],
 "حجم العينة يُحسب بعد التنظيف",[24,14,14])
# fill % formulas (column D = n/768) on 06
ws6=sheets["06_Sample_Size"]
for row in ws6.iter_rows(min_col=4,max_col=4):
    c=row[0]
    if c.number_format=="0.0%" and c.value is None: c.value=f"=C{c.row}/768"

# ===== 07 log
ids=[1,3,8,14,183,580]; cs=ZC
spec7=lambda i,c:(i==14 and c=="Insulin") or (i==580 and c=="SkinThickness")
isna=lambda i,c: rows[i-1][COLS.index(c)]==0
head=["#","Glucose","BP","Skin","Insulin","BMI"]
log=[("0 → NA","5 columns",f"=COUNTIF(Data_Raw!$C$2:$G${LAST},0)","→ NA"),
     ("Outlier","Insulin > fence",f"=COUNTIF(Data_Clean!$K$2:$K${LAST},TRUE)","kept · flagged"),
     ("Implausible","Skin > 80 · BP < 40",f"=COUNTIF(Data_Clean!$L$2:$L${LAST},TRUE)","verify source"),
     ("Inconsistent","Glucose 0, Insulin > 0",f'=COUNTIF(Data_Clean!$M$2:$M${LAST},"Glucose→NA")',"→ NA (within 0 → NA)"),
     ("Inconsistent","Age ≤ 22 · ≥ 7 preg.",f'=COUNTIF(Data_Clean!$M$2:$M${LAST},"verify")',"verify source"),
     ("Final n","complete on 5","="+cc("clean"),"of 768")]
idea(sheets["07_Cleaning_Log"],7,"التوثيق قبل وبعد","Audit trail · cleaning log",
 dict(band="BEFORE · diabetes_clean.csv",right="no record of changes",head=head,rows=[[(i,"id",None)]+[(ix(i,c,"Data_Clean"),"bad" if isna(i,c) or spec7(i,c) else "",FM.get(c,"0")) for c in cs] for i in ids]),
 dict(band="AFTER · cleaning_log",right="every change, counted",head=["Step","Rule","n","Action"],rows=[[(s,"l",None),(r_,"",None),(n,"fix" if s=="Final n" else "","0"),(a,"fix" if s=="Final n" else "",None)] for s,r_,n,a in log]),
 [(f'=COUNTIF(Data_Raw!$C$2:$G${LAST},0)&" values → NA"',0),(f'=COUNTIF(Data_Clean!$K$2:$K${LAST},TRUE)&" outliers kept"',0),
  (f'=COUNTIF(Data_Clean!$L$2:$L${LAST},TRUE)+COUNTIF(Data_Clean!$M$2:$M${LAST},"verify")&" values to verify"',0),(f'={cc("clean")}&" cases analysed"',1)],
 dict(band="BEFORE · diabetes_clean.csv",right="no record of changes",head=head,rows=[[(i,"id",None)]+[(ix(i,c,"Data_Clean"),"bad ring" if isna(i,c) or spec7(i,c) else "",FM.get(c,"0")) for c in cs] for i in ids]),
 [("NA هذي: صفر أصلي ولا قيمة انحذفت؟","بدون سجل، ما يقدر أحد يفرّق"),
  ("846 باقية: انفحصت ولا محد انتبه لها؟","القرار موجود بس مو موثّق"),
  ("المشرف والمحكّم ما يشوفون غير النتيجة","السجل يخلّي كل قرار تنظيف قابل للمراجعة")],
 "التنظيف اللي ما يُوثَّق كأنه ما صار",[16,24,12,22,12,12])

# ---------------- index
ws=idx; ws.sheet_view.showGridLines=False
for c,w in zip("ABCDE",[3,8,30,48,22]): ws.column_dimensions[c].width=w
ws["B2"]="@mrym_data"; ws["B2"].font=F(bold=True,size=16,color=NAVY)
ws.merge_cells("B4:E4"); ws["B4"]="سلسلة تنظيف البيانات · قبل وبعد"; ws["B4"].font=F(bold=True,size=24,color=INK); ws["B4"].alignment=Alignment(horizontal="center",readingOrder=2); ws.row_dimensions[4].height=44
ws.merge_cells("B5:E5"); ws["B5"]="Pima Indians Diabetes Database · 768 cases · every number is a live formula on Data_Raw"; ws["B5"].font=F(size=11,color=GREY); ws["B5"].alignment=Alignment(horizontal="center")
for j,h in enumerate(["#","Sheet","الفكرة","Key number"]):
    c=ws.cell(7,j+2,h); c.font=F(bold=True,color="FFFFFF"); c.fill=fill(NAVY); c.alignment=CEN
items=[("01_Zeros","الصفر قيمة ناقصة مخفية",f'=COUNTIF(Data_Raw!$C$2:$G${LAST},0)&" zeros → NA"'),
 ("02_Outliers","القيمة المتطرفة لا تُحذف تلقائياً",f'=COUNTIF(Data_Clean!$K$2:$K${LAST},TRUE)&" outliers flagged"'),
 ("03_Implausible","مقبول حسابياً.. مستبعد طبياً",f'=COUNTIF(Data_Clean!$L$2:$L${LAST},TRUE)&" values to verify"'),
 ("04_Consistency","كل عمود سليم.. والصف لا",f'=COUNTIF(Data_Clean!$M$2:$M${LAST},"?*")&" rows flagged"'),
 ("05_Mean_Median","Mean أم Median؟",f'="Insulin median "&MEDIAN({C("Insulin")})'),
 ("06_Sample_Size","كم حالة تبقى فعلاً؟",f'={cc("clean")}&" of 768 complete"'),
 ("07_Cleaning_Log","سجل التنظيف","one sheet, every rule")]
for k,(sh,ar,key) in enumerate(items):
    r=8+k
    ws.cell(r,2,k+1).alignment=CEN
    c=ws.cell(r,3,f'=HYPERLINK("#\'{sh}\'!A1","{sh}")'); c.font=F(color=NAVY,underline="single",bold=True)
    c=ws.cell(r,4,ar); c.alignment=RTL
    ws.cell(r,5,key).alignment=CEN
    for j in range(2,6):
        ws.cell(r,j).border=BOX
        if k%2: ws.cell(r,j).fill=fill(ZEB)
        if ws.cell(r,j).font.name!="Arial" or j!=3: ws.cell(r,j).font=F(size=11) if j!=3 else ws.cell(r,j).font
    ws.row_dimensions[r].height=24
ws["B17"]="Colour key:"; ws["B17"].font=F(bold=True)
for k,(col,txt) in enumerate([(PINK,"pink = the problem (before)"),(CREAM,"cream = changed or flagged (after)"),(GOLD,"gold = key takeaway")]):
    ws.cell(18+k,2).fill=fill(col); ws.cell(18+k,3,txt).font=F(size=10,color=GREY)
ws["B22"]="Data_Raw = original file · Data_Clean = formulas only (0 → NA, flags, IQR fence) · edit Data_Raw and every sheet updates."
ws["B22"].font=F(size=9,italic=True,color=GREY)
ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=1; ws.sheet_properties.pageSetUpPr.fitToPage=True
out="/home/user/GNSS-Error-Analysis/diabetes_cleaning/diabetes_cleaning_series.xlsx"
wb.save(out); print(out)
