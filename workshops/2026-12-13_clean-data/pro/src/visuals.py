"""English data visuals (real rows from the Pima file) rendered to PNG with Chromium."""
import pandas as pd, subprocess, os, html as H
OUT = '/tmp/claude-0/work/pro/vis'; os.makedirs(OUT, exist_ok=True)
df = pd.read_csv('/home/user/GNSS-Error-Analysis/diabetes_cleaning/code_posts/diabetes.csv')
df.index = range(1, len(df) + 1)
CSS = """*{box-sizing:border-box;margin:0;padding:0} body{font-family:'Readex Pro',Arial,sans-serif;background:%s}
.wrap{width:%dpx;height:%dpx;display:flex;flex-direction:column;justify-content:center;gap:22px;padding:%dpx}
.card{background:#fff;border-radius:18px;box-shadow:0 14px 40px rgba(30,59,139,.16);overflow:hidden}
.band{display:flex;justify-content:space-between;align-items:center;padding:12px 18px;color:#fff;font-weight:600;font-size:%dpx}
.band span{font-weight:400;opacity:.85}
.b0{background:#8A90A8}.b1{background:#1E3B8B}
table{width:100%%;border-collapse:collapse;font-size:%dpx}
th{background:#EEF1FA;color:#4A4F63;font-weight:600;padding:8px 6px;text-align:center}
td{padding:7px 6px;text-align:center;border-top:1px solid #E3E7F3;color:#14162E}
td.id{color:#7A8099;background:#F6F7FC}
td.bad{background:#F8E1DC;color:#9A3412;font-weight:700}
td.fix{background:#FBF1C7;font-weight:700}
td.mute{color:#B4B9CC}
.arrow{text-align:center;color:#1E3B8B;font-size:%dpx;font-weight:700;line-height:1}
"""
def table(band, right, cls, cols, rows):
    th = "<th></th>" + "".join(f"<th>{H.escape(c)}</th>" for c in cols)
    tr = "".join("<tr>" + "".join(f'<td class="{k}">{H.escape(str(v))}</td>' for v, k in r) + "</tr>" for r in rows)
    return f'<div class="card"><div class="band {cls}"><div>{band}</div><span>{right}</span></div><table><tr>{th}</tr>{tr}</table></div>'

def page(name, body, w, h, pad=40, bg="#DCE3F7", fs=17):
    html = f"<!doctype html><meta charset=utf-8><style>{CSS % (bg, w, h, pad, fs, fs, fs + 18)}</style><div class='wrap'>{body}</div>"
    p = f'{OUT}/{name}.html'; open(p, 'w').write(html)
    return p, f'{OUT}/{name}.png', w, h

Z = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
short = {"BloodPressure": "BP", "SkinThickness": "Skin", "Pregnancies": "Preg"}
fmt = lambda c, v: f"{v:.1f}" if c == "BMI" else int(v)

def rows_of(ids, cols, mark):
    return [[(i, "id")] + [(*mark(i, c, df.loc[i, c]),) for c in cols] for i in ids]

jobs = []
c6 = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "Age"]
before = table("BEFORE · diabetes.csv", "first 8 of 768", "b0", [short.get(c, c) for c in c6],
               rows_of(range(1, 9), c6, lambda i, c, v: (fmt(c, v), "bad" if c in Z and v == 0 else "")))
after = table("AFTER · 0 set as missing", "first 8 of 768", "b1", [short.get(c, c) for c in c6],
              rows_of(range(1, 9), c6, lambda i, c, v: ("NA" if c in Z and v == 0 else fmt(c, v), "fix" if c in Z and v == 0 else "")))
jobs.append(page("zeros_ba", before + "<div class=\"arrow\">↓</div>" + after, 640, 800, pad=18, fs=13))
jobs.append(page("div_zeros", before, 720, 810, pad=56, fs=18))

top = df.sort_values("Insulin", ascending=False).index[:8].tolist()
c5 = ["Glucose", "BloodPressure", "BMI", "Age", "Insulin"]
jobs.append(page("div_outliers", table("BEFORE · Insulin sorted ↓", "fence = 361", "b0", [short.get(c, c) for c in c5],
              rows_of(top, c5, lambda i, c, v: (fmt(c, v), "bad" if c == "Insulin" and v > 361 else ""))), 720, 810, pad=56, fs=18))

ids = [180, 181, 182, 183, 730, 731, 732, 733]
c6b = ["Pregnancies", "Glucose", "BloodPressure", "Insulin", "BMI", "Age"]
cons = lambda i, c: (i == 183 and c in ("Glucose", "Insulin")) or (i == 732 and c in ("Pregnancies", "Age"))
cb = table("BEFORE · each column passes", "rows 180–183 · 730–733", "b0", [short.get(c, c) for c in c6b],
           rows_of(ids, c6b, lambda i, c, v: (fmt(c, v), "bad" if cons(i, c) else ("mute" if c == "Insulin" and v == 0 else ""))))
ca = table("AFTER · row rules applied", "⚑ = check source", "b1", [short.get(c, c) for c in c6b],
           rows_of(ids, c6b, lambda i, c, v: ("NA" if (i == 183 and c == "Glucose") else (f"{fmt(c, v)} ⚑" if (i == 732 and c in ("Pregnancies", "Age")) else ("NA" if c == "Insulin" and v == 0 else fmt(c, v))),
                                               "fix" if cons(i, c) and c in ("Glucose", "Pregnancies", "Age") else ("mute" if c == "Insulin" and v == 0 else ""))))
jobs.append(page("cons_ba", cb + "<div class=\"arrow\">↓</div>" + ca, 640, 800, pad=18, fs=13))
jobs.append(page("div_cons", cb, 720, 810, pad=56, fs=18))

chat = """<div class="card" style="padding:28px 30px;font-size:19px;line-height:1.55;color:#14162E">
<div style="font-size:13px;font-weight:700;letter-spacing:1.5px;color:#1E3B8B;margin-bottom:8px">YOU ASK</div>
<div style="background:#EEF1FA;border-radius:14px;padding:16px 18px">Which columns contain medically impossible values that should be treated as missing?</div>
<div style="font-size:13px;font-weight:700;letter-spacing:1.5px;color:#9A3412;margin:22px 0 8px">YOU CHECK</div>
<div style="background:#FBF1C7;border-radius:14px;padding:16px 18px">✓ Insulin, SkinThickness, BloodPressure, BMI, Glucose<br>✓ Total = 652 zeros<br>✓ Nothing deleted</div></div>"""
jobs.append(page("div_claude", chat, 720, 810, pad=64, fs=18))

log = table("CLEANING LOG", "every change, counted", "b1", ["Rule", "n", "Decision"],
            [[(s, "id"), (r, ""), (n, "fix" if s == "Final" else ""), (d, "")] for s, r, n, d in
             [("Zeros", "0 in 5 columns", 652, "Missing"), ("Outliers", "Insulin > 361", 24, "Kept + flag"), ("Implausible", "Skin 99 · BP < 40", 5, "Check source"),
              ("Consistency", "Glucose 0, Insulin > 0", 1, "Missing"), ("Consistency", "Age 22 · 8 preg.", 1, "Check source"), ("Final", "Complete on 5", 392, "of 768")]])
jobs.append(page("div_log", log, 720, 810, pad=56, fs=18))

js = "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});\n"
for src, png, w, h in jobs:
    js += f"await p.setViewportSize({{width:{w},height:{h}}});await p.goto('file://{src}');await p.waitForTimeout(250);await p.screenshot({{path:'{png}'}});\n"
js += "await b.close();console.log('vis ok')})();"
open(f'{OUT}/shot.js', 'w').write(js)
subprocess.run(['node', f'{OUT}/shot.js'], check=True)
