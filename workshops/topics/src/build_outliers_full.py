from kit import *
import pandas as pd, numpy as np

df = pd.read_csv('/home/user/GNSS-Error-Analysis/diabetes_cleaning/code_posts/diabetes.csv')
Z = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
for c in Z: df.loc[df[c] == 0, c] = np.nan
ins = df.Insulin.dropna()
Q1, MED, Q3 = 76.25, 125.0, 190.0; FENCE = 360.625

d = Deck("Part 02 · Outliers")

def boxplot(s, x, y, w, h, vmax=900, ticks=(0, 200, 400, 600, 800)):
    """horizontal boxplot of insulin, real quartiles; points beyond the fence in rust"""
    sx = lambda v: x + 30 + (w - 60) * v / vmax
    cy = y + h // 2
    lo = ins[ins >= Q1 - 1.5 * (Q3 - Q1)].min()          # lower whisker = smallest value inside the fence
    hi = ins[ins <= FENCE].max()                          # upper whisker
    s.rect(sx(lo), cy - 1, sx(Q1) - sx(lo), 3, fill="navy")
    s.rect(sx(Q3), cy - 1, sx(hi) - sx(Q3), 3, fill="navy")
    s.rect(sx(lo), cy - 22, 3, 44, fill="navy"); s.rect(sx(hi), cy - 22, 3, 44, fill="navy")
    s.rect(sx(Q1), cy - 50, sx(Q3) - sx(Q1), 100, fill="tag", r=6, border="navy", bw=2)
    s.rect(sx(MED), cy - 50, 4, 100, fill="navy")
    for v in ins[ins > FENCE]:
        s.circle(sx(v) - 7, cy - 7, 14, fill="rust")
    s.rect(sx(FENCE), cy - 90, 2, 180, fill="yellow")
    s.text(sx(FENCE) - 80, cy - 122, 160, 28, "fence 360.6", size=14, weight=700, color="ink", align="center")
    for t in ticks:
        s.text(sx(t) - 40, cy + 80, 80, 24, str(t), size=14, color="muted", align="center")
    s.text(sx(Q1) - 60, cy + 54, 120, 22, "Q1 76", size=13, color="body", align="center")
    s.text(sx(Q3) - 60, cy + 54, 120, 22, "Q3 190", size=13, color="body", align="center")

def scatter(s, x, y, w, h):
    pts = df[["Glucose", "Insulin"]].dropna()
    gx = lambda v: x + 60 + (w - 80) * (v - 40) / 170
    gy = lambda v: y + h - 50 - (h - 80) * v / 900
    s.rect(x + 60, gy(FENCE), w - 80, 2, fill="yellow")
    s.text(x + w - 230, gy(FENCE) - 28, 210, 24, "Insulin fence 360.6", size=13, weight=700, align="right")
    for _, r in pts.iterrows():
        out = r.Insulin > FENCE
        s.circle(gx(r.Glucose) - 4, gy(r.Insulin) - 4, 8, fill="rust" if out else "8EA0D8")
    for t in (50, 100, 150, 200):
        s.text(gx(t) - 30, y + h - 40, 60, 22, str(t), size=13, color="muted", align="center")
    for t in (0, 300, 600, 900):
        s.text(x, gy(t) - 11, 50, 22, str(t), size=13, color="muted", align="right")
    s.text(x + 60, y + h - 18, w - 80, 20, "Glucose (mg/dL)", size=13, color="body", align="center")
    s.text(x + 60, y + 4, 300, 20, "Insulin (µU/mL)", size=13, color="body")

# 1 cover
cover(d, "Deep dive · Data Cleaning", "Outliers", "Find extreme values and unusual combinations, then decide what to do with them and show that your conclusion holds.",
      sublabel="Data Cleaning · Outliers", panel=lambda s, x, y, w, h: boxplot(s, x + 10, y + 60, w - 20, h - 120))

# 2 outcomes
s = d.new(); header(s, "Part 02", "Learning outcomes", "By the end of this part you will be able to…")
card(s, MX, TOP, 620, 380); card(s, MX + 644, TOP, 620, 380)
label(s, MX + 32, TOP + 32, 500, "Think"); label(s, MX + 676, TOP + 32, 500, "Do in SPSS")
checks(s, MX + 32, TOP + 76, 560, ["Tell an error from a real extreme value", "Know why z-scores and the IQR rule disagree", "Recognise unusual combinations of values", "Pick a handling option and justify it"])
checks(s, MX + 676, TOP + 76, 560, ["Read a boxplot from Explore", "Flag cases with z-scores and IQR fences", "Compute Mahalanobis distance", "Run a sensitivity check with and without outliers"])
callout(s, MX, TOP + 404, CW, 84, [("An outlier is a question to investigate, ", {}), ("not a value to delete by reflex.", {"color": "navy", "weight": 600})])

# 3 divider
d.divider("2.1", "One variable\nat a time", "Univariate outliers: values far from the rest of their own column.", panel=lambda s, x, y, w, h: boxplot(s, x + 20, y + 200, w - 40, 400))

# 4 three kinds
s = d.new(); header(s, "2.1", "Before any rule", "Three kinds of outlier")
K = [("✎", "Error", "Typing or measurement mistake: skinfold 99 mm when the next value is 63.", "Correct or set missing"),
     ("↑", "Real extreme", "A true but rare value: insulin 846 with glucose 189 (case 14).", "Keep, flag, test"),
     ("◎", "Influential", "A case that changes your result on its own, even if not extreme in one column.", "Check impact")]
for i, (ic, t, b, tg) in enumerate(K):
    x = MX + i * 428
    card(s, x, TOP, 408, 330)
    s.circle(x + 28, TOP + 32, 64, fill="tag"); s.text(x + 28, TOP + 32, 64, 64, ic, size=26, weight=700, color="navy", align="center", valign="middle")
    s.text(x + 28, TOP + 120, 350, 40, t, size=26, weight=700)
    s.text(x + 28, TOP + 166, 350, 100, b, size=18, color="body", lh=1.5)
    tag(s, x + 28, TOP + 276, tg, fill="yellow", color="ink")
callout(s, MX, TOP + 360, CW, 100, [("Statistics can flag a value. ", {"weight": 700}), ("Only the context (the source, the patient, the instrument) can tell you which kind it is.", {"color": "body"})], size=20)

# 5 boxplot
s = d.new(); header(s, "2.1", "Read the boxplot", "Insulin: 24 values beyond the fence")
card(s, MX, TOP, CW, 300)
boxplot(s, MX + 20, TOP + 30, CW - 40, 260)
for i, (n, c) in enumerate([("125", "Median"), ("114", "IQR = Q3 − Q1"), ("360.6", "Fence = Q3 + 1.5 × IQR"), ("24", "Values above the fence")]):
    stat(s, MX + i * 322, TOP + 324, 306, 150, n, c, color="rust" if i == 3 else "navy")
s.notes = "Analyze › Descriptive Statistics › Explore › Plots: Boxplot. SPSS draws circles for values beyond 1.5 IQR and stars beyond 3 IQR (8 values here). Its hinges can differ slightly from these quartiles."

# 6 z vs IQR
s = d.new(); header(s, "2.1", "Two common rules", "z-scores and the IQR rule disagree")
table(s, MX, TOP, [("Variable", 280), ("n", 120), ("|z| > 3.29", 200), ("1.5 × IQR", 200), ("3 × IQR", 180), ("Skewness", 284)],
      [["Insulin", "394", "5", ("24", {"bold": True, "color": "rust"}), "8", ("2.17", {"bold": True})],
       ["Pedigree function", "768", "10", ("29", {"bold": True, "color": "rust"}), "6", ("1.92", {"bold": True})],
       ["BloodPressure", "733", "5", "14", "0", "0.13"], ["BMI", "757", "3", "8", "1", "0.59"],
       ["SkinThickness", "541", "1", "3", "1", "0.69"], ["Glucose", "763", "0", "0", "0", "0.53"]], rh=50, size=17)
callout(s, MX, TOP + 384, CW, 90, [("Why: ", {"weight": 700, "color": "navy"}), ("z-scores assume a symmetric, bell-shaped column. For skewed variables, prefer the boxplot / IQR rule.", {})], size=19)
s.notes = "SPSS: Analyze › Descriptive Statistics › Descriptives › Save standardized values as variables. Then flag |Z| > 3.29 (p < .001, two-tailed)."

# 7 divider
d.divider("2.2", "Unusual\ncombinations", "A case can look normal in every column and still be unusual as a whole.", panel=lambda s, x, y, w, h: scatter(s, x + 30, y + 140, w - 60, 520))

# 8 mahalanobis
s = d.new(); header(s, "2.2", "Multivariate outliers", "Mahalanobis distance on five variables")
table(s, MX, TOP, [("Case", 110), ("Glucose", 140), ("BP", 110), ("Skin", 110), ("Insulin", 140), ("BMI", 120), ("Age", 100), ("D²", 120)],
      [["14", "189", "60", "23", ("846", {"bold": True, "color": "rust"}), "30.1", "59", ("39.5", {"bold": True})],
       ["178", "129", ("110", {"bold": True, "color": "rust"}), "46", "130", ("67.1", {"bold": True, "color": "rust"}), "26", ("33.3", {"bold": True})],
       ["126", "88", ("30", {"bold": True, "color": "rust"}), "42", "99", "55.0", "26", ("31.5", {"bold": True})],
       ["248", "165", "90", "33", "680", "52.3", "23", ("30.3", {"bold": True})],
       ["446", "180", "78", ("63", {"bold": True, "color": "rust"}), ("14", {"bold": True, "color": "rust"}), "59.4", "25", ("27.8", {"bold": True})]], rh=50, size=17)
card(s, MX + 974, TOP, 290, 330)
label(s, MX + 1002, TOP + 28, 240, "The rule")
s.text(MX + 1002, TOP + 60, 240, 260, [("Flag D² above the χ² cut-off with df = 5 at p < .001:\n", {}), ("20.52", {"weight": 700, "color": "navy"}), ("\n\n7 of 392 complete cases are flagged.", {})], size=17, lh=1.45)
callout(s, MX, TOP + 350, CW, 110, [("Case 446: ", {"weight": 700}), ("skinfold 63 mm with insulin 14. Neither value is impossible alone; together they are rare. ", {}), ("Check the source.", {"weight": 700, "color": "navy"})], size=19)

# 9 in SPSS
s = d.new(); header(s, "2.2", "Do it in SPSS", "Compute Mahalanobis distance")
card(s, MX, TOP, 780, 464)
ST = [("Open Linear Regression", "Analyze › Regression › Linear"), ("Dependent: CaseID · Independents: the 5 variables", "The dependent doesn’t matter here; only the predictors are used"),
      ("Save › Mahalanobis", "SPSS adds MAH_1 to the data"), ("Flag the cases", "Compute p_mah = 1 − CDF.CHISQ(MAH_1, 5) · flag p_mah < .001")]
for i, (a, b) in enumerate(ST):
    y = TOP + 34 + i * 104
    badge(s, MX + 32, y + 6, i + 1, d=36, size=16)
    s.text(MX + 88, y, 660, 34, a, size=21, weight=700)
    s.text(MX + 88, y + 38, 660, 50, b, size=16, color="body", lh=1.4)
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18)
label(s, MX + 840, TOP + 40, 380, "Result", color="yellow")
s.text(MX + 840, TOP + 80, 390, 120, "7", size=96, weight=700, color="card", lh=1)
s.text(MX + 840, TOP + 200, 390, 200, "cases with an unusual combination of glucose, blood pressure, skinfold, insulin and BMI.", size=19, color="soft", lh=1.55)

# 10 divider
d.divider("2.3", "Decide, then\ncheck the impact", "Every option changes your numbers. Show that your conclusion doesn’t depend on one choice.", panel=lambda s, x, y, w, h: boxplot(s, x + 20, y + 200, w - 40, 400))

# 11 options
s = d.new(); header(s, "2.3", "Options", "What each choice does to insulin")
table(s, MX, TOP, [("Option", 330), ("n", 120), ("Mean", 150), ("SD", 150), ("Note", 514)],
      [["Keep all values", "394", "155.5", "118.8", "Skewness 2.17"], ["Remove values above 361", "370", "132.6", "74.3", ("Loses 24 real patients", {"color": "rust"})],
       ["Winsorise at 5th / 95th percentile", "394", "149.1", "94.5", "Caps values at 41.7 and 395.5"], ["Log-transform", "394", "—", "—", "Skewness falls to −0.11"],
       ["Use the median (robust)", "394", "125 (median)", "IQR 114", ("No values changed", {"color": "navy", "bold": True})]], rh=56, size=17)
s.text(MX, TOP + 380, CW, 60, "Removing outliers is the option that changes the most, and the hardest to defend when the values are real.", size=18, color="body", valign="middle")

# 12 sensitivity
s = d.new(); header(s, "2.3", "Sensitivity analysis", "Does the conclusion survive?")
card(s, MX, TOP, 640, 464)
scatter(s, MX + 10, TOP + 10, 620, 444)
stat(s, MX + 664, TOP, 290, 220, "0.58", "r(glucose, insulin) · all 393 cases")
stat(s, MX + 974, TOP, 290, 220, "0.56", "without the 24 outliers · 369 cases", fill="cream", border="cream")
callout(s, MX + 664, TOP + 244, 600, 220, [("Almost the same answer.\n", {"weight": 700, "color": "navy"}), ("Keep the values, report the main result, and add the result without them in one sentence.", {"color": "body"})], size=20)

# 13 reporting
s = d.new(); header(s, "2.3", "Reporting", "An outlier paragraph for Methods")
card(s, MX, TOP, CW, 300)
label(s, MX + 36, TOP + 32, 600, "Example, with this file’s numbers")
s.text(MX + 36, TOP + 70, CW - 72, 220, "“Outliers were screened with boxplots (1.5 × IQR) and, for multivariate outliers, Mahalanobis distance (χ²(5), p < .001). Twenty-four insulin values exceeded the upper fence (360.6 µU/mL); all were plausible and were retained. Results were unchanged when these cases were excluded (r = .58 vs .56). Seven cases with unusual combinations were checked against the source.”", size=20, lh=1.6)
checks(s, MX, TOP + 330, CW, ["Which rule you used, with its cut-off", "How many cases it flagged", "What you decided, and why", "Whether results changed without them"], gap=34, size=17)

ask_claude(d, "2.4", [
 ("Flag the outliers in Insulin with the IQR rule. Don’t delete anything.", "24 values above 360.6"),
 ("Why do z-scores and the IQR rule flag a different number of values?", "Insulin is skewed (2.17)"),
 ("Does the glucose–insulin correlation change without those 24 values?", "0.58 → 0.56")],
 "“I want to find the outliers in Insulin with a boxplot in SPSS. Give me numbered steps from the menus, no Syntax. For each step, tell me where to click, what to choose, and what I should see in the output. Then tell me how to report it.”")
# 14 project
project(d, "Project 02", "Project: the outlier review", [("Insulin values reach ", {}), ("846", {"weight": 700}), (". Are they errors, real extremes, or cases that drive your results? Flag them, decide, and show your conclusion holds.", {})],
        ["diabetes_data.xlsx", "diabetes_data.sav"], ["Flag outliers with IQR and z-scores", "Find unusual combinations with Mahalanobis", "Decide case by case, with reasons", "Report results with and without them"], "div_outliers")
s = d.new(); header(s, "Project 02", "Step by step", "Your tasks")
card(s, MX, TOP, 820, 464)
T = [("Boxplot", " Insulin with Explore: median, quartiles, and values beyond the fence"), ("Save z-scores", " and count |z| > 3.29 for Insulin and BloodPressure"),
     ("Compare", " the two rules: why do they flag a different number for Insulin?"), ("Compute", " Mahalanobis distance and list the 7 flagged cases"),
     ("Decide", " for case 14 and case 446: keep, check or correct?"), ("Run", " the correlation with and without the 24 outliers, and report both")]
for i, (a, b) in enumerate(T):
    y = TOP + 30 + i * 70
    badge(s, MX + 32, y + 4, i + 1, d=30)
    s.text(MX + 80, y, 710, 62, [(a, {"weight": 700}), (b, {})], size=18, lh=1.4)
s.rect(MX + 844, TOP, 420, 464, fill="navy", r=18)
label(s, MX + 880, TOP + 160, 360, "Deliverable", color="yellow")
s.text(MX + 880, TOP + 196, 350, 200, "An outlier table, your decision for each flagged case, and one Methods paragraph.", size=22, color="card", lh=1.5)

# 15 recap
s = d.new("cover"); header(s, "Recap", "Part 02 · Outliers", "What you can do now")
card(s, MX, TOP, 780, 464)
checks(s, MX + 32, TOP + 40, 720, ["Separate errors, real extremes and influential cases", "Use the IQR rule for skewed data, z-scores for symmetric", "Find unusual combinations with Mahalanobis distance", "Compare keep, remove, winsorise, transform", "Show that your conclusion holds, and report it"], gap=82, size=20)
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18)
label(s, MX + 840, TOP + 40, 380, "Next", color="yellow")
s.text(MX + 840, TOP + 76, 390, 120, "Impossible Zeros", size=28, weight=700, color="card", lh=1.3)
s.text(MX + 840, TOP + 190, 390, 200, "Zeros that mean “not measured”: find them, set them as missing, and see what changes.", size=18, color="soft", lh=1.55)

d.build("Topic02_Outliers_full", "Part 02 · Outliers")
