import re,os
base=open('/tmp/claude-0/work/post.html').read()
css=re.search(r'<style>(.*?)</style>',base,re.S).group(1)
css+='''
.tag b{color:#1f2a8a}
.card .lab{font-size:30px}
.c3{background:#fff}
.mid{font-size:96px}
.three{grid-template-columns:1fr 1fr 1fr}
.three .big{font-size:96px}
.ar{font-family:"IBM Plex Sans Arabic";direction:rtl}
.para{font-family:"IBM Plex Sans Arabic";direction:rtl;font-size:34px;line-height:1.55;color:#2a3050;font-weight:500}
.cols{display:flex;align-items:flex-end;gap:7px;height:330px;position:relative;padding-top:10px}
.cols .b{flex:1;background:#c9cee6;border-radius:8px 8px 0 0;position:relative}
.cols .b.hot{background:#9a3412}
.fence{position:absolute;left:0;right:0;border-top:4px dashed #1f2a8a}
.fence span{position:absolute;right:0;top:-50px;background:#1f2a8a;color:#fff;font-size:26px;font-weight:700;padding:4px 16px;border-radius:20px}
.vlab{position:absolute;top:-38px;left:50%;transform:translateX(-50%);font-size:22px;font-weight:800;color:#9a3412;white-space:nowrap}
.axisnote{display:flex;justify-content:space-between;font-size:24px;color:#8a90a8;margin-top:12px;font-weight:600}
.steps{display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px}
.step{background:#f6f7fc;border-radius:24px;padding:26px 28px;font-family:"IBM Plex Sans Arabic";direction:rtl}
.step .q{font-size:32px;font-weight:700;color:#1f2a8a}
.step .a{font-size:28px;margin-top:8px;color:#2a3050;font-weight:500;line-height:1.45}
.chips{display:flex;gap:16px;align-items:center;flex-wrap:wrap}
.chip{font-size:40px;font-weight:800;padding:14px 26px;border-radius:22px;background:#eef1fa;color:#5b6275;min-width:120px;text-align:center}
.chip.hot{background:#f8e1dc;color:#9a3412;box-shadow:inset 0 0 0 4px #9a3412}
.gap{font-size:26px;font-weight:700;color:#9a3412;font-family:"IBM Plex Sans Arabic";direction:rtl}
.range{margin-top:18px;font-size:28px;color:#5b6275;font-weight:600}
.range b{color:#141a3a}
table.rowt{width:100%;border-collapse:separate;border-spacing:8px 0}
.rowt th{font-size:24px;color:#8a90a8;font-weight:700;padding-bottom:10px;letter-spacing:.5px}
.rowt td{font-size:42px;font-weight:700;text-align:center;background:#f6f7fc;border-radius:18px;height:88px;color:#2a3050}
.rowt td.hot{background:#f8e1dc;color:#9a3412;box-shadow:inset 0 0 0 4px #9a3412}
.rowt td.na{color:#b8bdd0;font-size:32px}
.rowt td.id{background:none;color:#8a90a8;font-size:28px}
.verdict{margin-top:20px;display:flex;justify-content:space-between;align-items:center;gap:20px}
.pill{font-family:"IBM Plex Sans Arabic";direction:rtl;font-size:30px;font-weight:700;padding:10px 26px;border-radius:30px}
.pill.err{background:#9a3412;color:#fff}.pill.rev{background:#f2d86b;color:#141a3a}
.hist{display:flex;align-items:flex-end;gap:6px;height:300px;position:relative}
.hist .b{flex:1;background:#c9cee6;border-radius:8px 8px 0 0}
.vline{position:absolute;top:-10px;bottom:0;border-left:5px solid}
.vline span{position:absolute;top:-46px;font-size:26px;font-weight:800;white-space:nowrap;padding:4px 14px;border-radius:18px}
.funnel .fr{display:grid;grid-template-columns:300px 1fr 130px;gap:22px;align-items:center;height:74px}
.funnel .fl{font-size:30px;font-weight:600;color:#2a3050}
.funnel .fl small{display:block;font-size:22px;color:#8a90a8;font-weight:600}.funnel .fl small.drop{color:#9a3412}
.funnel .ft{height:44px;background:#eef1fa;border-radius:22px;overflow:hidden}
.funnel .fb{height:100%;background:#1f2a8a;border-radius:22px}
.funnel .fn{font-size:36px;font-weight:800;text-align:right}
.drop{color:#9a3412;font-size:24px;font-weight:700}
.quote{background:#141a3a;color:#fff;border-radius:28px;padding:30px 38px;font-size:30px;line-height:1.5;font-weight:500}
.quote .ar{font-size:32px;margin-top:14px;color:#f2d86b;font-weight:600}
table.log{width:100%;border-collapse:collapse}
.log th{font-size:24px;color:#8a90a8;text-align:left;font-weight:700;padding:0 0 14px;letter-spacing:1px}
.log td{font-size:29px;padding:15px 0;border-top:1px solid #eef1fa;vertical-align:middle}
.log td.n{font-weight:800;font-size:34px;text-align:right;padding-right:26px;color:#1f2a8a}
.log td.act{font-family:"IBM Plex Sans Arabic";direction:rtl;text-align:right;font-weight:600}
.act span{padding:6px 18px;border-radius:20px;font-size:26px}
.k1{background:#f2d86b}.k2{background:#eef1fa;color:#1f2a8a}.k3{background:#f8e1dc;color:#9a3412}
.total td{border-top:3px solid #1f2a8a;font-weight:800}
'''
def page(idx,title,sub,body,take,fname):
    h=f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="grid"></div><div class="glow1"></div><div class="glow2"></div><div class="wrap">
<div class="top"><div class="handle">@mrym_data</div><div class="tag">DATA · CLEANING · <b>{idx:02d}</b></div></div>
<div class="title">{title}</div><div class="sub">{sub}</div>{body}
<div class="take">{take}</div></div>
<div class="foot">Pima Indians Diabetes Database · n = 768 · بيانات عامة منشورة</div></body></html>'''
    open(fname,'w').write(h)

# ---------- 02 Outlier
top=[846,744,680,600,579,545,543,540,510,495,495,485,480,480,478,474,465,440,415,402,392,387,375,370,360,342,335,330,328,326,325,325,325,321,318,310,304,300,293,293]
H=330; mx=900
bars=''.join(f'<div class="b{" hot" if v>361 else ""}" style="height:{v/mx*100:.1f}%">{"<div class=vlab>846</div>" if v==846 else ""}</div>' for v in top)
fence=f'<div class="fence" style="bottom:{361/mx*100:.1f}%"><span>IQR upper fence = 361</span></div>'
body=f'''<div class="hero three">
<div class="card c3"><div class="lab">Median Insulin</div><div class="big">125</div><div class="note">الوسيط</div></div>
<div class="card c3"><div class="lab">Max</div><div class="big" style="color:#9a3412">846</div><div class="note">أعلى قيمة</div></div>
<div class="card c1"><div class="lab">Above Q3 + 1.5·IQR</div><div class="big">24</div><div class="note">قيمة فوق الحد</div></div></div>
<div class="panel"><div class="ph"><div class="en">INSULIN · TOP 40, SORTED</div><div class="ar">العمود مرتّب تنازلياً</div></div>
<div class="cols">{bars}{fence}</div>
<div class="axisnote"><span>Q1 = 76 · Q3 = 190 · IQR = 114</span><span>n = 394 (after 0 → NA)</span></div></div>
<div class="panel"><div class="ph"><div class="en">BEFORE YOU DELETE</div><div class="ar">قبل الحذف.. نسأل</div></div>
<div class="steps">
<div class="step"><div class="q">خطأ إدخال؟</div><div class="a">نصحّحه من المصدر، أو نحوّله NA</div></div>
<div class="step"><div class="q">مريض حقيقي؟</div><div class="a">نحتفظ به. الحالة 14: Insulin 846 مع Glucose 189</div></div>
<div class="step"><div class="q">ما نقدر نحسم؟</div><div class="a">نحلّل مع القيمة وبدونها، ونوثّق القرار</div></div>
</div></div>'''
page(2,'قيمة <span class="hl">متطرفة</span>.. نحذفها؟','Outlier · Insulin (µU/mL) · IQR rule',body,'القيمة المتطرفة <span>لا تُحذف تلقائياً</span>','02_outlier.html')

# ---------- 03 implausible
body='''<div class="hero">
<div class="card c1"><div class="lab">SkinThickness (mm)</div><div class="big">99</div><div class="note">والقيمة اللي بعدها مباشرة 63</div></div>
<div class="card c2"><div class="lab">Diastolic BP (mm Hg)</div><div class="big">24</div><div class="note">والمعتاد في الملف بين 64 و 80</div></div></div>
<div class="panel"><div class="ph"><div class="en">SKINTHICKNESS · HIGHEST 5</div><div class="ar">أعلى 5 قيم</div></div>
<div class="chips"><div class="chip hot">99</div><div class="gap">← فجوة 36 مم →</div><div class="chip">63</div><div class="chip">60</div><div class="chip">56</div><div class="chip">54</div></div>
<div class="range">Typical range (IQR): <b>22 – 36 mm</b> · median 29 · case #580</div></div>
<div class="panel"><div class="ph"><div class="en">BLOOD PRESSURE · LOWEST 5</div><div class="ar">أقل 5 قراءات</div></div>
<div class="chips"><div class="chip hot">24</div><div class="chip hot">30</div><div class="chip hot">30</div><div class="chip hot">38</div><div class="chip">40</div></div>
<div class="range">Typical range (IQR): <b>64 – 80 mm Hg</b> · median 72 · 4 readings below 40</div></div>
<div class="panel"><div class="para">البرنامج ما يعتبرها خطأ: أرقام موجبة وفي نفس النوع. لكنها لا تشبه باقي العمود، وقد تكون خطأ كتابة (مثل 9 ← 99) أو قراءة حقيقية نادرة. <b>نرجع للمصدر قبل الاعتماد عليها.</b></div></div>'''
page(3,'مقبول <span class="hl">حسابياً</span>.. مستبعد طبياً','Plausibility check · SkinThickness · BloodPressure',body,'الرقم السليم برمجياً <span>مو بالضرورة سليم</span>','03_implausible.html')

# ---------- 04 consistency
def row(idn,vals,hot,na=()):
    cells=''.join(f'<td class="{"hot" if k in hot else ("na" if k in na else "")}">{v}</td>' for k,v in vals)
    return f'<tr><td class="id">#{idn}</td>{cells}</tr>'
hdr='<tr><th></th>'+''.join(f'<th>{h}</th>' for h in ["Preg","Glucose","BP","Insulin","BMI","Age"])+'</tr>'
r1=row(732,[("p",8),("g",120),("b",86),("i","NA"),("m",28.4),("a",22)],{"p","a"},{"i"})
r2=row(183,[("p",1),("g",0),("b",74),("i",23),("m",27.7),("a",21)],{"g","i"})
body=f'''<div class="panel" style="margin-top:44px"><div class="ph"><div class="en">CASE 1 · AGE vs PREGNANCIES</div><div class="ar">عمر 22 و8 مرات حمل</div></div>
<table class="rowt">{hdr}{r1}</table>
<div class="verdict"><div class="para" style="font-size:30px">غير معتاد، لكنه ليس مستحيلاً</div><div class="pill rev">يستحق مراجعة المصدر</div></div></div>
<div class="panel"><div class="ph"><div class="en">CASE 2 · GLUCOSE vs INSULIN</div><div class="ar">Glucose = 0 مع Insulin مسجّل</div></div>
<table class="rowt">{hdr}{r2}</table>
<div class="verdict"><div class="para" style="font-size:30px">تحليل الدم أُجري (Insulin = 23)، فالصفر هنا خانة لم تُعبّأ</div><div class="pill err">Glucose → NA</div></div></div>
<div class="panel"><div class="ph"><div class="en">CONSISTENCY CHECK</div><div class="ar">فحص الاتساق</div></div>
<div class="para">كل عمود لحاله يمرّ من الفحص: العمر 22 طبيعي، و8 حمل موجودة في الملف، و23 قيمة إنسولين عادية. <b>المشكلة تظهر فقط لما نقرأ الصف كاملاً</b>، لذلك نكتب قواعد تربط الأعمدة ببعض.</div></div>'''
page(4,'كل عمود سليم.. <span class="hl">والصف</span> لا','Consistency check · row-level rules',body,'اقرأ الصف <span>مو العمود بس</span>','04_consistency.html')

# ---------- 05 mean vs median
hc=[37,107,95,66,32,19,13,5,3,8,4,1,1,1,1,0,1]
hb=''.join(f'<div class="b" style="height:{v/107*100:.1f}%"></div>' for v in hc)
w=850
body=f'''<div class="hero">
<div class="card c2"><div class="lab">Mean Insulin</div><div class="big">155.5</div><div class="note">المتوسط يسحبه الطرف العالي</div></div>
<div class="card c1"><div class="lab">Median Insulin</div><div class="big">125</div><div class="note">الوسيط يمثّل الحالة النموذجية</div></div></div>
<div class="panel"><div class="ph"><div class="en">DISTRIBUTION · n = 394</div><div class="ar">شكل التوزيع</div></div>
<div class="hist" style="margin-top:56px">{hb}
<div class="vline" style="left:{125/w*100:.1f}%;border-color:#1f2a8a"><span style="background:#1f2a8a;color:#fff;right:8px">Median 125</span></div>
<div class="vline" style="left:{155.5/w*100:.1f}%;border-color:#c9a227"><span style="background:#f2d86b;left:8px">Mean 155.5</span></div></div>
<div class="axisnote"><span>0</span><span>200</span><span>400</span><span>600</span><span>850 µU/mL</span></div>
<div class="range">Right-skewed (skewness = 2.17) · only 37% of cases are above the mean</div></div>
<div class="panel"><div class="ph"><div class="en">IN THE DESCRIPTIVE TABLE</div><div class="ar">وش نكتب في الجدول؟</div></div>
<div class="quote">Insulin, µU/mL — <b>median (IQR): 125 (76 – 190)</b>
<div class="ar">التوزيع ملتوي ← نكتب الوسيط والمدى الربيعي، ونذكر السبب في Methods</div></div></div>'''
page(5,'<span class="hl">Mean</span> أم Median؟','Descriptive statistics after cleaning · Insulin',body,'المتوسط سليم حسابياً.. <span>لكنه مضلّل هنا</span>','05_mean_median.html')

# ---------- 06 sample size
fun=[("All records","",768,""),("+ valid Glucose","",763,"−5"),("+ valid BMI","",752,"−11"),("+ valid BP","",724,"−28"),("+ valid Skin","",532,"−192"),("+ valid Insulin","",392,"−140")]
fr=''.join(f'<div class="fr"><div class="fl">{a}{f"<small class=drop>{d} cases</small>" if d else "<small>starting point</small>"}</div><div class="ft"><div class="fb" style="width:{n/768*100:.1f}%;{"background:#9a3412" if n==392 else ""}"></div></div><div class="fn">{n}</div></div>' for a,_,n,d in fun)
body=f'''<div class="hero">
<div class="card c3"><div class="lab">Records in file</div><div class="big">768</div><div class="note">قبل التنظيف</div></div>
<div class="card c1"><div class="lab">Complete cases (5 variables)</div><div class="big">392</div><div class="note">بعد التنظيف · 51% فقط</div></div></div>
<div class="panel"><div class="ph"><div class="en">COMPLETE-CASE FUNNEL</div><div class="ar">كيف نزل العدد؟</div></div>
<div class="funnel">{fr}</div></div>
<div class="panel"><div class="ph"><div class="en">IN METHODS</div><div class="ar">نذكر العددين</div></div>
<div class="quote">Of 768 records, 392 (51.0%) had complete data on all five clinical variables and were included in the complete-case analysis.</div></div>'''
page(6,'كم حالة <span class="hl">تبقى</span> فعلاً؟','Sample size after cleaning · complete-case analysis',body,'حجم العينة الحقيقي <span>يُعرف بعد التنظيف</span>','06_sample_size.html')

# ---------- 07 log
log=[("Zeros recoded","Glucose, BP, Skin, Insulin, BMI = 0","652",'<span class="k2">تحويل إلى NA</span>'),
     ("Outliers","Insulin > Q3 + 1.5·IQR (361)","24",'<span class="k1">مُبقاة + Sensitivity</span>'),
     ("Implausible","Skin = 99 · BP < 40","5",'<span class="k1">مراجعة المصدر</span>'),
     ("Inconsistent","Glucose 0 with Insulin > 0","1",'<span class="k2">NA ضمن الـ652</span>'),
     ("Inconsistent","Age 22 with 8 pregnancies","1",'<span class="k1">مراجعة المصدر</span>'),
     ("Final sample","Complete on 5 variables","392",'<span class="k3">من أصل 768</span>')]
rows=''.join(f'<tr{" class=total" if s=="Final sample" else ""}><td style="font-weight:700">{s}</td><td style="color:#5b6275">{r}</td><td class="n">{n}</td><td class="act">{a}</td></tr>' for s,r,n,a in log)
body=f'''<div class="hero three">
<div class="card c3"><div class="lab">Values → NA</div><div class="big">652</div><div class="note">قيمة</div></div>
<div class="card c2"><div class="lab">Flagged</div><div class="big">30</div><div class="note">Outlier + مراجعة</div></div>
<div class="card c1"><div class="lab">Analysed</div><div class="big">392</div><div class="note">حالة مكتملة</div></div></div>
<div class="panel"><div class="ph"><div class="en">CLEANING LOG · diabetes.csv</div><div class="ar">ورقة واحدة تلخّص كل شيء</div></div>
<table class="log"><tr><th>STEP</th><th>RULE</th><th style="text-align:right;padding-right:26px">N</th><th style="text-align:right">ACTION</th></tr>{rows}</table></div>
<div class="panel"><div class="para">هذي الورقة تخلّي شغل التنظيف <b>مرئياً للمشرف والمحكّم</b>: أي قاعدة طُبّقت، على كم قيمة، وماذا فعلنا بها. تُرفق مع الملف وتُلخَّص في Methods.</div></div>'''
page(7,'سجل <span class="hl">التنظيف</span>','Cleaning log · audit trail',body,'التنظيف اللي ما يُوثَّق <span>كأنه ما صار</span>','07_cleaning_log.html')
