from kit import *

d = Deck("Part 02 · Missing Values")
Z = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
PAT = [("00000", 392), ("00110", 192), ("00010", 140), ("01110", 26), ("01111", 7), ("10010", 4)]

def pattern_panel(s, x, y, w, h, rows=PAT, small=False):
    """missingness matrix: one row per pattern, one column per variable; navy = missing"""
    cw = (w - 200) // 5; rh = 44 if not small else 40
    ox = x + 40; oy = y + (h - (len(rows) + 1) * (rh + 8)) // 2
    for j, v in enumerate(["Glu", "BP", "Skin", "Ins", "BMI"]):
        s.text(ox + j * cw, oy, cw - 6, rh, v, size=15, weight=600, color="body", align="center", valign="middle")
    s.text(ox + 5 * cw + 10, oy, 110, rh, "cases", size=15, weight=600, color="body", valign="middle")
    for i, (p, n) in enumerate(rows):
        yy = oy + (i + 1) * (rh + 8)
        for j, c in enumerate(p):
            s.rect(ox + j * cw, yy, cw - 6, rh, fill="navy" if c == "1" else "card", r=6, border=None if c == "1" else "line", bw=1)
        s.text(ox + 5 * cw + 10, yy, 110, rh, str(n), size=18, weight=700, color="navy", valign="middle")

# 1 cover
cover(d, "Deep dive · Data Cleaning", "Missing\nValues", "How much is missing, why it is missing, and what each way of handling it does to your results.",
      sublabel="Data Cleaning · Missing values", panel=lambda s, x, y, w, h: pattern_panel(s, x, y, w, h))
d.S[-1].notes = "Deep dive on missing data, same file as Part 02: Pima Indians Diabetes Database, 768 cases. Zeros in five clinical columns are already set as missing."

# 2 outcomes
s = d.new(); header(s, "Part 02", "Learning outcomes", "By the end of this part you will be able to…")
card(s, MX, TOP, 620, 380); card(s, MX + 644, TOP, 620, 380)
label(s, MX + 32, TOP + 32, 500, "Think"); label(s, MX + 676, TOP + 32, 500, "Do in SPSS")
checks(s, MX + 32, TOP + 76, 560, ["Recognise missing values in every disguise", "Tell MCAR, MAR and MNAR apart", "Explain what listwise deletion does to a sample", "Know why mean imputation is a trap"])
checks(s, MX + 676, TOP + 76, 560, ["Describe how much is missing, and where", "Compare cases with and without missing values", "Choose a handling method and justify it", "Write a missing-data paragraph for Methods"])
callout(s, MX, TOP + 404, CW, 84, [("Missing data is not a cleaning detail: ", {}), ("how you handle it can change who is in your sample.", {"color": "navy", "weight": 600})])

# 3 divider
d.divider("1.1", "What missing data\nlooks like", "Blank cells are the easy case. Codes and zeros hide in plain sight.", panel=lambda s, x, y, w, h: pattern_panel(s, x + 30, y, w - 60, h))

# 4 forms of missing
s = d.new(); header(s, "1.1", "Spot it", "Missing is not always blank")
F = [(".", "Empty cell", "SPSS shows a dot: system-missing. Every procedure skips it.", "Safe"),
     ("99", "A code", "0, 99, 999 or −1 typed for “not measured”. SPSS counts it as a real value.", "Define as missing"),
     ("NA", "Text in a number column", "“NA”, “-”, “not done”. The whole column may be read as text.", "Recode, then define")]
for i, (ic, t, b, tg) in enumerate(F):
    x = MX + i * 428
    card(s, x, TOP, 408, 330)
    s.circle(x + 28, TOP + 32, 64, fill="tag"); s.text(x + 28, TOP + 32, 64, 64, ic, size=24, weight=700, color="navy", align="center", valign="middle")
    s.text(x + 28, TOP + 120, 350, 40, t, size=24, weight=700)
    s.text(x + 28, TOP + 166, 350, 100, b, size=18, color="body", lh=1.5)
    tag(s, x + 28, TOP + 276, tg, fill="yellow" if i else "tag", color="ink" if i else "navy")
callout(s, MX, TOP + 360, CW, 100, [("In this file the code is ", {}), ("0", {"weight": 700, "color": "rust"}), (": 652 zeros across Glucose, BloodPressure, SkinThickness, Insulin and BMI.\nVariable View › Missing › Discrete missing values = 0", {"color": "body"})], size=19)

# 5 how much
s = d.new(); header(s, "1.1", "Describe it", "How much is missing?")
card(s, MX, TOP, 820, 464)
label(s, MX + 32, TOP + 30, 700, "Missing per variable · % of 768")
hbars(s, MX + 32, TOP + 76, 760, [("Insulin", 48.7), ("SkinThickness", 29.6), ("BloodPressure", 4.6), ("BMI", 1.4), ("Glucose", 0.7)], 50, gap=72, hot=lambda v: v > 20, fmt=lambda v: f"{v:.1f}", unit="%")
s.text(MX + 32, TOP + 430, 760, 26, "Analyze › Descriptive Statistics › Frequencies · Missing row", size=15, color="body")
stat(s, MX + 844, TOP, 420, 220, "376", "rows with at least one missing value (49%)", color="rust")
stat(s, MX + 844, TOP + 244, 420, 220, "392", "rows complete on all five variables (51%)", fill="cream", border="cream")

# 6 patterns
s = d.new(); header(s, "1.1", "Look for structure", "Missing values come in patterns")
card(s, MX, TOP, 640, 464)
pattern_panel(s, MX, TOP, 640, 464)
card(s, MX + 664, TOP, 600, 220)
label(s, MX + 696, TOP + 30, 520, "11 patterns · top 6 shown")
s.text(MX + 696, TOP + 66, 540, 140, "Navy = missing. 392 rows have nothing missing; 192 lack both skinfold and insulin; 140 lack insulin only.", size=19, color="body", lh=1.5)
callout(s, MX + 664, TOP + 244, 600, 220, [("Every case missing skinfold is also missing insulin\n", {"weight": 700}), ("227 of 227. The two tests were skipped together, so their missingness is not independent.", {"color": "body"})], size=19)

# 7 divider
d.divider("1.2", "Why it is missing\nmatters", "The reason behind the gaps decides which methods give unbiased results.", panel=lambda s, x, y, w, h: [s.text(x + 80, y + 300, w - 160, 200, "MCAR\nMAR\nMNAR", size=64, weight=700, color="navy", lh=1.2)])

# 8 mechanisms
s = d.new(); header(s, "1.2", "Three mechanisms", "MCAR, MAR, MNAR")
M = [("MCAR", "Missing completely at random", "The gap has nothing to do with any value, seen or unseen.", "A sample tube broke in transit.", "Rare in practice"),
     ("MAR", "Missing at random", "The gap depends on things you measured, not on the missing value itself.", "Older women were less often sent for the insulin test.", "Handled by modern methods"),
     ("MNAR", "Missing not at random", "The gap depends on the value that is missing.", "People with very high insulin skipped the test.", "Needs sensitivity analysis")]
for i, (a, b, c, e, t) in enumerate(M):
    x = MX + i * 428
    card(s, x, TOP, 408, 400); s.rect(x, TOP, 408, 8, fill="navy" if i == 1 else "soft", r=4)
    s.text(x + 28, TOP + 34, 350, 50, a, size=36, weight=700, color="navy")
    s.text(x + 28, TOP + 88, 350, 30, b, size=17, weight=600, color="body")
    s.text(x + 28, TOP + 130, 350, 100, c, size=19, lh=1.45)
    label(s, x + 28, TOP + 246, 300, "Example")
    s.text(x + 28, TOP + 274, 350, 70, e, size=17, color="body", lh=1.45)
    tag(s, x + 28, TOP + 352, t, fill="yellow" if i == 1 else "tag", color="ink" if i == 1 else "navy")
s.text(MX, TOP + 420, CW, 40, "You can test MCAR against MAR with your data. You can never fully rule out MNAR: that needs knowledge of how the data were collected.", size=17, color="body", valign="middle")

# 9 evidence
s = d.new(); header(s, "1.2", "Test it with your data", "Is missing insulin related to anything?")
table(s, MX, TOP, [("Compared on", 300), ("Insulin missing", 230), ("Insulin recorded", 230), ("Test", 240), ("Related?", 264)],
      [["Has diabetes", "36.9%", "33.0%", "χ² = 1.12, p = .29", ("No", {"color": "navy", "bold": True})],
       ["Mean glucose", "120.7", "122.6", "t-test, p = .39", ("No", {"color": "navy", "bold": True})],
       ["Mean age", "35.8 years", "30.8 years", "t-test, p < .001", ("Yes", {"color": "rust", "bold": True})]], rh=58, size=18)
callout(s, MX, TOP + 290, CW, 170, [("Not MCAR: ", {"weight": 700, "color": "navy"}), ("women with missing insulin were older on average.\n", {}),
        ("MAR is plausible (age explains part of the gap), so complete-case results may describe a younger group than the full sample.", {"color": "body"})], size=20)
s.notes = "Percent with diabetes: among the 374 with insulin missing, 138 (36.9%); among the 394 recorded, 130 (33.0%). In SPSS: Compute ins_miss = MISSING(Insulin), then Crosstabs (chi-square) and Independent-Samples T Test grouped by ins_miss."

# 10 divider
d.divider("1.3", "Handling missing\ndata", "Every method answers “what do we do with the gaps?” differently. Know the cost of each.", panel=lambda s, x, y, w, h: pattern_panel(s, x + 30, y, w - 60, h, rows=PAT[:4]))

# 11 listwise
s = d.new(); header(s, "1.3", "The default", "Listwise deletion changes your sample")
stat(s, MX, TOP, 400, 220, "392", "cases left of 768 when every row must be complete", color="rust")
card(s, MX + 424, TOP, 840, 464)
label(s, MX + 456, TOP + 30, 700, "Who is left?")
table(s, MX + 456, TOP + 70, [("", 260), ("All 768", 250), ("Complete 392", 266)],
      [["Mean age", "33.2", ("30.9", {"color": "rust", "bold": True})], ["Has diabetes", "34.9%", "33.2%"], ["Mean glucose", "121.7", "122.6"]], rh=54, size=18)
s.text(MX + 456, TOP + 330, 776, 110, "The complete cases are younger. Results describe them, not all 768 women. Pairwise deletion keeps more cases per analysis, but each statistic then rests on a different group.", size=18, color="body", lh=1.5)
callout(s, MX, TOP + 244, 400, 220, [("SPSS default\n", {"weight": 700}), ("Most procedures drop any case with a missing value in the variables used.", {"color": "body"})], size=18)

# 12 mean imputation
s = d.new(); header(s, "1.3", "A tempting shortcut", "Why mean imputation is a trap")
stat(s, MX, TOP, 300, 220, "155.5", "Mean insulin · unchanged after filling 374 gaps with the mean", color="muted")
stat(s, MX + 322, TOP, 300, 220, "85.0", "SD after mean imputation · was 118.8", color="rust")
stat(s, MX + 644, TOP, 300, 220, "0.42", "r(glucose, insulin) after · was 0.58", color="rust")
card(s, MX + 966, TOP, 298, 220)
label(s, MX + 994, TOP + 28, 250, "What happens")
s.text(MX + 994, TOP + 60, 250, 150, "374 identical values pile up at 155.5. Spread shrinks, links between variables weaken.", size=17, lh=1.45)
callout(s, MX, TOP + 248, CW, 160, [("The mean looks right, and everything else gets worse.\n", {"weight": 700, "color": "navy"}),
        ("Standard errors become too small and correlations are diluted. Avoid single mean imputation for analysis.", {"color": "body"})], size=21)

# 13 decision guide
s = d.new(); header(s, "1.3", "Decision guide", "Choose a method you can defend")
table(s, MX, TOP, [("Situation", 380), ("Reasonable approach", 470), ("Watch out", 414)],
      [["Very little missing, MCAR plausible", "Complete-case (listwise) analysis", "State the n you analysed"],
       ["MAR plausible (as here)", "Multiple imputation, or a method using all data", "Include variables linked to missingness (age)"],
       ["MNAR suspected", "Main analysis + sensitivity analysis", "Say how conclusions might change"],
       ["Any situation", "Report how much was missing, per variable", "Never hide the denominator"]], rh=64, size=17)
s.text(MX, TOP + 380, CW, 60, "Rules of thumb, not laws: the reason for missingness matters more than the percentage.", size=17, color="body", valign="middle")

# 14 in SPSS
s = d.new(); header(s, "1.3", "Do it in SPSS", "From describing to imputing")
card(s, MX, TOP, 780, 464)
ST = [("Define missing codes", "Variable View › Missing › Discrete missing values = 0"), ("Describe the gaps", "Analyze › Missing Value Analysis · patterns, tabulated cases"),
      ("Compare groups", "Compute ins_miss = MISSING(Insulin) · T Test and Crosstabs by ins_miss"), ("Impute if justified", "Analyze › Multiple Imputation › Impute Missing Data Values")]
for i, (a, b) in enumerate(ST):
    y = TOP + 34 + i * 104
    badge(s, MX + 32, y + 6, i + 1, d=36, size=16)
    s.text(MX + 88, y, 660, 34, a, size=22, weight=700)
    s.text(MX + 88, y + 38, 660, 50, b, size=16, color="body", lh=1.4)
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18)
label(s, MX + 840, TOP + 40, 380, "Check your licence", color="yellow")
s.text(MX + 840, TOP + 80, 390, 300, "Missing Value Analysis and Multiple Imputation are in the SPSS Missing Values module. If it isn’t installed, steps 1 and 3 still work with the base package.", size=19, color="card", lh=1.55)

# 15 reporting
s = d.new(); header(s, "1.3", "Reporting", "A missing-data paragraph for Methods")
card(s, MX, TOP, CW, 300)
label(s, MX + 36, TOP + 32, 600, "Example, with this file’s numbers")
s.text(MX + 36, TOP + 70, CW - 72, 220, "“Zero values for glucose, blood pressure, skinfold, insulin and BMI were treated as missing (652 values). Insulin was missing for 374 of 768 participants (48.7%) and skinfold for 227 (29.6%). Participants with missing insulin were older (35.8 vs 30.8 years, p < .001) but did not differ in diabetes status or glucose. Complete data on all five variables were available for 392 participants (51.0%).”", size=20, lh=1.6)
checks(s, MX, TOP + 330, CW, ["How the gaps were coded and found", "How much was missing, per variable", "What missingness was related to", "How it was handled, and the final n"], gap=34, size=17)

ask_claude(d, "1.4", [
 ("How many values are missing in each column, and how many rows are complete? Treat impossible zeros as missing.", "652 missing · 392 complete"),
 ("Are women with missing insulin different from the rest in age or diabetes?", "Older: 35.8 vs 30.8 years"),
 ("What happens to my sample if I delete every incomplete row?", "768 → 392, and younger")],
 "“I want to count the missing values in each variable in SPSS. Give me numbered steps from the menus, no Syntax. For each step, tell me where to click, what to choose, and what I should see in the output. Then tell me how to report it.”")
# 16 project
project(d, "Project 01", "Project: the missing-data audit", [("A clinic file of ", {}), ("768 women", {"weight": 700}), (" looks complete, but zeros hide the gaps. Find out how much is missing, whether it is random, and how to report it.", {})],
        ["diabetes_data.xlsx", "diabetes_data.sav"], ["Describe missing values per variable and pattern", "Test whether missingness relates to age", "Compare listwise deletion with mean imputation", "Write a Methods paragraph with numbers"], "zeros_ba")
s = d.new(); header(s, "Project 01", "Step by step", "Your tasks")
card(s, MX, TOP, 820, 464)
T = [("Define", " 0 as missing in the five clinical variables"), ("Describe", " how many values are missing per variable, and in how many rows"),
     ("Find", " the most common missing pattern, and check: is skinfold ever missing without insulin?"), ("Compare", " women with and without insulin on age, glucose and diabetes status"),
     ("Count", " the complete cases and compare their mean age with all 768"), ("Write", " a four-sentence missing-data paragraph")]
for i, (a, b) in enumerate(T):
    y = TOP + 30 + i * 70
    badge(s, MX + 32, y + 4, i + 1, d=30)
    s.text(MX + 80, y, 710, 62, [(a, {"weight": 700}), (b, {})], size=18, lh=1.4)
s.rect(MX + 844, TOP, 420, 464, fill="navy", r=18)
label(s, MX + 880, TOP + 160, 360, "Deliverable", color="yellow")
s.text(MX + 880, TOP + 196, 350, 200, "A missing-data summary table and one Methods paragraph, with the Syntax that produced them.", size=22, color="card", lh=1.5)

# 17 recap
s = d.new("cover"); header(s, "Recap", "Part 02 · Missing Values", "What you can do now")
card(s, MX, TOP, 780, 464)
checks(s, MX + 32, TOP + 40, 720, ["Find missing values hiding as codes and zeros", "Describe how much is missing and in which patterns", "Test whether missingness is related to other variables", "Explain the cost of listwise deletion and mean imputation", "Report missing data with numbers"], gap=82, size=20)
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18)
label(s, MX + 840, TOP + 40, 380, "Next", color="yellow")
s.text(MX + 840, TOP + 76, 390, 120, "Outliers", size=28, weight=700, color="card", lh=1.3)
s.text(MX + 840, TOP + 150, 390, 200, "From single extreme values to unusual combinations, and what each decision does to your results.", size=18, color="soft", lh=1.55)

d.build("Topic01_Missing_full", "Part 02 · Missing Values")
