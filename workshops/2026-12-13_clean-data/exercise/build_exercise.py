import pandas as pd, numpy as np, pyreadstat, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule

OUT='/home/user/GNSS-Error-Analysis/workshops/2026-12-13_clean-data/exercise'; os.makedirs(OUT,exist_ok=True)
df=pd.read_csv('/home/user/GNSS-Error-Analysis/diabetes_cleaning/code_posts/diabetes.csv')
df.insert(0,'CaseID',range(1,len(df)+1))
# ---- verify every target from the data
x=df.copy(); Z=["Glucose","BloodPressure","SkinThickness","Insulin","BMI"]
for c in Z: x.loc[x[c]==0,c]=np.nan
q1,q3=x.Insulin.quantile([.25,.75]); up=q3+1.5*(q3-q1)
r1=(df.Glucose==0)&(df.Insulin>0); r2=(df.Age<=22)&(df.Pregnancies>=7)
T={'1.1':round(df.Insulin.mean(),1),'1.2':df.Insulin.min(),
 '2.1':(df.Insulin==0).sum(),'2.2':(df.SkinThickness==0).sum(),'2.3':(df.BloodPressure==0).sum(),'2.4':(df.BMI==0).sum(),'2.5':(df.Glucose==0).sum(),
 '2.6':round(x.Insulin.mean(),1),'2.7':x.Insulin.count(),
 '3.1':x.Insulin.median(),'3.2':x.Insulin.max(),'3.3':(x.Insulin>361).sum(),'3.4':df.loc[x.Insulin.idxmax(),'Glucose'],
 '4.1':r1.sum(),'4.2':int(df.loc[r1,'CaseID'].iloc[0]),'4.3':r2.sum(),'4.4':int(df.loc[r2,'Pregnancies'].iloc[0]),
 '6.1':len(x.dropna(subset=Z)),'6.2':round(len(x.dropna(subset=Z))/768,3)}
print(T, 'fence',up)
assert T['2.1']==374 and T['6.1']==392 and T['3.3']==24 and T['4.2']==183

# ---- data files
labels={'CaseID':'رقم الحالة','Pregnancies':'عدد مرات الحمل','Glucose':'الجلوكوز بعد ساعتين (mg/dL)','BloodPressure':'ضغط الدم الانبساطي (mm Hg)',
 'SkinThickness':'سُمك جلد العضلة ثلاثية الرؤوس (mm)','Insulin':'الإنسولين بعد ساعتين (µU/mL)','BMI':'مؤشر كتلة الجسم (kg/m²)',
 'DiabetesPedigreeFunction':'مؤشر التاريخ العائلي للسكري','Age':'العمر (سنة)','Outcome':'التشخيص'}
pyreadstat.write_sav(df,f'{OUT}/diabetes.sav',column_labels=labels,variable_value_labels={'Outcome':{0:'غير مصاب',1:'مصاب'}})
df.to_csv(f'{OUT}/diabetes.csv',index=False)

# ---- styles
NAVY="1F2A88"; INK="141A3A"; GOLD="F2D86B"; CREAM="FBF1C7"; INPUT="FFF4B8"; GREY="5B6275"; LIGHT="EEF1FA"; PINK="F8E1DC"; RUST="9A3412"
F=lambda **k:Font(name="Arial",**k); fill=lambda c:PatternFill("solid",fgColor=c)
thin=Side(style="thin",color="D9DDEA"); BOX=Border(left=thin,right=thin,top=thin,bottom=thin)
R=Alignment(horizontal="right",vertical="center",wrap_text=True,readingOrder=2)
C=Alignment(horizontal="center",vertical="center",wrap_text=True)
L=Alignment(horizontal="left",vertical="center",wrap_text=True)

tasks=[("1","لماذا الملف الجاهز ليس جاهزاً",[
 ("1.1","احسب متوسط Insulin كما هو في الملف، بدون أي تعديل.","Analyze > Descriptive Statistics > Descriptives",'1.1',0.1),
 ("1.2","ما أقل قيمة في عمود Insulin؟ هل هي ممكنة طبياً؟","Descriptives > Options > Minimum",'1.2',0)]),
 ("2","القيم المفقودة المكتوبة صفر",[
 ("2.1","كم حالة قيمة Insulin فيها صفر؟","Analyze > Descriptive Statistics > Frequencies",'2.1',0),
 ("2.2","كم حالة قيمة SkinThickness فيها صفر؟","Frequencies",'2.2',0),
 ("2.3","كم حالة قيمة BloodPressure فيها صفر؟","Frequencies",'2.3',0),
 ("2.4","كم حالة قيمة BMI فيها صفر؟","Frequencies",'2.4',0),
 ("2.5","كم حالة قيمة Glucose فيها صفر؟","Frequencies",'2.5',0),
 ("2.6","عرّف الصفر كقيمة مفقودة في الأعمدة الخمسة، ثم احسب متوسط Insulin من جديد.","Variable View > Missing > Discrete missing values = 0",'2.6',0.1),
 ("2.7","كم عدد القيم الفعلية (N) في Insulin بعد التعريف؟","Descriptives > N",'2.7',0)]),
 ("3","القيم المتطرفة: نحذف أم نبقي؟",[
 ("3.1","ما الوسيط (Median) لعمود Insulin بعد خطوة 2.6؟","Analyze > Descriptive Statistics > Explore",'3.1',0),
 ("3.2","ما أعلى قيمة في Insulin؟","Explore > Statistics > Outliers",'3.2',0),
 ("3.3","كم قيمة في Insulin أكبر من 361؟","Data > Select Cases > If: Insulin > 361",'3.3',0),
 ("3.4","الحالة صاحبة أعلى Insulin: كم قيمة Glucose فيها؟","Data > Sort Cases (Insulin, Descending)",'3.4',0)]),
 ("4","فحص الاتساق بين الأعمدة",[
 ("4.1","على القيم الخام (قبل تعريف الصفر كمفقود): كم حالة Glucose فيها 0 بينما Insulin أكبر من 0؟","Data > Select Cases > If: Glucose = 0 & Insulin > 0",'4.1',0),
 ("4.2","ما رقم هذه الحالة (CaseID)؟","Data View",'4.2',0),
 ("4.3","كم حالة عمرها 22 أو أقل، ومسجّل لها 7 مرات حمل أو أكثر؟","Select Cases > If: Age <= 22 & Pregnancies >= 7",'4.3',0),
 ("4.4","كم مرة حمل مسجّلة لهذه الحالة؟","Data View",'4.4',0)]),
 ("6","سجل التنظيف وحجم العينة",[
 ("6.1","كم حالة مكتملة في الأعمدة الخمسة بعد تعريف الصفر كمفقود؟","Transform > Compute: nmiss = NMISS(Glucose, BloodPressure, SkinThickness, Insulin, BMI)",'6.1',0),
 ("6.2","ما نسبة الحالات المكتملة من 768؟ (اكتبها كنسبة مئوية، مثل 45%)","Frequencies على nmiss",'6.2',0.006)])]
claude=[("5.1","هل ذكر Claude الأعمدة الخمسة اللي فيها أصفار مستحيلة؟"),("5.2","هل المجموع اللي ذكره 652 قيمة؟"),
 ("5.3","في أوامر SPSS اللي كتبها: هل حذف أي قيمة متطرفة؟ (المطلوب: لا يحذف)"),("5.4","في فقرة المنهجية: هل عدد الحالات 392، وليس 768؟")]

def build(key):
    wb=Workbook()
    # ---- start sheet
    s=wb.active; s.title="ابدأ هنا"; s.sheet_view.rightToLeft=True; s.sheet_view.showGridLines=False
    s.column_dimensions["A"].width=3; s.column_dimensions["B"].width=95
    lines=[("ورشة «نظّف بياناتك قبل التحليل: SPSS و Claude»" if not key else "مفتاح الإجابات · للمدرّبة فقط",F(bold=True,size=20,color=NAVY)),
     ("@mrym_data · الأحد 13 ديسمبر 2026",F(size=12,color=GREY)),("",None),
     ("الملفات",F(bold=True,size=14,color=INK)),
     ("diabetes.sav: افتحيه في SPSS. فيه 768 حالة وعمود CaseID برقم كل حالة.",F(size=12)),
     ("ورقة «البيانات» في هذا الملف: نفس البيانات، تقدر تفتحها في SPSS من File > Import Data > Excel.",F(size=12)),("",None),
     ("طريقة الحل",F(bold=True,size=14,color=INK)),
     ("1. احفظ نسخة من diabetes.sav باسم جديد قبل أي تعديل، وخلّ الملف الأصلي كما هو.",F(size=12)),
     ("2. حل المهام في ورقة «التمرين» بالترتيب، لأن كل محور يبني على اللي قبله.",F(size=12)),
     ("3. اكتب إجابتك في الخانة الصفراء، وعمود «تحقق» يقول لك إذا الرقم صحيح.",F(size=12)),
     ("4. في كل نافذة SPSS اضغط Paste بدل OK، واحفظ ملف الـ Syntax: هذا سجلك.",F(size=12)),
     ("5. عبّ ورقة «سجل التنظيف» بكل قرار اتخذته، وفيها سطر مثال.",F(size=12)),("",None),
     ("الألوان",F(bold=True,size=14,color=INK))]
    r=2
    for t,f in lines:
        if t: s.cell(r,2,t).font=f; s.cell(r,2).alignment=R
        r+=1
    for col,txt in [(INPUT,"أصفر = اكتب إجابتك هنا"),(CREAM,"ذهبي فاتح = سطر مثال، لا تعدّله"),(LIGHT,"أزرق فاتح = عنوان المحور")]:
        c=s.cell(r,2,txt); c.fill=fill(col); c.font=F(size=12); c.alignment=R; r+=1
    r+=1
    s.cell(r,2,"المصدر: Pima Indians Diabetes Database، بيانات عامة منشورة (Smith et al., 1988).").font=F(size=10,color=GREY); s.cell(r,2).alignment=R
    if key:
        r+=2
        for t in ["ملاحظات للمدرّبة:","حد Boxplot في SPSS (Tukey hinges) ممكن يختلف قليلاً عن 361، لذلك المهمة 3.3 تستخدم Select Cases بقيمة ثابتة 361.",
                  "المهمة 4.1 لازم تكون على القيم الخام: بعد تعريف الصفر كمفقود، شرط Glucose = 0 لا يطابق أي حالة.",
                  "المهام 5.1 إلى 5.4 بلا إجابة ثابتة: تعتمد على رد Claude، والهدف المقارنة بالأرقام المعروفة."]:
            c=s.cell(r,2,t); c.font=F(size=12,bold=t.endswith(":"),color=RUST if t.endswith(":") else INK); c.alignment=R; r+=1

    # ---- exercise sheet
    w=wb.create_sheet("التمرين"); w.sheet_view.rightToLeft=True; w.sheet_view.showGridLines=False
    for col,wd in zip("ABCDEFG",[3,7,58,46,16,18,10]): w.column_dimensions[col].width=wd
    w.merge_cells("B2:F2"); w["B2"]="التمرين · حسب محاور الورشة"; w["B2"].font=F(bold=True,size=18,color=NAVY); w["B2"].alignment=R
    hdr=["#","المهمة","المسار في SPSS","إجابتك","تحقق"]
    for j,h in enumerate(hdr):
        c=w.cell(4,j+2,h); c.font=F(bold=True,color="FFFFFF"); c.fill=fill(NAVY); c.alignment=C; c.border=BOX
    w.row_dimensions[4].height=26
    r=5; allaxes=tasks[:4]+[("5","ماذا تطلب من Claude، وماذا تراجع بعده",None)]+tasks[4:]
    dv=DataValidation(type="list",formula1='"نعم,لا"',allow_blank=True); w.add_data_validation(dv)
    for ax,name,items in allaxes:
        w.merge_cells(f"B{r}:F{r}"); c=w[f"B{r}"]; c.value=f"المحور {ax} · {name}"; c.font=F(bold=True,size=13,color=NAVY); c.fill=fill(LIGHT); c.alignment=R
        w.row_dimensions[r].height=26; r+=1
        if items is None:
            w.merge_cells(f"B{r}:F{r}"); c=w[f"B{r}"]
            c.value="اطلب من Claude: «أي أعمدة في هذا الملف فيها قيم مستحيلة طبياً لازم تُعامل كمفقودة؟ واكتب لي أوامر SPSS تعرّفها كمفقودة وتعلّم القيم المتطرفة بدون حذفها، ثم فقرة مختصرة لقسم المنهجية.» ثم راجع رده بالأسئلة تحت."
            c.font=F(size=11,italic=True,color=GREY); c.alignment=R; w.row_dimensions[r].height=48; r+=1
            for n,q in claude:
                vals=[n,q,"راجع رد Claude",("نعم" if n!="5.3" else "لا") if key else None,None]
                for j,v in enumerate(vals):
                    c=w.cell(r,j+2,v); c.font=F(size=11); c.border=BOX; c.alignment=R if j in(1,) else C
                w.cell(r,5).fill=fill(INPUT); dv.add(w.cell(r,5))
                w.cell(r,6).value=f'=IF(E{r}="","",IF(E{r}="{"لا" if n=="5.3" else "نعم"}","✓ تمام","⚠ قارن بالأرقام"))'
                w.row_dimensions[r].height=34; r+=1
            continue
        for n,q,path,k,tol in items:
            target=T[k]; target=float(target)
            w.cell(r,2,n); w.cell(r,3,q); w.cell(r,4,path)
            ans=w.cell(r,5, (target if key else None)); ans.fill=fill(INPUT)
            ans.number_format = "0.0%" if k=='6.2' else ("0.0" if k in('1.1','2.6') else "0")
            w.cell(r,7,target).number_format=ans.number_format
            # accept 51 or 0.51 for percent
            val=f'IF(E{r}>1,E{r}/100,E{r})' if k=='6.2' else f'E{r}'
            w.cell(r,6).value=f'=IF(E{r}="","",IF(ISNUMBER(E{r}),IF(ABS({val}-G{r})<={tol},"✓ صحيح","↺ راجع خطوتك"),"اكتب رقماً"))'
            for j in range(2,7):
                c=w.cell(r,j); c.border=BOX; c.font=F(size=11) if j!=4 else F(size=10,color=GREY)
                c.alignment = R if j==3 else (L if j==4 else C)
            w.row_dimensions[r].height=40; r+=1
    w.column_dimensions["G"].hidden=True
    w.conditional_formatting.add(f"F5:F{r}",FormulaRule(formula=['LEFT(F5,1)="✓"'],font=Font(name="Arial",bold=True,color="1E7B3A")))
    w.conditional_formatting.add(f"F5:F{r}",FormulaRule(formula=['OR(LEFT(F5,1)="↺",LEFT(F5,1)="⚠")'],font=Font(name="Arial",bold=True,color=RUST)))
    w.freeze_panes="A5"

    # ---- cleaning log
    g=wb.create_sheet("سجل التنظيف"); g.sheet_view.rightToLeft=True; g.sheet_view.showGridLines=False
    cols=["#","الخطوة","المتغير","القاعدة","عدد القيم أو الحالات","القرار","السبب","أمر SPSS (من زر Paste)"]
    for col,wd in zip("ABCDEFGHI",[3,5,22,16,26,14,20,34,40]): g.column_dimensions[col].width=wd
    g.merge_cells("B2:I2"); g["B2"]="سجل التنظيف · كل قرار مكتوب، وكل رقم معدود"; g["B2"].font=F(bold=True,size=18,color=NAVY); g["B2"].alignment=R
    g.merge_cells("B3:I3"); g["B3"]="السطر الأول مثال محلول. عبّ الباقي بقراراتك أثناء الورشة."; g["B3"].font=F(size=11,color=GREY); g["B3"].alignment=R
    for j,h in enumerate(cols):
        c=g.cell(5,j+2,h); c.font=F(bold=True,color="FFFFFF"); c.fill=fill(NAVY); c.alignment=C; c.border=BOX
    ex=[1,"الأصفار ← قيمة مفقودة","Insulin","0 = قيمة مفقودة",374,"Missing value","لا يمكن أن يكون الإنسولين صفراً عند شخص حي","MISSING VALUES Insulin (0)."]
    for j,v in enumerate(ex):
        c=g.cell(6,j+2,v); c.fill=fill(CREAM); c.font=F(size=11,italic=True); c.border=BOX; c.alignment=L if j==7 else (C if j in(0,4) else R)
    filled=[(2,"الأصفار ← قيمة مفقودة","SkinThickness, BloodPressure, BMI, Glucose","0 = قيمة مفقودة",278,"Missing value","قياسات لا يمكن أن تكون صفراً","MISSING VALUES SkinThickness BloodPressure BMI Glucose (0)."),
            (3,"القيم المتطرفة","Insulin","أكبر من 361 (Q3 + 1.5×IQR)",24,"مُبقاة ومعلَّمة","ممكن تكون لمرضى حقيقيين، مثل الحالة 14","COMPUTE ins_outlier = (Insulin > 361)."),
            (4,"الاتساق","Glucose مع Insulin","Glucose = 0 و Insulin > 0",1,"قيمة مفقودة","التحليل أُجري، فالصفر خانة ناقصة (ضمن خطوة 2)","COMPUTE check_glu = (Glucose = 0 AND Insulin > 0)."),
            (5,"الاتساق","Age مع Pregnancies","Age ≤ 22 و Pregnancies ≥ 7",1,"مراجعة المصدر","غير معتاد وليس مستحيلاً","COMPUTE check_age = (Age <= 22 AND Pregnancies >= 7)."),
            (6,"حجم العينة","الأعمدة الخمسة","مكتملة في كل الأعمدة",392,"تُحلَّل","نذكر 768 و392 في المنهجية","COMPUTE nmiss = NMISS(Glucose, BloodPressure, SkinThickness, Insulin, BMI).")]
    for i in range(10):
        rr=7+i
        for j in range(8):
            c=g.cell(rr,j+2); c.border=BOX; c.font=F(size=11); c.alignment=L if j==7 else (C if j in(0,4) else R)
            if j>0: c.fill=fill(INPUT)
        g.cell(rr,2,i+2)
        if key and i<len(filled):
            for j,v in enumerate(filled[i]): g.cell(rr,j+2,v)
        g.row_dimensions[rr].height=34
    g.row_dimensions[6].height=34; g.freeze_panes="A6"
    for ws in wb.worksheets:
        ws.page_setup.orientation="landscape"; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0; ws.sheet_properties.pageSetUpPr.fitToPage=True
    # ---- data sheet
    d=wb.create_sheet("البيانات"); d.sheet_view.showGridLines=True
    for j,h in enumerate(df.columns):
        c=d.cell(1,j+1,h); c.font=F(bold=True,color="FFFFFF"); c.fill=fill(NAVY); c.alignment=C
        d.column_dimensions[chr(65+j)].width=14 if h!="DiabetesPedigreeFunction" else 24
    for i,row in enumerate(df.itertuples(index=False)):
        for j,v in enumerate(row):
            c=d.cell(i+2,j+1,v.item() if hasattr(v,'item') else v); c.font=F(size=11)
            c.number_format={"BMI":"0.0","DiabetesPedigreeFunction":"0.000"}.get(df.columns[j],"0")
    d.freeze_panes="B2"; d.auto_filter.ref=f"A1:J{len(df)+1}"
    wb.active=1
    return wb
build(False).save(f'{OUT}/تمرين_الورشة.xlsx')
build(True).save(f'{OUT}/مفتاح_الإجابات_للمدربة.xlsx')
print('ok')
