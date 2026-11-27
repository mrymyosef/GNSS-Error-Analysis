CSS='''*{box-sizing:border-box;margin:0;padding:0}
body{width:1600px;height:2000px;font-family:"Inter","IBM Plex Sans Arabic",sans-serif;color:#141a3a;background:#f6f7fc;position:relative;overflow:hidden}
.grid{position:absolute;inset:0;background-image:linear-gradient(#e9ebf5 1px,transparent 1px),linear-gradient(90deg,#e9ebf5 1px,transparent 1px);background-size:64px 64px;opacity:.7}
.glow1{position:absolute;right:-200px;top:-200px;width:900px;height:700px;background:radial-gradient(#d9def8,transparent 65%)}
.glow2{position:absolute;left:-300px;top:900px;width:800px;height:900px;background:radial-gradient(#f9e2e6,transparent 65%)}
.wrap{position:relative;padding:84px 104px 0;display:flex;flex-direction:column;align-items:center}
.top{display:flex;justify-content:space-between;align-items:center;width:100%;padding:0 16px}
.handle{font-weight:800;font-size:54px;color:#1f2a8a}
.tag{font-weight:700;font-size:34px;letter-spacing:9px;color:#8a90a8}.tag b{color:#1f2a8a}
.title{margin-top:36px;background:#fff;border-radius:60px;padding:16px 56px 28px;box-shadow:0 10px 40px rgba(31,42,138,.08);font-family:"IBM Plex Sans Arabic";font-weight:700;font-size:80px;direction:rtl;white-space:nowrap}
.hl{color:#1f2a8a;background:linear-gradient(transparent 62%,#f2d86b 62%)}
.sub{margin-top:18px;font-size:30px;color:#5b6275;font-weight:500}
.tbl{width:100%;margin-top:28px;background:#fff;border-radius:28px;overflow:hidden;box-shadow:0 12px 40px rgba(31,42,138,.10)}
.band{display:flex;justify-content:space-between;align-items:center;height:68px;padding:0 34px;color:#fff;font-size:34px;font-weight:700}
.band span{font-weight:500;opacity:.9}
.b0{background:#8a90a8}.b1{background:#1f2a88}
table{width:100%;border-collapse:collapse;table-layout:fixed}
th{background:#eef1fa;color:#5b6275;font-size:34px;font-weight:600;height:64px}
td{font-size:40px;text-align:center;height:var(--rh,56px);border-top:1.5px solid #e6e9f2;border-left:1.5px solid #e6e9f2;font-weight:500}
td:first-child,th:first-child{border-left:0}
td.id{background:#f3f5fb;color:#8a90a8;font-weight:400;width:96px}
td.bad{background:#f8e1dc;color:#9a3412;font-weight:700}
td.fix{background:#faf0c8;color:#141a3a;font-weight:800}
td.mute{color:#b4b9cc}
td.l{text-align:left;padding-left:30px}
td.sm,th.sm{font-size:32px}
.ring{box-shadow:inset 0 0 0 5px #9a3412}
.num{display:inline-block;width:40px;height:40px;border-radius:50%;background:#9a3412;color:#fff;font-size:24px;font-weight:800;line-height:40px;margin-left:10px;vertical-align:middle}
.arrow{margin-top:16px;font-size:60px;color:#1f2a88;font-weight:800;line-height:1}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:16px;margin-top:24px;width:100%}
.chip{background:#e6e9f8;color:#1f2a88;font-size:36px;font-weight:700;padding:14px 30px;border-radius:40px}
.chip.y{background:#f2d86b;color:#141a3a}
.foot{position:absolute;bottom:56px;width:100%;text-align:center;font-size:40px;color:#6b7089}
.notes{width:100%;margin-top:34px;background:#fff;border-radius:28px;padding:34px 44px;box-shadow:0 12px 40px rgba(31,42,138,.08);direction:rtl;font-family:"IBM Plex Sans Arabic"}
.note{display:flex;gap:22px;align-items:flex-start;padding:16px 0;border-top:1.5px solid #eef1fa;font-size:36px;font-weight:600;line-height:1.5}
.note:first-child{border-top:0}
.note .num{flex:none;margin:6px 0 0;width:52px;height:52px;line-height:52px;font-size:30px;font-family:Inter}
.note small{display:block;font-size:30px;color:#5b6275;font-weight:500}
.flaw td{font-size:46px;height:var(--rh,74px)}.flaw th{font-size:36px;height:70px}.flaw .tbl{margin-top:36px}
.flaw .note{font-size:42px;padding:22px 0}.flaw .note small{font-size:33px}.flaw .content{width:1392px}
.verdict.top{margin-top:16px;font-size:40px;display:block !important;text-align:center;width:100%}
.content .arrow{text-align:center}
.cnotes{width:100%;margin-top:26px;background:#fff;border-radius:28px;padding:18px 36px;box-shadow:0 12px 40px rgba(31,42,138,.08);direction:rtl;font-family:"IBM Plex Sans Arabic"}
.cn{display:flex;gap:18px;align-items:flex-start;padding:12px 0;border-top:1.5px solid #eef1fa;font-size:32px;font-weight:700;line-height:1.4}
.cn:first-child{border-top:0}
.cn .num{flex:none;margin:4px 0 0;width:44px;height:44px;line-height:44px;font-size:26px;font-family:Inter;direction:ltr;text-align:center}
.cn small{display:block;font-size:26px;color:#5b6275;font-weight:500}
.verdict{margin-top:44px;font-size:52px}
.content{width:1392px}
.verdict.top{margin-top:16px;font-size:40px;display:block !important;text-align:center;width:100%}
.content .arrow{text-align:center}
.cnotes{width:100%;margin-top:26px;background:#fff;border-radius:28px;padding:18px 36px;box-shadow:0 12px 40px rgba(31,42,138,.08);direction:rtl;font-family:"IBM Plex Sans Arabic"}
.cn{display:flex;gap:18px;align-items:flex-start;padding:12px 0;border-top:1.5px solid #eef1fa;font-size:32px;font-weight:700;line-height:1.4}
.cn:first-child{border-top:0}
.cn .num{flex:none;margin:4px 0 0;width:44px;height:44px;line-height:44px;font-size:26px;font-family:Inter;direction:ltr;text-align:center}
.cn small{display:block;font-size:26px;color:#5b6275;font-weight:500}
.verdict{margin-top:30px;font-family:"IBM Plex Sans Arabic";direction:rtl;font-size:46px;font-weight:700}.verdict span{color:#9a3412}
'''
def shell(idx,title,sub,inner,cls=""):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body class="{cls}"><div class="grid"></div><div class="glow1"></div><div class="glow2"></div>
<div class="wrap"><div class="top"><div class="handle">@mrym_data</div><div class="tag">DATA · CLEANING · <b>{idx:02d}</b></div></div>
<div class="title">{title}</div>{f'<div class="sub">{sub}</div>' if sub else ''}{inner}</div>
<div class="foot">Pima Indians Diabetes Database · بيانات عامة منشورة</div></body></html>'''
def table(band_cls,left,right,head,rows,widths=None,rh=None):
    cg=''.join(f'<col style="width:{w}">' for w in widths) if widths else ''
    th=''.join(f'<th>{h}</th>' for h in head)
    body=''
    for r in rows:
        body+='<tr>'+''.join(f'<td class="{c}">{v}</td>' for v,c in r)+'</tr>'
    return f'<div class="tbl"><div class="band {band_cls}"><div>{left}</div><span>{right}</span></div><table style="{f'--rh:{rh}px' if rh else ''}"><colgroup>{cg}</colgroup><tr>{th}</tr>{body}</table></div>'
def chips(*rows):
    return '<div class="chips">'+''.join(f'<div class="chip{" y" if y else ""}">{t}</div>' for t,y in rows)+'</div>'
PEND={}
def ba(idx,title,before,after,ch,fn):
    PEND[idx]=(title,after)
def flaw(idx,subtitle,tbl,notes,verdict,fn):
    title,after=PEND[idx]
    n=''.join(f'<div class="cn"><span class="num">{i+1}</span><div>{a}<small>{b}</small></div></div>' for i,(a,b) in enumerate(notes))
    inner=f'<div class="content">{tbl}<div class="arrow">↓</div>{after}<div class="cnotes">{n}</div></div>'
    html=shell(idx,title,None,inner).replace('<div class="title">',f'<div class="title">',1)
    html=html.replace('</div><div class="content">',f'</div><div class="verdict top">{verdict}</div><div class="content">',1)
    open(f"{idx:02d}_post.html","w").write(html)
N=lambda k:f'<span class="num">{k}</span>'
W6=["96px",None,None,None,None,None]


# ===== 01 zeros
rows1=[(1,148,72,35,0,33.6,50),(2,85,66,29,0,26.6,31),(3,183,64,0,0,23.3,32),(4,89,66,23,94,28.1,21),(5,137,40,35,168,43.1,33),(6,116,74,0,0,25.6,30),(7,78,50,32,88,31.0,26),(8,115,0,0,0,35.3,29)]
h=["","Glucose","BP","Skin","Insulin","BMI","Age"]
def zc(v): return v==0
aft=[[(i,"id"),(g,""),("NA" if b==0 else b,"fix" if b==0 else ""),("NA" if s==0 else s,"fix" if s==0 else ""),("NA" if n==0 else n,"fix" if n==0 else ""),(f"{m:.1f}",""),(a,"")] for i,g,b,s,n,m,a in rows1]
fb=[[(i,"id"),(g,""),(b,"bad ring" if b==0 else ""),(s,"bad ring" if s==0 else ""),((N(1) if i==1 else "")+str(n),"bad ring" if n==0 else ""),(f"{m:.1f}",""),(a,"")] for i,g,b,s,n,m,a in rows1]
ba(1,'نفس الملف <span class="hl">قبل وبعد</span> التنظيف',None,table("b1","AFTER · 0 recoded as NA","768 rows · first 8",h,aft,W6),None,"")
flaw(1,"",table("b0","BEFORE · diabetes.csv","768 rows · first 8",h,fb,W6),
 [("Insulin = 0 في 374 من 768 صف (48.7%)","وSkin = 0 في 227، وBP = 0 في 35، وBMI = 0 في 11"),
  ("متوسط Insulin يتغيّر من 79.8 إلى 155.5","لأن الأصفار كانت تسحبه لتحت")],
 'الصفر هنا مو قيمة.. <span>هو قياس ناقص</span>',"")

# ===== 02 Outliers
rows=[(14,189,60,30.1,59,846),(229,197,70,36.7,31,744),(248,165,90,52.3,23,680),(585,124,76,28.7,52,600),(410,172,68,42.4,28,579),(287,155,84,38.7,34,545),(297,146,70,28.0,29,360),(55,150,66,34.7,42,342)]
h=["","Glucose","BP","BMI","Age","Insulin"]
bef=[[(i,"id"),(g,""),(b,""),(f"{m:.1f}",""),(a,""),(ins,"bad" if ins>361 else "")] for i,g,b,m,a,ins in rows]
aft=[[(i,"id"),(g,""),(b,""),(f"{m:.1f}",""),(a,""),(ins,"fix" if ins>361 else ""),("Outlier · kept" if ins>361 else "—","fix sm" if ins>361 else "mute sm")] for i,g,b,m,a,ins in rows]
B=table("b0","BEFORE · Insulin sorted ↓","394 values · top 8",h,bef,W6)
A=table("b1","AFTER · flagged, not deleted","IQR fence = 361",h+["Flag"],aft,["96px",None,None,None,None,None,"260px"])
ba(2,'القيم المتطرفة <span class="hl">قبل وبعد</span>',B,A,chips(("24 values above Q3 + 1.5·IQR (361)",0),("Median 125 · Max 846",0),("Deleted: 0",0),("Flagged: 24 → sensitivity analysis",1)),"02a_outlier_before_after.html")
fb=[[(i,"id"),(g,""),(b,""),(f"{m:.1f}",""),(a,""),((N(1) if ins==846 else "")+str(ins),"bad ring" if ins>361 else "")] for i,g,b,m,a,ins in rows]
fb[0][1]=(N(2)+"189","bad")
flaw(2,"Outlier · Insulin (µU/mL)",table("b0","BEFORE · Insulin sorted ↓","top 8 of 394",h,fb,W6),
 [("846 أعلى من الوسيط (125) بحوالي 7 مرات","وفي العمود 24 قيمة فوق الحد الأعلى 361"),
  ("لكن نفس الحالة Glucose = 189","يعني الرقم ممكن يكون لمريض حقيقي، مو خطأ إدخال"),
  ("الحذف التلقائي يخفي حالات حقيقية","الحل: نعلّم القيمة، ونحلّل مع وبدون، ونوثّق")],
 'القيمة المتطرفة <span>لا تُحذف تلقائياً</span>',"02b_outlier_flaw.html")

# ===== 03 Implausible
rows=[(2,85,66,29,26.6,31),(4,89,66,23,28.1,21),(7,78,50,32,31.0,26),(19,103,30,38,43.3,33),(126,88,30,42,55.0,26),(580,197,70,99,34.7,62),(598,89,24,19,27.8,21),(600,109,38,18,23.1,26)]
h=["","Glucose","BP","Skin","BMI","Age"]
badbp=lambda v:v<40; badsk=lambda v:v>=99
bef=[[(i,"id"),(g,""),(b,"bad" if badbp(b) else ""),(s,"bad" if badsk(s) else ""),(f"{m:.1f}",""),(a,"")] for i,g,b,s,m,a in rows]
aft=[[(i,"id"),(g,""),(f"{b} ⚑" if badbp(b) else b,"fix" if badbp(b) else ""),(f"{s} ⚑" if badsk(s) else s,"fix" if badsk(s) else ""),(f"{m:.1f}",""),(a,"")] for i,g,b,s,m,a in rows]
B=table("b0","BEFORE · diabetes.csv","no error raised",h,bef,W6)
A=table("b1","AFTER · ⚑ flagged for source check","not used until verified",h,aft,W6)
ba(3,'القيم المستبعدة <span class="hl">قبل وبعد</span>',B,A,chips(("Skin = 99 mm · next highest 63",0),("BP < 40 in 4 rows",0),("Typical BP 64 – 80 · Skin 22 – 36",0),("⚑ 5 values → verify source",1)),"03a_implausible_before_after.html")
fb=[[(i,"id"),(g,""),((N(2) if b==24 else "")+str(b),"bad ring" if badbp(b) else ""),((N(1) if badsk(s) else "")+str(s),"bad ring" if badsk(s) else ""),(f"{m:.1f}",""),(a,"")] for i,g,b,s,m,a in rows]
flaw(3,"Plausibility · SkinThickness · BloodPressure",table("b0","BEFORE · diabetes.csv","no error raised",h,fb,W6),
 [("سُمك جلد 99 مم، والقيمة اللي بعدها 63","فجوة 36 مم عن باقي العمود، والمعتاد 22–36"),
  ("ضغط انبساطي 24، وثلاث قراءات بين 30 و38","المعتاد في الملف 64–80"),
  ("البرنامج ما اعتبرها خطأ","أرقام موجبة وبنفس النوع، فتمرّ بدون أي تنبيه")],
 'سليم برمجياً <span>مو بالضرورة سليم طبياً</span>',"03b_implausible_flaw.html")

# ===== 04 Consistency
rows=[(180,5,130,82,0,39.1,37),(181,6,87,80,0,23.2,32),(182,0,119,64,92,34.9,23),(183,1,0,74,23,27.7,21),(730,2,92,52,0,30.1,22),(731,3,130,78,79,28.4,34),(732,8,120,86,0,28.4,22),(733,2,174,88,120,44.5,24)]
h=["","Preg","Glucose","BP","Insulin","BMI","Age"]
def cls(i,col): 
    return (i==183 and col in("g","in")) or (i==732 and col in("p","a"))
bef=[[(i,"id"),(p,"bad" if cls(i,"p") else ""),(g,"bad" if cls(i,"g") else ""),(b,""),(ins,"bad" if cls(i,"in") else ("mute" if ins==0 else "")),(f"{m:.1f}",""),(a,"bad" if cls(i,"a") else "")] for i,p,g,b,ins,m,a in rows]
aft=[[(i,"id"),(f"{p} ⚑" if i==732 else p,"fix" if i==732 else ""),("NA" if i==183 else g,"fix" if i==183 else ""),(b,""),("NA" if ins==0 else ins,"mute" if ins==0 else ""),(f"{m:.1f}",""),(f"{a} ⚑" if i==732 else a,"fix" if i==732 else "")] for i,p,g,b,ins,m,a in rows]
W7=["96px",None,None,None,None,None,None]
B=table("b0","BEFORE · each column passes","rows 180–183 · 730–733",h,bef,W7)
A=table("b1","AFTER · row-level rules applied","⚑ = verify source",h,aft,W7)
ba(4,'اتساق الصف <span class="hl">قبل وبعد</span>',B,A,chips(("#183: Glucose 0 with Insulin 23 → NA",0),("#732: Age 22 · 8 pregnancies → ⚑",0),("Consistency check = rules across columns",1)),"04a_consistency_before_after.html")
fb=[[(i,"id"),((N(2) if i==732 else "")+str(p),"bad ring" if cls(i,"p") else ""),((N(1) if i==183 else "")+str(g),"bad ring" if cls(i,"g") else ""),(b,""),(ins,"bad ring" if cls(i,"in") else ("mute" if ins==0 else "")),(f"{m:.1f}",""),(a,"bad ring" if cls(i,"a") else "")] for i,p,g,b,ins,m,a in rows]
flaw(4,"Consistency check · row-level",table("b0","BEFORE · each column passes","rows 180–183 · 730–733",h,fb,W7),
 [("الحالة 183: Glucose = 0 مع Insulin = 23","تحليل الدم أُجري، فالصفر هنا خانة لم تُعبّأ ← NA"),
  ("الحالة 732: عمر 22 مع 8 مرات حمل","غير معتاد وليس مستحيلاً ← يستحق مراجعة المصدر"),
  ("كل خانة لحالها تمرّ من الفحص","الخلل يظهر فقط لما نقرأ الصف كاملاً")],
 'اقرأ الصف <span>مو العمود بس</span>',"04b_consistency_flaw.html")

# ===== 05 Mean vs Median
v=[("Glucose",763,"121.7 ± 30.5","0.53","117 (99–141)"),("BP",733,"72.4 ± 12.4","0.13",""),("Skin",541,"29.2 ± 10.5","0.69",""),("Insulin",394,"155.5 ± 118.8","2.17","125 (76–190)"),("BMI",757,"32.5 ± 6.9","0.59","")]
h=["Variable","n","Summary","Skewness"]
W4=["300px","180px",None,"240px"]
bef=[[(a,"l"),(n,""),(s,"bad" if a=="Insulin" else ""),(k,"bad" if a=="Insulin" else "")] for a,n,s,k,_ in v]
aft=[[(a,"l"),(n,""),(md+" †" if a=="Insulin" else s,"fix" if a=="Insulin" else ""),(k,"")] for a,n,s,k,md in v]
B=table("b0","BEFORE · Table 1","mean ± SD for all",h,bef,W4,82)
A=table("b1","AFTER · Table 1","† median (IQR)",h,aft,W4,82)
ba(5,'الجدول الوصفي <span class="hl">قبل وبعد</span>',B,A,chips(("Insulin: mean 155.5 vs median 125",0),("Skewness 2.17",0),("Only 37% of cases above the mean",0),("Skewed → median (IQR)",1)),"05a_mean_median_before_after.html")
fb=[[(a,"l"),(n,""),((N(1)+s) if a=="Insulin" else s,"bad ring" if a=="Insulin" else ""),((N(2)+k) if a=="Insulin" else k,"bad ring" if a=="Insulin" else "")] for a,n,s,k,_ in v]
flaw(5,"Descriptive statistics · Insulin",table("b0","BEFORE · Table 1","mean ± SD for all",h,fb,W4,96),
 [("SD = 118.8 تقريباً بحجم المتوسط","علامة إن التوزيع مو متماثل"),
  ("Skewness = 2.17، والباقي أقل من 0.7","القيم العالية تسحب المتوسط لفوق"),
  ("المتوسط 155.5 أعلى من 63% من الحالات","فما يمثّل الحالة النموذجية، والوسيط 125 أدق")],
 'المتوسط سليم حسابياً <span>لكنه مضلّل هنا</span>',"05b_mean_median_flaw.html")

# ===== 06 Sample size
v=[("Glucose",763),("BP",733),("Skin",541),("Insulin",394),("BMI",757),("All 5 complete",392)]
h=["Variable","n","% of 768"]
W3=[None,"300px","300px"]
bef=[[(a,"l"+(" " if a!="All 5 complete" else "")),(768,"bad" if a in("Skin","Insulin","All 5 complete") else ""),("100%","bad" if a in("Skin","Insulin","All 5 complete") else "")] for a,n in v]
aft=[[(a,"l"),(n,"fix" if n<700 else ""),(f"{n/768*100:.1f}%","fix" if n<700 else "")] for a,n in v]
B=table("b0","BEFORE · Methods","n = 768 for every variable",h,bef,W3,70)
A=table("b1","AFTER · Methods","n after 0 → NA",h,aft,W3,70)
ba(6,'حجم العينة <span class="hl">قبل وبعد</span>',B,A,chips(("Reported n: 768",0),("Complete cases: 392 (51.0%)",1),("Insulin: 394 · Skin: 541",0),("Report both numbers in Methods",0)),"06a_sample_size_before_after.html")
fb=[[(a,"l"),((N(1) if a=="Insulin" else (N(2) if a=="All 5 complete" else ""))+"768","bad ring" if a in("Skin","Insulin","All 5 complete") else ""),("100%","bad ring" if a in("Skin","Insulin","All 5 complete") else "")] for a,n in v]
flaw(6,"Sample size · complete-case analysis",table("b0","BEFORE · Methods","n = 768 for every variable",h,fb,W3,84),
 [("Insulin مكتوب 768، والقيم الفعلية 394","الأصفار انحسبت كقياسات وهي ناقصة"),
  ("التحليل الكامل يدخل فيه 392 حالة بس","يعني نصف العينة تقريباً، مو 768"),
  ("الرقم الحقيقي يُعرف بعد التنظيف","فنذكر العددين في Methods: الكلي والمُحلَّل")],
 'حجم العينة <span>يُحسب بعد التنظيف</span>',"06b_sample_size_flaw.html")

# ===== 07 Log
rows=[(1,148,72,35,"NA",33.6),(3,183,64,"NA","NA",23.3),(8,115,"NA","NA","NA",35.3),(14,189,60,23,846,30.1),(183,"NA",74,20,23,27.7),(580,197,70,99,"NA",34.7)]
h=["","Glucose","BP","Skin","Insulin","BMI"]
special={(14,4),(183,1),(580,3)}
bef=[[(r[0],"id")]+[(val,"bad" if (val=="NA" or (r[0],k+1) in special) else "") for k,val in enumerate(r[1:])] for r in rows]
B=table("b0","BEFORE · diabetes_clean.csv","no record of changes",h,bef,W6,70)
log=[("0 → NA","5 columns","652","→ NA"),("Outlier","Insulin > 361","24","kept · flagged"),("Implausible","Skin 99 · BP &lt; 40","5","verify source"),("Inconsistent","Glucose 0, Insulin &gt; 0","1","→ NA"),("Inconsistent","Age 22 · 8 preg.","1","verify source"),("Final n","complete on 5","392","of 768")]
aft=[[(s,"l"),(r,"l sm"),(n,"fix" if s=="Final n" else ""),(a,"sm"+(" fix" if s=="Final n" else ""))] for s,r,n,a in log]
A=table("b1","AFTER · cleaning_log.xlsx","every change, counted",["Step","Rule","n","Action"],aft,["270px",None,"140px","300px"],70)
ba(7,'التوثيق <span class="hl">قبل وبعد</span>',B,A,chips(("652 values → NA",0),("24 outliers kept",0),("6 values to verify",0),("392 cases analysed",1)),"07a_log_before_after.html")
fb=[[(r[0],"id")]+[(((N(1) if (r[0],k+1)==(3,3) else N(2) if (r[0],k+1)==(14,4) else N(3) if (r[0],k+1)==(183,1) else "")+str(val)),"bad ring" if (val=="NA" or (r[0],k+1) in special) else "") for k,val in enumerate(r[1:])] for r in rows]
flaw(7,"Audit trail · cleaning log",table("b0","BEFORE · diabetes_clean.csv","no record of changes",h,fb,W6,90),
 [("NA هذي: صفر أصلي ولا قيمة انحذفت؟","بدون سجل، ما يقدر أحد يفرّق"),
  ("846 باقية: انفحصت ولا محد انتبه لها؟","القرار موجود بس مو موثّق"),
  ("المشرف والمحكّم ما يشوفون غير النتيجة","السجل يخلّي كل قرار تنظيف قابل للمراجعة")],
 'التنظيف اللي ما يُوثَّق <span>كأنه ما صار</span>',"07b_log_flaw.html")
