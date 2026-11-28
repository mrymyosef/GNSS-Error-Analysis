import sys, subprocess
sys.path.insert(0, '/tmp/claude-0/work/pro')
from engine import Slide, html_doc, pptx_js, W, HGT
from components import *

V = '/tmp/claude-0/work/pro/vis/'
POST = {k: V + f'{k}.png' for k in ['zeros_ba','cons_ba','div_zeros','div_outliers','div_cons','div_claude','div_log']}
LABEL = "Part 02 · Data Cleaning"
S = []

def new(bg="bg"):
    s = Slide(bg); S.append(s); return s

def img(s, x, y, w, h, k, fit="cover", r=18):
    s.img(x, y, w, h, "file://" + POST[k], fit=fit, r=r); s.items[-1]["localsrc"] = POST[k]

def divider(num, title, sub, k, notes=""):
    s = new("navy")
    img(s, 720, 0, 720, 810, k, r=0)
    s.text(MX, 300, 560, 32, [(f" {num} ", {"hl": "yellow", "color": "ink", "weight": 600})], size=18)
    s.text(MX, 350, 580, 150, title, size=50, weight=700, color="card", lh=1.15)
    s.text(MX, 510, 560, 100, sub, size=20, color="soft", lh=1.5)
    s.notes = notes
    return s

# 1 · cover -------------------------------------------------------------
s = new("cover")
s.text(MX, 62, 700, 30, [(" Part 02 of 04 ", {"hl": "yellow", "weight": 600}), ("   Foundations of Data Analytics & Statistical Thinking", {"color": "body"})], size=16, valign="middle")
s.text(MX, 190, 640, 200, "Data\nCleaning", size=80, weight=700, lh=1.05)
s.text(MX, 400, 640, 120, "Real data is messy. Find the missing values hiding as zeros, the outliers and the impossible entries, and write down every decision before you analyse.", size=21, color="body", lh=1.55)
s.text(MX, 556, 640, 30, [("Maryam Alburai", {"weight": 600}), (" · Senior Data Analyst", {"color": "body"})], size=18, valign="middle")
img(s, 812, 62, 540, 480, "div_outliers", r=22)
s.circle(1300, 492, 92, fill="yellow")
parts = [("PART 01", "Statistics Fundamentals"), ("PART 02", "Data Cleaning"), ("PART 03", "Restructuring & Reshaping Data"), ("PART 04", "Data Analysis")]
for i, (a, b) in enumerate(parts):
    x = MX + i * 322; act = i == 1
    s.rect(x, 628, 306, 112, fill="navy" if act else "card", r=14, border=None if act else "line", bw=1.5)
    s.text(x + 20, 646, 270, 22, a, size=15, weight=700, color="card" if act else "ink")
    s.text(x + 20, 672, 270, 56, b, size=16, color="card" if act else "body", lh=1.3)
s.notes = "Welcome. This part takes 60 minutes. Every example uses one public file: the Pima Indians Diabetes Database, 768 cases. No client data."

# 2 · learning outcomes --------------------------------------------------
s = new(); header(s, "Part 02", "Learning outcomes", "By the end of this part you will be able to…")
card(s, MX, TOP, 620, 380); card(s, MX + 644, TOP, 620, 380)
label(s, MX + 32, TOP + 32, 500, "Think")
label(s, MX + 676, TOP + 32, 500, "Do in SPSS")
L1 = ["Explain why a “ready” file is rarely ready", "Tell a missing value from a real zero", "Decide whether to keep, fix or flag an outlier", "Spot rows whose columns contradict each other"]
L2 = ["Define codes as missing in Variable View", "Find outliers with Explore and a boxplot", "Flag cases with Compute instead of deleting them", "Keep a cleaning log with Paste and a Syntax file"]
for j, L in enumerate([L1, L2]):
    for i, t in enumerate(L):
        y = TOP + 76 + i * 70
        s.circle(MX + 32 + j * 644, y + 4, 22, fill="yellow"); s.text(MX + 32 + j * 644, y + 4, 22, 22, "✓", size=13, weight=700, align="center", valign="middle")
        s.text(MX + 68 + j * 644, y, 520, 60, t, size=19, color="ink", lh=1.35)
callout(s, MX, TOP + 404, CW, 84, [("Everything later in the course depends on this part: ", {}), ("analysis on uncleaned data gives confident, wrong numbers.", {"color": "navy", "weight": 600})], size=18)

# 3 · divider 2.1 ----------------------------------------------------------
divider("2.1", "Why “ready” data\nisn’t ready", "The software calculates whatever you give it. Checking is your job.", "div_log")

# 4 · the file looks ready -------------------------------------------------
s = new(); header(s, "2.1", "A first look", "The file looks ready. Is it?")
card(s, MX, TOP, 600, 430, fill="cream", border="cream")
label(s, MX + 36, TOP + 36, 520, "Mean insulin in Descriptives")
s.text(MX + 36, TOP + 76, 520, 150, "79.8", size=120, weight=700, color="navy", lh=1)
s.text(MX + 36, TOP + 250, 520, 30, "Analyze › Descriptive Statistics › Descriptives", size=16, color="body")
s.text(MX + 36, TOP + 310, 520, 90, "SPSS gives no warning. The number looks normal.", size=20, color="ink", lh=1.45)
card(s, MX + 624, TOP, 640, 430)
label(s, MX + 660, TOP + 36, 560, "Ask the room")
s.text(MX + 660, TOP + 72, 570, 120, "Would you put this number in your thesis?", size=30, weight=700, color="ink", lh=1.25)
s.text(MX + 660, TOP + 200, 570, 200, [("Hold the answer. By the end of 2.2 the same column gives a mean of ", {}), ("155.5", {"color": "navy", "weight": 700}), (" — almost double — after one cleaning step.", {})], size=20, color="body", lh=1.55)
s.notes = "Open the file in SPSS, run Descriptives on Insulin. Say: SPSS reports 79.8 and gives no warning. Ask the room if they trust it. Don’t reveal the answer yet."

# 5 · four problems ------------------------------------------------------
s = new(); header(s, "2.1", "The map", "Four problems this part fixes")
probs = [("0", "Zeros as missing", "A test that wasn’t done is recorded as 0", "2.2"), ("!", "Outliers", "Extreme values: real patients or typing errors?", "2.3"),
         ("≠", "Inconsistent rows", "Each column passes, the row doesn’t", "2.4"), ("✎", "No cleaning log", "Decisions nobody can see or repeat", "2.6")]
for i, (ic, t, b, sec) in enumerate(probs):
    x = MX + i * 322
    card(s, x, TOP, 306, 340); s.rect(x, TOP, 306, 8, fill="navy" if i < 2 else "soft", r=4)
    s.circle(x + 28, TOP + 40, 56, fill="tag"); s.text(x + 28, TOP + 40, 56, 56, ic, size=26, weight=700, color="navy", align="center", valign="middle")
    s.text(x + 28, TOP + 118, 260, 40, t, size=24, weight=700)
    s.text(x + 28, TOP + 164, 252, 110, b, size=18, color="body", lh=1.45)
    tag(s, x + 28, TOP + 286, "Section " + sec)
callout(s, MX, TOP + 372, CW, 84, [("All examples: ", {}), ("Pima Indians Diabetes Database", {"color": "navy", "weight": 600}), (" · 768 women · public data (Smith et al., 1988).", {})])

# 6 · divider 2.2 -----------------------------------------------------------
divider("2.2", "Missing values\nhiding as zeros", "When a measurement wasn’t taken, many files record a 0 instead of leaving the cell empty.", "div_zeros")

# 7 · a zero that isn't a value ---------------------------------------------
s = new(); header(s, "2.2", "The problem", "A zero that isn’t a value")
stat(s, MX, TOP, 400, 220, "374", "of 768 women have Insulin = 0 (48.7%)", color="rust")
stat(s, MX, TOP + 244, 400, 220, "652", "zeros in five columns where 0 is impossible", fill="cream", border="cream")
card(s, MX + 424, TOP, 840, 464)
label(s, MX + 460, TOP + 32, 600, "Zeros per column · Frequencies")
rows = [("Insulin", 374), ("SkinThickness", 227), ("BloodPressure", 35), ("BMI", 11), ("Glucose", 5)]
for i, (v, n) in enumerate(rows):
    y = TOP + 84 + i * 70
    s.text(MX + 460, y, 190, 40, v, size=19, weight=600, valign="middle")
    s.rect(MX + 660, y + 8, 440, 24, fill="tag", r=12)
    s.rect(MX + 660, y + 8, max(8, int(440 * n / 374)), 24, fill="rust" if n > 100 else "navy", r=12)
    s.text(MX + 1112, y, 120, 40, str(n), size=20, weight=700, color="rust" if n > 100 else "navy", valign="middle")
s.text(MX + 460, TOP + 420, 760, 30, "Blood pressure, BMI or insulin of 0 is not possible in a living person.", size=16, color="body")
s.notes = "Sort Insulin ascending: the zeros appear. Insulin 374, SkinThickness 227, BloodPressure 35, BMI 11, Glucose 5. Total 652."

# 8 · before / after ------------------------------------------------------
s = new(); header(s, "2.2", "Same file, before and after", "0 is recoded as missing")
img(s, MX, TOP - 12, 404, 506, "zeros_ba", fit="contain", r=0)
card(s, MX + 444, TOP, 820, 220)
label(s, MX + 480, TOP + 32, 700, "Mean insulin")
s.text(MX + 480, TOP + 70, 330, 110, "79.8", size=88, weight=700, color="muted", lh=1)
s.text(MX + 790, TOP + 70, 60, 110, "→", size=60, color="navy", align="center", valign="middle")
s.text(MX + 870, TOP + 70, 380, 110, "155.5", size=88, weight=700, color="navy", lh=1)
s.text(MX + 480, TOP + 172, 300, 30, "With zeros · n = 768", size=16, color="body")
s.text(MX + 870, TOP + 172, 380, 30, "Zeros as missing · n = 394", size=16, color="navy", weight=600)
callout(s, MX + 444, TOP + 244, 820, 220, [("The zeros were pulling the mean down.\n", {"weight": 700}), ("Nothing about the patients changed — only how missing tests are coded.", {"color": "body"})], size=21)

# 9 · in spss --------------------------------------------------------------
s = new(); header(s, "2.2", "Do it in SPSS", "Define missing values in Variable View")
card(s, MX, TOP, 780, 464)
steps = [("Open Variable View", "Tab at the bottom-left of the window"), ("Click the Missing cell", "For Glucose, BloodPressure, SkinThickness, Insulin, BMI"),
         ("Discrete missing values: 0", "SPSS now leaves 0 out of every calculation"), ("Run Descriptives again", "Check the mean and the N")]
for i, (a, b) in enumerate(steps):
    y = TOP + 36 + i * 104
    badge(s, MX + 32, y + 6, i + 1, d=36, size=16)
    s.text(MX + 88, y, 660, 34, a, size=22, weight=700)
    s.text(MX + 88, y + 38, 660, 30, b, size=17, color="body")
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18)
label(s, MX + 840, TOP + 40, 380, "Result", color="yellow")
s.text(MX + 840, TOP + 80, 390, 120, "155.5", size=96, weight=700, color="card", lh=1)
s.text(MX + 840, TOP + 210, 390, 140, "Mean insulin on n = 394 real measurements.\nCompare: 79.8 with the zeros.", size=19, color="soft", lh=1.55)
s.text(MX + 840, TOP + 380, 390, 50, "Menu paths written from the software; test them before class.", size=14, color="soft")

# 10 · divider 2.3 ------------------------------------------------------------
divider("2.3", "Outliers: keep,\nfix or flag?", "An extreme value is a question, not an error. Ask before you delete.", "div_outliers")

# 11 · find outliers ------------------------------------------------------------
s = new(); header(s, "2.3", "Finding them", "Insulin has a long upper tail")
stat(s, MX, TOP, 300, 200, "125", "Median insulin (µU/mL)")
stat(s, MX + 322, TOP, 300, 200, "846", "Highest value · case 14", color="rust")
stat(s, MX + 644, TOP, 300, 200, "24", "Values above the IQR fence", fill="cream", border="cream")
card(s, MX + 966, TOP, 298, 200)
label(s, MX + 994, TOP + 28, 250, "The IQR rule")
s.text(MX + 994, TOP + 60, 250, 130, [("Q1 = 76.25\nQ3 = 190\nFence = Q3 + 1.5 × IQR\n", {}), ("= 360.6", {"weight": 700, "color": "navy"})], size=17, lh=1.45)
card(s, MX, TOP + 224, 780, 240)
label(s, MX + 32, TOP + 252, 700, "Look at the whole row")
s.text(MX + 32, TOP + 288, 720, 60, [("Case 14: Insulin ", {}), ("846", {"weight": 700, "color": "rust"}), (" with Glucose ", {}), ("189", {"weight": 700, "color": "rust"})], size=26, weight=600)
s.text(MX + 32, TOP + 350, 720, 90, "A very high glucose makes a very high insulin plausible. This may be a real patient, not a typing error.", size=19, color="body", lh=1.5)
callout(s, MX + 804, TOP + 224, 460, 240, [("In SPSS\n", {"weight": 700}), ("Analyze › Descriptive Statistics › Explore › Plots: Boxplot", {"color": "body"})], size=18)
s.notes = "SPSS boxplots use Tukey’s hinges, so its fence may differ slightly from 360.6. Use the fixed value 361 when you count."

# 12 · keep fix flag ----------------------------------------------------------------
s = new(); header(s, "2.3", "Decision guide", "Before you delete, ask three questions")
opts = [("1", "Data-entry error?", "Correct it from the source, or set it to missing.", "Fix"), ("2", "A real patient?", "Keep it, and mark it in a new flag column.", "Keep + flag"), ("3", "Can’t tell?", "Run the analysis with and without it (sensitivity analysis).", "Report both")]
for i, (n, t, b, tg) in enumerate(opts):
    x = MX + i * 428
    card(s, x, TOP, 408, 300)
    badge(s, x + 32, TOP + 32, n, d=40, size=18)
    s.text(x + 32, TOP + 96, 350, 40, t, size=26, weight=700)
    s.text(x + 32, TOP + 146, 340, 90, b, size=19, color="body", lh=1.5)
    tag(s, x + 32, TOP + 242, tg, fill="yellow", color="ink")
callout(s, MX, TOP + 330, CW, 130, [("An outlier is never deleted automatically.\n", {"weight": 700, "color": "navy"}), ("Flag it in SPSS:  Transform › Compute  →  ins_outlier = (Insulin > 361)", {"color": "body"})], size=21)

# 13 · divider 2.4 -----------------------------------------------------------------------
divider("2.4", "Consistency\nchecks", "Every column can look fine on its own. Read the whole row.", "div_cons")

# 14 · two cases ----------------------------------------------------------------------
s = new(); header(s, "2.4", "Row-level rules", "Each column passes. The row doesn’t.")
img(s, MX, TOP - 12, 404, 506, "cons_ba", fit="contain", r=0)
card(s, MX + 444, TOP, 820, 210, fill="pink", border="pink")
label(s, MX + 476, TOP + 28, 700, "Case 183 · impossible", color="rust")
s.text(MX + 476, TOP + 62, 760, 44, "Glucose = 0 while Insulin = 23", size=26, weight=700)
s.text(MX + 476, TOP + 112, 760, 80, "The blood test was done, so the 0 is a blank cell. Glucose → missing.", size=19, color="body", lh=1.5)
card(s, MX + 444, TOP + 230, 820, 210)
label(s, MX + 476, TOP + 258, 700, "Case 732 · unusual")
s.text(MX + 476, TOP + 292, 760, 44, "Age 22 with 8 pregnancies", size=26, weight=700)
s.text(MX + 476, TOP + 342, 760, 80, "Not impossible. Worth checking with the source, not calling an error.", size=19, color="body", lh=1.5)
s.text(MX + 444, TOP + 456, 820, 40, "Data › Select Cases › If  ·  apply the rule to the raw values, before 0 is set as missing", size=15, color="body")

# 15 · implausible ----------------------------------------------------------------------
s = new(); header(s, "2.4", "Plausibility", "Plausible numbers, implausible values")
stat(s, MX, TOP, 400, 220, "99", "mm skinfold · the next highest is 63", color="rust")
stat(s, MX, TOP + 244, 400, 220, "24", "mm Hg diastolic BP · typical range 64–80", color="rust")
card(s, MX + 424, TOP, 840, 464)
label(s, MX + 460, TOP + 32, 700, "Why software misses them")
s.text(MX + 460, TOP + 70, 770, 150, "They are positive numbers of the right type, so no error is raised. They simply don’t look like the rest of the column.", size=22, color="ink", lh=1.5)
label(s, MX + 460, TOP + 230, 700, "What to do")
for i, t in enumerate(["Flag them:  check_source = (SkinThickness > 80) OR (BloodPressure < 40)", "5 values flagged · go back to the source", "Say “implausible”, not “impossible”"]):
    badge(s, MX + 460, TOP + 272 + i * 56, i + 1, d=30)
    s.text(MX + 506, TOP + 268 + i * 56, 720, 40, t, size=18, valign="middle")

# 16 · divider 2.5 -------------------------------------------------------------------------
divider("2.5", "Cleaning with Claude:\nask, then verify", "The tool calculates and organises. The researcher checks.", "div_claude")

# 17 · three prompts --------------------------------------------------------------------------
s = new(); header(s, "2.5", "Prompts that work", "Three requests, and what to check after each")
P3 = [("Which columns in this file contain medically impossible values that should be treated as missing?", "Did it name Insulin, SkinThickness and BloodPressure? Is the total 652?"),
      ("Write SPSS syntax that sets 0 as missing and flags outliers without deleting them.", "Does it delete anything? Is the outlier count close to 24?"),
      ("Summarise my steps as a cleaning log and a short Methods paragraph.", "Is the sample 392 cases, not 768?")]
for i, (a, b) in enumerate(P3):
    y = TOP + i * 160
    card(s, MX, y, 760, 144); badge(s, MX + 28, y + 28, i + 1, d=34, size=15)
    label(s, MX + 80, y + 24, 300, "Ask")
    s.text(MX + 80, y + 50, 650, 84, a, size=19, lh=1.45)
    s.rect(MX + 784, y, 480, 144, fill="cream", r=18)
    label(s, MX + 812, y + 24, 300, "Check", color="rust")
    s.text(MX + 812, y + 50, 430, 84, b, size=18, lh=1.45)
s.notes = "Show prepared screenshots of each reply, then a short live try if time allows. Never say Claude got something wrong unless it happened in a recorded try."

# 18 · four questions -----------------------------------------------------------------------------
s = new(); header(s, "2.5", "Before you trust a number", "Four questions after any result")
Q = [("Were missing values counted as zeros?", "e.g. 79.8 instead of 155.5"), ("Was the test chosen after checking the variable type?", "Nominal, ordinal or scale"),
     ("Do the numbers in the text match the table?", "Every figure appears in the output"), ("Is n the sample after cleaning?", "392, not 768")]
for i, (a, b) in enumerate(Q):
    x = MX + (i % 2) * 644; y = TOP + (i // 2) * 244
    card(s, x, y, 620, 220); badge(s, x + 32, y + 32, i + 1, d=40, size=18)
    s.text(x + 32, y + 92, 556, 70, a, size=24, weight=700, lh=1.3)
    s.text(x + 32, y + 168, 556, 30, b, size=17, color="body")

# 19 · divider 2.6 ---------------------------------------------------------------------------------
divider("2.6", "Document and report\nwhat you changed", "Cleaning that isn’t written down didn’t happen.", "div_log")

# 20 · cleaning log -----------------------------------------------------------------------------
s = new(); header(s, "2.6", "The cleaning log", "Every decision written, every number counted")
cols = [("Step", 220), ("Rule", 470), ("n", 110), ("Decision", 464)]
s.rect(MX, TOP, CW, 52, fill="navy", r=12)
x = MX
for t, w in cols:
    s.text(x + 24, TOP, w - 30, 52, t, size=17, weight=700, color="card", valign="middle"); x += w
LOG = [("Zeros", "0 in five columns where 0 is impossible", "652", "Set as missing"), ("Outliers", "Insulin above 361", "24", "Kept and flagged"),
       ("Implausible", "Skinfold 99 · BP below 40", "5", "Check the source"), ("Consistency", "Glucose 0 with insulin recorded", "1", "Within the 652"),
       ("Consistency", "Age 22 with 8 pregnancies", "1", "Check the source"), ("Final sample", "Complete on all five columns", "392", "of 768")]
for i, r in enumerate(LOG):
    y = TOP + 60 + i * 58; last = i == len(LOG) - 1
    s.rect(MX, y, CW, 52, fill="cream" if last else ("card" if i % 2 == 0 else "F7F8FD"), r=10, border=None if last else "line", bw=1)
    x = MX
    for j, (t, w) in enumerate(cols):
        s.text(x + 24, y, w - 30, 52, r[j], size=18, weight=700 if (j == 2 or last) else 400, color="navy" if j == 2 else "ink", valign="middle"); x += w
s.text(MX, TOP + 420, CW, 40, [("In SPSS: press ", {}), ("Paste", {"weight": 700, "color": "navy"}), (" instead of OK in every dialog and save the Syntax file. That file is your log.", {})], size=18, color="body", valign="middle")

# 21 · mean vs median ------------------------------------------------------------------------------
s = new(); header(s, "2.6", "Describing cleaned data", "Mean or median after cleaning?")
stat(s, MX, TOP, 300, 220, "155.5", "Mean insulin", color="muted")
stat(s, MX + 322, TOP, 300, 220, "125", "Median insulin", fill="cream", border="cream")
card(s, MX + 644, TOP, 620, 220)
label(s, MX + 676, TOP + 30, 540, "Why they differ")
s.text(MX + 676, TOP + 66, 560, 140, [("Skewness = ", {}), ("2.17", {"weight": 700, "color": "navy"}), (". Only ", {}), ("37%", {"weight": 700, "color": "navy"}), (" of patients are above the mean. A few very high values pull it up.", {})], size=20, lh=1.5)
callout(s, MX, TOP + 248, CW, 120, [("In Table 1 write: ", {}), ("Insulin, µU/mL — median (IQR) 125 (76–190)", {"weight": 700, "color": "navy"}), ("\nand say why in Methods.", {"color": "body"})], size=21)
s.text(MX, TOP + 390, CW, 30, "Other variables have skewness below 0.7, so mean ± SD stays appropriate for them.", size=16, color="body")

# 22 · sample size -----------------------------------------------------------------------------------
s = new(); header(s, "2.6", "Real sample size", "How many cases are really left?")
F = [("All records", 768), ("+ valid Glucose", 763), ("+ valid BMI", 752), ("+ valid BP", 724), ("+ valid Skin", 532), ("+ valid Insulin", 392)]
card(s, MX, TOP, 800, 464)
for i, (t, n) in enumerate(F):
    y = TOP + 36 + i * 68
    s.text(MX + 32, y, 210, 40, t, size=18, weight=600, valign="middle")
    s.rect(MX + 250, y + 8, 420, 24, fill="tag", r=12)
    s.rect(MX + 250, y + 8, int(420 * n / 768), 24, fill="rust" if n == 392 else "navy", r=12)
    s.text(MX + 686, y, 90, 40, str(n), size=20, weight=700, color="rust" if n == 392 else "navy", valign="middle")
s.rect(MX + 824, TOP, 440, 464, fill="navy", r=18)
label(s, MX + 860, TOP + 40, 380, "For your Methods", color="yellow")
s.text(MX + 860, TOP + 80, 380, 120, "392", size=96, weight=700, color="card", lh=1)
s.text(MX + 860, TOP + 200, 380, 230, "“Of 768 records, 392 (51.0%) had complete data on all five clinical variables and were included in the complete-case analysis.”", size=18, color="soft", lh=1.55)

# 23 · project scenario --------------------------------------------------------------------------------
s = new(); header(s, "Project 02", "Health data · hands-on", "Project: the diabetes data audit")
card(s, MX, TOP, 640, 464)
img(s, MX, TOP, 640, 190, "div_zeros", r=18)
label(s, MX + 32, TOP + 216, 560, "The scenario")
s.text(MX + 32, TOP + 248, 580, 130, [("A research team received ", {}), ("768 patient records", {"weight": 700}), (" and wants to analyse them next week. Your job: audit the file, clean it, and document every decision.", {})], size=19, lh=1.55)
label(s, MX + 32, TOP + 390, 560, "Your data")
tag(s, MX + 32, TOP + 420, "diabetes_data.xlsx")
tag(s, MX + 250, TOP + 420, "diabetes.sav")
card(s, MX + 664, TOP, 600, 464)
label(s, MX + 696, TOP + 32, 520, "Learning objectives")
O = ["Find missing values coded as 0 and define them as missing", "Decide what to do with outliers, and flag instead of delete", "Write row-level consistency rules", "Report the real sample size and keep a cleaning log"]
for i, t in enumerate(O):
    y = TOP + 80 + i * 92
    s.circle(MX + 696, y + 4, 24, fill="yellow"); s.text(MX + 696, y + 4, 24, 24, "✓", size=13, weight=700, align="center", valign="middle")
    s.text(MX + 736, y, 500, 80, t, size=19, lh=1.4)

# 24 · your tasks ---------------------------------------------------------------------------------------
s = new(); header(s, "Project 02", "Step by step", "Your tasks")
card(s, MX, TOP, 820, 464)
T = [("Import", " the Excel file: File › Import Data › Excel, and save a copy as .sav"), ("Count the zeros", " in Glucose, BloodPressure, SkinThickness, Insulin, BMI"),
     ("Define 0 as missing", " and recompute the mean and N for Insulin"), ("Explore", " Insulin: median, maximum, values above 361 — keep or flag?"),
     ("Check consistency", ": Glucose = 0 with Insulin > 0; age ≤ 22 with ≥ 7 pregnancies"), ("Count complete cases", " with NMISS and fill in the cleaning log")]
for i, (a, b) in enumerate(T):
    y = TOP + 30 + i * 70
    badge(s, MX + 32, y + 4, i + 1, d=30)
    s.text(MX + 80, y, 710, 62, [(a, {"weight": 700}), (b, {})], size=18, lh=1.4)
s.rect(MX + 844, TOP, 420, 464, fill="navy", r=18)
label(s, MX + 880, TOP + 160, 360, "Deliverable", color="yellow")
s.text(MX + 880, TOP + 196, 350, 160, "A cleaned .sav file, a Syntax file, and a completed cleaning log with the final n.", size=22, color="card", lh=1.5)

# 25 · recap -----------------------------------------------------------------------------------------------
s = new("cover"); header(s, "Recap", "Part 02 · Data Cleaning", "What you can do now")
card(s, MX, TOP, 780, 464)
R = ["Treat impossible zeros as missing, not as values", "Find outliers and decide: fix, keep and flag, or test both ways", "Write rules that read the whole row", "Use Claude, then check its numbers", "Report the real n and keep a cleaning log"]
for i, t in enumerate(R):
    y = TOP + 40 + i * 82
    s.circle(MX + 32, y + 4, 26, fill="yellow"); s.text(MX + 32, y + 4, 26, 26, "✓", size=14, weight=700, align="center", valign="middle")
    s.text(MX + 76, y, 680, 70, t, size=20, lh=1.4)
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18)
label(s, MX + 840, TOP + 40, 380, "Next", color="yellow")
s.text(MX + 840, TOP + 76, 390, 120, "Part 03 · Restructuring & Reshaping Data", size=26, weight=700, color="card", lh=1.3)
s.text(MX + 840, TOP + 180, 390, 160, "Clean data, now in the right shape: wide and long formats, merging files, computing new variables.", size=18, color="soft", lh=1.55)
s.rect(MX + 840, TOP + 384, 240, 44, fill="card", r=22)
s.text(MX + 840, TOP + 384, 240, 44, "Questions? DMs are open", size=15, weight=600, color="navy", align="center", valign="middle")

N = len(S)
for i, s in enumerate(S, 1):
    if s.bg != "navy" and i != 1: footer(s, LABEL, i, N)

OUT = '/tmp/claude-0/work/pro/out'
import os; os.makedirs(OUT, exist_ok=True)
open(f'{OUT}/part02_en.html', 'w').write(html_doc(S, "Part 02 · Data Cleaning"))
open(f'{OUT}/part02_en_pptx.js', 'w').write(pptx_js(S, f'{OUT}/Part02_Data_Cleaning.pptx', "Part 02 · Data Cleaning"))
print("slides", N)
