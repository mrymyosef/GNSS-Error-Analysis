import ast, io, re, contextlib, html as H, os
import pandas as pd, numpy as np
os.chdir('/tmp/claude-0/work/nb')
NS={"pd":pd,"np":np}
def run(code):
    """exec code like a notebook cell; return (stdout, last value)"""
    tree=ast.parse(code); last=None
    if tree.body and isinstance(tree.body[-1],ast.Expr):
        last=ast.Expression(tree.body.pop().value)
    buf=io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(tree,"<cell>","exec"),NS)
        val=eval(compile(last,"<cell>","eval"),NS) if last else None
    return buf.getvalue(),val

KW=r'\b(import|as|from|for|in|if|else|True|False|None|lambda|print|len)\b'
def hl(code):
    out=[]
    for line in code.split("\n"):
        tokens=re.split(r'(#.*$|"[^"]*"|\'[^\']*\'|\b\d+\.?\d*\b|\b[A-Za-z_]+(?=\()|'+KW+')',line)
        s=''
        for t in tokens:
            if not t: continue
            e=H.escape(t)
            if t.startswith('#'): s+=f'<span class=cm>{e}</span>'
            elif t[0] in '"\'': s+=f'<span class=st>{e}</span>'
            elif re.fullmatch(r'\d+\.?\d*',t): s+=f'<span class=nu>{e}</span>'
            elif re.fullmatch(KW,t): s+=f'<span class=kw>{e}</span>'
            elif re.fullmatch(r'[A-Za-z_]+',t) and re.search(re.escape(t)+r'\(',line): s+=f'<span class=fn>{e}</span>'
            else: s+=e
        out.append(s or '&nbsp;')
    return '<br>'.join(out)

def cells_of(obj):
    """pandas-formatted strings via to_html"""
    if isinstance(obj,pd.Series):
        name=obj.name; obj=obj.to_frame(name if name is not None else "")
        series=True
    else: series=False
    h=obj.to_html(na_rep="NaN")
    heads=[H.unescape(re.sub('<.*?>','',x)) for x in re.findall(r'<th[^>]*>(.*?)</th>',re.search(r'<thead>(.*?)</thead>',h,re.S).group(1),re.S)]
    body=re.search(r'<tbody>(.*?)</tbody>',h,re.S).group(1)
    rows=[]
    for tr in re.findall(r'<tr>(.*?)</tr>',body,re.S):
        idx=H.unescape(re.sub('<.*?>','',re.search(r'<th>(.*?)</th>',tr,re.S).group(1)))
        vals=[H.unescape(x) for x in re.findall(r'<td>(.*?)</td>',tr,re.S)]
        rows.append((idx,vals))
    cols=list(obj.columns)
    return heads[1:len(cols)+1] if not series else ([""] if obj.columns[0]=="" else [str(obj.columns[0])]),cols,rows,obj

def wbr(s): return re.sub(r'(?<=[a-z])(?=[A-Z])','<wbr>',H.escape(s)).replace('_','_<wbr>')
def table_html(obj,mark=lambda i,c,v:"",fs=28,rh=48):
    heads,cols,rows,o=cells_of(obj)
    th='<th></th>'+''.join(f'<th>{wbr(h)}</th>' for h in heads)
    tb=''
    for (idx,vals) in rows:
        tb+=f'<tr><th class=ix>{H.escape(idx)}</th>'
        for c,v in zip(cols,vals):
            k=mark(idx,c,v); tb+=f'<td class="{k}">{H.escape(v)}</td>'
        tb+='</tr>'
    return f'<table style="--fs:{fs}px;--rh:{rh}px"><tr class=hd>{th}</tr>{tb}</table>'

CSS=open('/tmp/claude-0/work/ba/gen2.py').read().split("CSS='''")[1].split("'''")[0]
CSS+='''
.cell{width:100%;margin-top:26px}
.lbl{display:flex;align-items:center;gap:16px;margin-bottom:10px;font-family:"JetBrains Mono";font-size:26px;color:#8a90a8;font-weight:600}
.lbl .t{font-family:Inter;font-size:24px;font-weight:800;letter-spacing:2px;color:#fff;padding:5px 16px;border-radius:14px}
.t0{background:#8a90a8}.t1{background:#1f2a88}.t2{background:#9a3412}
.code{background:#141a3a;color:#e6e9f8;border-radius:22px;padding:22px 30px;font-family:"JetBrains Mono";font-size:25px;line-height:1.55;white-space:nowrap;box-shadow:0 12px 40px rgba(20,26,58,.18)}
.code .cm{color:#7d86ad}.code .st{color:#f2d86b}.code .nu{color:#f0a17f}.code .kw{color:#9fb0ff}.code .fn{color:#7fd6c2}
.out{margin-top:12px;background:#fff;border-radius:22px;padding:16px 22px;box-shadow:0 12px 40px rgba(31,42,138,.08);overflow:hidden}
.out table{width:auto;min-width:40%;border-collapse:collapse;table-layout:auto;margin-left:auto;margin-right:auto}
.out th,.out td{font-family:Inter;font-size:var(--fs);height:var(--rh);padding:0 14px;border:0;text-align:right;background:none;font-weight:500;color:#141a3a}
.out tr.hd th{font-weight:700;color:#141a3a;font-size:calc(var(--fs) - 4px);border-bottom:2px solid #d9ddea;vertical-align:bottom;padding-bottom:8px;line-height:1.15}
.out tr:nth-child(even) td,.out tr:nth-child(even) th.ix{background:#f5f6fb}
.out th.ix{font-weight:700;color:#5b6275;text-align:right}
.out td.bad{background:#f8e1dc !important;color:#9a3412;font-weight:800}
.out td.ring{box-shadow:inset 0 0 0 4px #9a3412}
.out td.fix{background:#faf0c8 !important;font-weight:800}
.out td.nan{color:#9a3412;font-weight:700}
.stdout{font-family:"JetBrains Mono";font-size:28px;line-height:1.5;color:#141a3a;padding:6px 10px;white-space:pre}
.stdout b{background:#f8e1dc;color:#9a3412;padding:0 8px;border-radius:8px}
.chips{margin-top:22px}
.notes{margin-top:24px}
.note{font-size:34px;padding:12px 0}.notes{padding:30px 40px 30px 40px}.notes .num{margin:4px 0 0 0;flex:none;direction:ltr;text-align:center;padding:0}.content{width:1392px;transform-origin:top center}.note small{font-size:28px}
'''
n_cell=[0]
def cell(tag,tcls,code,mark=None,fs=28,rh=48,bold=()):
    n_cell[0]+=1; k=n_cell[0]
    out,val=run(code)
    o=''
    if out.strip():
        s=H.escape(out.rstrip())
        for b in bold: s=s.replace(b,f'<b>{b}</b>',1)
        o+=f'<div class=stdout>{s}</div>'
    if val is not None:
        o+=table_html(val,mark or (lambda i,c,v:""),fs,rh)
    return (f'<div class=cell><div class=lbl><span>In [{k}]:</span><span class="t {tcls}">{tag}</span></div>'
            f'<div class=code>{hl(code)}</div><div class=out>{o}</div></div>')
def page(idx,title,inner,fn,sub=None):
    open(fn,'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="grid"></div><div class="glow1"></div><div class="glow2"></div>
<div class="wrap"><div class="top"><div class="handle">@mrym_data</div><div class="tag">DATA · CLEANING · <b>{idx:02d}</b></div></div>
<div class="title">{title}</div>{f'<div class="sub">{sub}</div>' if sub else ''}<div class="content">{inner}</div></div>
<div class="foot">Pima Indians Diabetes Database · بيانات عامة منشورة</div></body></html>''')
def chips(*c): return '<div class="chips">'+''.join(f'<div class="chip{" y" if y else ""}">{t}</div>' for t,y in c)+'</div>'
def notes(*ns): return '<div class="notes">'+''.join(f'<div class="note"><span class="num">{i+1}</span><div>{a}<small>{b}</small></div></div>' for i,(a,b) in enumerate(ns))+'</div>'
FL='وين <span class="hl">الخلل</span>؟'
ZC=["Glucose","BloodPressure","SkinThickness","Insulin","BMI"]

# ================= 01 zeros
run('import pandas as pd\nimport numpy as np')
c1=cell("BEFORE","t0",'df = pd.read_csv("diabetes.csv")\ndf.head(8)',
   lambda i,c,v:"bad" if c in ZC and v=="0" else "",fs=25,rh=46)
c2=cell("AFTER","t1",'cols = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]\ndf[cols] = df[cols].replace(0, np.nan)\ndf.head(8)',
   lambda i,c,v:"fix" if v=="NaN" else "",fs=25,rh=46)
page(1,'نفس الملف <span class="hl">قبل وبعد</span> التنظيف',c1+c2,"01a_zeros_code.html")
n_cell[0]=0; NS2=dict(NS)
NS.update(raw=pd.read_csv("diabetes.csv"))
f1=cell("WHERE","t2",'raw = pd.read_csv("diabetes.csv")\n(raw[cols] == 0).sum()',lambda i,c,v:"bad" if i in("SkinThickness","Insulin") else "",fs=30,rh=58)
f2=cell("IMPACT","t2",'print(raw["Insulin"].mean().round(1), "→", df["Insulin"].mean().round(1))\nprint((raw[cols] == 0).any(axis=1).sum(), "rows with ≥1 zero")',bold=("79.8","155.5","376"))
page(1,FL,f1+f2+notes(("Insulin: 374 صفر من 768","الصفر هنا قياس ناقص، مو قيمة"),("المتوسط ينقلب من 79.8 إلى 155.5","لأن الأصفار كانت تسحبه لتحت")),"01b_zeros_flaw.html","Hidden missing values · zeros")

# ================= 02 outliers
n_cell[0]=0
c1=cell("BEFORE","t0",'# df: after step 01 (0 → NaN)\ncols = ["Glucose", "BloodPressure", "BMI", "Age", "Insulin"]\ndf.sort_values("Insulin", ascending=False)[cols].iloc[20:28]',
   lambda i,c,v:"bad" if c=="Insulin" and float(v)>360.625 else "",fs=28,rh=46)
c2=cell("AFTER","t1",'q1, q3 = df["Insulin"].quantile([0.25, 0.75])\nupper = q3 + 1.5 * (q3 - q1)\ndf["Insulin_outlier"] = df["Insulin"] > upper      # flag, keep\ndf.sort_values("Insulin", ascending=False)[cols + ["Insulin_outlier"]].iloc[20:28]',
   lambda i,c,v:"fix" if c=="Insulin_outlier" and v=="True" else "",fs=28,rh=46)
page(2,'القيم المتطرفة <span class="hl">قبل وبعد</span>',c1+c2+chips(("upper = 360.625",0),("24 outliers · 0 deleted",1)),"02a_outlier_code.html")
n_cell[0]=0
f1=cell("WHERE","t2",'print(df["Insulin"].median(), df["Insulin"].max(), upper)\nprint((df["Insulin"] > upper).sum(), "values above upper fence")',bold=("846.0","24"))
f2=cell("CHECK","t2",'df.loc[df["Insulin"].idxmax(), ["Glucose", "Insulin", "BMI", "Age"]]',lambda i,c,v:"bad" if i in("Glucose","Insulin") else "",fs=30,rh=56)
page(2,FL,f1+f2+notes(("846 أعلى من الوسيط 125 بحوالي 7 مرات","و24 قيمة فوق الحد 360.6"),("لكن نفس الحالة Glucose = 189","ممكن مريض حقيقي ← لا نحذف تلقائياً")),"02b_outlier_flaw.html","Outlier · Insulin (µU/mL)")

# ================= 03 implausible
n_cell[0]=0
IDX="[1, 3, 6, 18, 125, 579, 597, 599]"
c1=cell("BEFORE","t0",f'cols = ["Glucose", "BloodPressure", "SkinThickness", "BMI", "Age"]\ndf.loc[{IDX}, cols]',
   lambda i,c,v:"bad" if (c=="BloodPressure" and v!="NaN" and float(v)<40) or (c=="SkinThickness" and v!="NaN" and float(v)>80) else "",fs=28,rh=46)
c2=cell("AFTER","t1",f'implausible = (df["SkinThickness"] > 80) | (df["BloodPressure"] < 40)\ndf["check_source"] = implausible\ndf.loc[{IDX}, cols + ["check_source"]]',
   lambda i,c,v:"fix" if c=="check_source" and v=="True" else "",fs=28,rh=46)
page(3,'القيم المستبعدة <span class="hl">قبل وبعد</span>',c1+c2+chips(("5 values → check_source",1),("no error raised by pandas",0)),"03a_implausible_code.html")
n_cell[0]=0
f1=cell("WHERE","t2",'df[["BloodPressure", "SkinThickness"]].describe().round(1)',
   lambda i,c,v:"bad ring" if (i=="min" and c=="BloodPressure") or (i=="max" and c=="SkinThickness") else ("fix" if i in("25%","75%") else ""),fs=30,rh=52)
f2=cell("CHECK","t2",'print(df["SkinThickness"].nlargest(3).tolist())\nprint(df["BloodPressure"].nsmallest(4).tolist())',bold=("99.0","24.0"))
page(3,FL,f1+f2+notes(("أعلى سُمك جلد 99، واللي بعدها 63","والمعتاد (25%–75%) بين 22 و36"),("أقل ضغط 24، والمعتاد بين 64 و80","أرقام سليمة برمجياً ← نرجع للمصدر")),"03b_implausible_flaw.html","Plausibility check · describe()")

# ================= 04 consistency
n_cell[0]=0
RI="[179, 180, 181, 182, 729, 730, 731, 732]"
def m4(i,c,v,after=False):
    if i=="182" and c in("Glucose","Insulin"): return "bad"
    if i=="731" and c in("Pregnancies","Age"): return "bad"
    return ""
c1=cell("BEFORE","t0",f'cols = ["Pregnancies", "Glucose", "BloodPressure", "Insulin", "BMI", "Age"]\nraw.loc[{RI}, cols]',m4,fs=27,rh=46)
c2=cell("AFTER","t1",'r1 = (raw["Glucose"] == 0) & (raw["Insulin"] > 0)\nr2 = (raw["Age"] <= 22) & (raw["Pregnancies"] >= 7)\nraw["check"] = np.select([r1, r2], ["Glucose→NaN", "verify"], "")\n'+f'raw.loc[{RI}, cols + ["check"]]',
   lambda i,c,v:"fix" if c=="check" and v else "",fs=27,rh=46)
page(4,'اتساق الصف <span class="hl">قبل وبعد</span>',c1+c2,"04a_consistency_code.html")
n_cell[0]=0
f1=cell("WHERE","t2",'print(r1.sum(), "row:  Glucose = 0 but Insulin > 0")\nprint(r2.sum(), "row:  Age ≤ 22 with ≥ 7 pregnancies")\nraw.loc[r1 | r2, cols]',m4,fs=30,rh=58)
page(4,FL,f1+notes(("الصف 182: Glucose = 0 مع Insulin = 23","تحليل الدم أُجري ← الصفر خانة ناقصة ← NaN"),("الصف 731: عمر 22 مع 8 مرات حمل","غير معتاد وليس مستحيلاً ← يستحق مراجعة المصدر"),("كل عمود لحاله يمرّ من الفحص","الخلل يظهر لما نقرأ الصف كاملاً")),"04b_consistency_flaw.html","Consistency check · row-level rules")

# ================= 05 mean vs median
n_cell[0]=0
c1=cell("BEFORE","t0",'cols = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]\ndf[cols].agg(["count", "mean", "std"]).T.round(1)',
   lambda i,c,v:"bad" if i=="Insulin" and c in("mean","std") else "",fs=30,rh=52)
c2=cell("AFTER","t1",'t = df[cols].agg(["mean", "median", "skew"]).T.round(2)\nt["report"] = np.where(t["skew"].abs() > 1, "median (IQR)", "mean ± SD")\nt',
   lambda i,c,v:"fix" if i=="Insulin" and c in("median","skew","report") else "",fs=30,rh=52)
page(5,'الجدول الوصفي <span class="hl">قبل وبعد</span>',c1+c2+chips(("Insulin → median (IQR) = 125 (76.2–190)",1)),"05a_mean_median_code.html")
n_cell[0]=0
f1=cell("WHERE","t2",'ins = df["Insulin"].dropna()\nprint("skew:", ins.skew().round(2))\nprint("above mean:", (ins > ins.mean()).mean().round(2))\nins.describe().round(1)',
   lambda i,c,v:"bad ring" if i in("mean","std") else ("fix" if i=="50%" else ""),fs=30,rh=50,bold=("2.17","0.37"))
page(5,FL,f1+notes(("std = 118.8 تقريباً بحجم المتوسط 155.5","والالتواء 2.17"),("37% بس من الحالات فوق المتوسط","فالمتوسط ما يمثّل الحالة النموذجية ← الوسيط 125")),"05b_mean_median_flaw.html","Descriptive statistics · Insulin")

# ================= 06 sample size
n_cell[0]=0
c1=cell("BEFORE","t0",'n = raw[cols].count()\nn["complete_cases"] = len(raw.dropna(subset=cols))\nn',
   lambda i,c,v:"bad" if i in("SkinThickness","Insulin","complete_cases") else "",fs=30,rh=48)
c2=cell("AFTER","t1",'n = df[cols].count()\nn["complete_cases"] = len(df.dropna(subset=cols))\nn',
   lambda i,c,v:"fix" if i in("SkinThickness","Insulin","complete_cases") else "",fs=30,rh=48)
page(6,'حجم العينة <span class="hl">قبل وبعد</span>',c1+c2+chips(("768 → 392 complete cases (51%)",1)),"06a_sample_size_code.html")
n_cell[0]=0
f1=cell("WHERE","t2",'print(len(raw), "rows in file")\nprint(len(df.dropna(subset=cols)), "complete cases")\ndf[cols].isna().sum()',
   lambda i,c,v:"bad" if i in("SkinThickness","Insulin") else "",fs=30,rh=52,bold=("392",))
page(6,FL,f1+notes(("دالة count تعدّ الأصفار كقياسات","فتعطيك 768 للكل، وهو رقم غير حقيقي"),("بعد التنظيف: 392 حالة مكتملة بس","نذكر العددين في Methods")),"06b_sample_size_flaw.html","Sample size · complete-case analysis")

# ================= 07 log
n_cell[0]=0
df_clean=NS["df"].drop(columns=["Insulin_outlier","check_source"])
df_clean.to_csv("diabetes_clean.csv",index=False)
C7=["Glucose","BloodPressure","SkinThickness","Insulin","BMI"]
c1=cell("BEFORE","t0",'clean = pd.read_csv("diabetes_clean.csv")\nclean.loc[[0, 2, 7, 13, 182, 579], cols]',
   lambda i,c,v:"bad" if v=="NaN" or (i=="13" and c=="Insulin") or (i=="579" and c=="SkinThickness") else "",fs=28,rh=46)
c2=cell("AFTER","t1",'log = pd.DataFrame({\n    "step": ["0 → NaN", "outlier", "implausible", "inconsistent", "complete"],\n    "n": [(raw[cols] == 0).sum().sum(), df["Insulin_outlier"].sum(),\n          implausible.sum(), (r1 | r2).sum(), len(df.dropna(subset=cols))],\n    "action": ["NaN", "kept + flag", "verify", "NaN / verify", "analysed"]})\nlog',
   lambda i,c,v:"fix" if c=="n" else "",fs=30,rh=48)
page(7,'التوثيق <span class="hl">قبل وبعد</span>',c1+c2,"07a_log_code.html")
n_cell[0]=0
f1=cell("WHERE","t2",'print(clean.isna().sum().sum(), "NaN in file")\nprint("why? which were zeros, which were removed?")\nclean.loc[[2, 13, 182], cols]',
   lambda i,c,v:"bad ring" if v=="NaN" or (i=="13" and c=="Insulin") else "",fs=30,rh=56,bold=("652",))
page(7,FL,f1+notes(("652 NaN: صفر أصلي ولا قيمة انحذفت؟","بدون سجل ما أحد يقدر يفرّق"),("846 باقية: انفحصت ولا محد انتبه لها؟","السجل يخلّي كل قرار قابل للمراجعة")),"07b_log_flaw.html","Audit trail · cleaning log")
print("ok")
