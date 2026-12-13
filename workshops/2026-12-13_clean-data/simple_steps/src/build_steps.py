from kit import *

d = Deck("Part 02 · Missing Values")
STEPS = [("Find", "Tell SPSS what missing looks like"), ("Count", "How many gaps, and where"),
         ("Who", "Are the gaps random?"), ("Decide", "Delete or fill: what it costs"), ("Report", "Write it in four sentences")]

def roadmap(s, x, y, w, active=None, h=150):
    gap = 16; cw = (w - gap * 4) / 5
    for i, (a, b) in enumerate(STEPS):
        xx = int(x + i * (cw + gap)); on = active is None or i == active
        fill = "navy" if (active is not None and i == active) else "card"
        card(s, xx, y, int(cw), h, fill=fill, border=None if fill == "navy" else "line")
        badge(s, xx + 22, y + 22, i + 1, d=34, size=15, fill="yellow" if fill == "navy" else "navy", color="ink" if fill == "navy" else "card")
        s.text(xx + 22, y + 70, int(cw) - 40, 30, a, size=22, weight=700, color="card" if fill == "navy" else ("ink" if on else "muted"))
        s.text(xx + 22, y + 102, int(cw) - 36, 44, b, size=15, color="soft" if fill == "navy" else "body", lh=1.35)

def clicks(d, n, kicker, title, items, panel, note=None):
    """click-by-click steps on the left, navy panel on the right: (label, big, text)"""
    s = d.new(); header(s, f"Step {n} of 5", kicker, title)
    H_ = 464 if not note else 380
    card(s, MX, TOP, 800, H_)
    gap = (H_ - 30) / len(items)
    for i, (a, b) in enumerate(items):
        y = int(TOP + 26 + i * gap)
        badge(s, MX + 28, y + 2, i + 1, d=34, size=15)
        s.text(MX + 80, y - 2, 690, 34, a, size=21, weight=700, valign="middle")
        s.text(MX + 80, y + 34, 690, gap - 40, b, size=16, color="body", lh=1.35)
    s.rect(MX + 824, TOP, 440, 464, fill="navy", r=18)
    lab, big, txt = panel
    label(s, MX + 858, TOP + 36, 380, lab, color="yellow")
    if big:
        s.text(MX + 858, TOP + 74, 380, 110, big, size=80, weight=700, color="card", lh=1)
        s.text(MX + 858, TOP + 196, 372, 250, txt, size=19, color="soft", lh=1.55)
    else:
        s.text(MX + 858, TOP + 76, 372, 360, txt, size=19, color="card", lh=1.55)
    if note:
        callout(s, MX, TOP + 400, 800, 64, note, size=16)
    return s

def change(d, num, kicker, title, before, after, cap_b, cap_a, note):
    s = d.new(); header(s, num, kicker, title)
    card(s, MX, TOP, CW, 270)
    half = CW // 2
    s.text(MX + 40, TOP + 40, half - 80, 120, before, size=96, weight=700, color="muted", align="center", valign="middle", lh=1)
    s.text(MX + half - 40, TOP + 70, 80, 70, "→", size=60, color="navy", align="center", valign="middle")
    s.text(MX + half + 40, TOP + 40, half - 80, 120, after, size=96, weight=700, color="navy", align="center", valign="middle", lh=1)
    s.text(MX + 40, TOP + 180, half - 80, 70, cap_b, size=19, color="body", align="center", lh=1.4)
    s.text(MX + half + 40, TOP + 180, half - 80, 70, cap_a, size=19, color="navy", weight=600, align="center", lh=1.4)
    callout(s, MX, TOP + 300, CW, 164, note, size=21)
    return s

# 1 cover
def roadmap_cover(s, x, y, w, h):
    for i, (a, b) in enumerate(STEPS):
        yy = y + 46 + i * 80
        badge(s, x + 44, yy, i + 1, d=44, size=18, fill="navy" if i else "yellow", color="card" if i else "ink")
        s.text(x + 106, yy - 4, w - 150, 28, a, size=24, weight=700)
        s.text(x + 106, yy + 24, w - 150, 26, b, size=16, color="body")
cover(d, "Step by step · Data Cleaning", "Missing\nValues", "A beginner’s guide: find the gaps in SPSS, count them, and decide what to do. One click at a time.",
      sublabel="Data Cleaning · Missing values", panel=roadmap_cover)
d.S[-1].notes = "Simplified edition for a mostly beginner audience (about 70% have never used SPSS or are beginners). Same file: Pima Indians Diabetes Database, 768 women. Every SPSS path should be tried once on your own SPSS before the session."

# 2 today in 5 steps
s = d.new(); header(s, "Today", "One file, five steps", "What we will do together")
roadmap(s, MX, TOP, CW, h=170)
card(s, MX, TOP + 200, 620, 264)
label(s, MX + 32, TOP + 230, 540, "Our file")
s.text(MX + 32, TOP + 264, 560, 190, [("768 women", {"weight": 700, "color": "navy"}), (" from a diabetes study.\nGlucose, blood pressure, skinfold, insulin, BMI, age.\n", {}), ("diabetes_data.sav", {"weight": 600, "color": "rust"})], size=20, lh=1.6)
callout(s, MX + 644, TOP + 200, 620, 264, [("No statistics background needed.\n", {"weight": 700, "color": "navy"}),
        ("We open SPSS and click through every step together. Keep the file open and follow along.", {"color": "body"})], size=21)

# 3 what is a missing value
s = d.new(); header(s, "Start here", "The idea", "What is a missing value?")
card(s, MX, TOP, 780, 464)
label(s, MX + 32, TOP + 30, 700, "The first rows of our file")
rows = [["1", "148", "72", "35", "0", "33.6"], ["2", "85", "66", "29", "0", "26.6"], ["3", "183", "64", "0", "0", "23.3"], ["4", "89", "66", "23", "94", "28.1"], ["5", "137", "40", "35", "168", "43.1"]]
table(s, MX + 32, TOP + 66, [("Case", 100), ("Glucose", 130), ("BP", 100), ("Skinfold", 130), ("Insulin", 130), ("BMI", 126)],
      [[(v, {"color": "rust", "bold": True}) if v == "0" else v for v in r] for r in rows], rh=54, size=18)
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18)
label(s, MX + 840, TOP + 40, 380, "In one sentence", color="yellow")
s.text(MX + 840, TOP + 80, 390, 140, "A value that should be there, but is not.", size=30, weight=700, color="card", lh=1.3)
s.text(MX + 840, TOP + 240, 390, 200, "Nobody has an insulin level of 0, or a skinfold of 0 mm. Here, 0 means “not measured”.", size=20, color="soft", lh=1.55)

# 4 not always blank
s = d.new(); header(s, "Start here", "Spot it", "Missing is not always a blank cell")
F = [(".", "An empty cell", "SPSS shows a dot and skips it automatically.", "Nothing to do"),
     ("0", "A code: 0, 99, 999", "SPSS thinks it is a real number and uses it in every result.", "Our file · fix in Step 1"),
     ("NA", "Text: “NA”, “-”", "The column may be read as text, not numbers.", "Recode first")]
for i, (ic, t, b, tg) in enumerate(F):
    x = MX + i * 428
    card(s, x, TOP, 408, 340, fill="cream" if i == 1 else "card", border="cream" if i == 1 else "line")
    s.circle(x + 28, TOP + 32, 64, fill="yellow" if i == 1 else "tag"); s.text(x + 28, TOP + 32, 64, 64, ic, size=26, weight=700, color="navy", align="center", valign="middle")
    s.text(x + 28, TOP + 120, 350, 40, t, size=24, weight=700)
    s.text(x + 28, TOP + 168, 350, 100, b, size=19, color="body", lh=1.5)
    tag(s, x + 28, TOP + 284, tg, fill="navy" if i == 1 else "tag", color="card" if i == 1 else "navy")
callout(s, MX, TOP + 370, CW, 94, [("Our file has ", {}), ("652 zeros", {"weight": 700, "color": "rust"}), (" in five columns. Until we tell SPSS, it treats every one of them as a real measurement.", {})], size=20)

# 5 step 1 clicks
clicks(d, 1, "Find", "Tell SPSS that 0 means missing", [
    ("Open Variable View", "Open diabetes_data.sav, then click the Variable View tab at the bottom left."),
    ("Click the Missing cell of Glucose", "In the Glucose row, click the cell under Missing, then the small … button."),
    ("Choose Discrete missing values", "Type 0 in the first box, then click OK. The cell now shows 0."),
    ("Copy it to the other four", "Right-click the cell › Copy. Select the Missing cells of the other four › right-click › Paste."),
    ("Check", "All five rows show 0 in the Missing column.")],
    ("Why it matters", None, "Before this step, SPSS uses every 0 as a real value.\n\nAfter it, SPSS skips them, and every result changes.\n\nIf the Missing column already shows 0, this step is done."))

# 6 one setting changes the result
change(d, "Step 1 of 5", "Find · the result", "One setting changes the result", "79.8", "155.5", "Mean insulin, zeros counted as real values", "Mean insulin, zeros set as missing (n = 394)",
       [("Same file, same 768 women. ", {"weight": 700, "color": "navy"}), ("The only change is telling SPSS what 0 means. Check: Analyze › Descriptive Statistics › Descriptives › Insulin.", {"color": "body"})])

# 7 step 2 clicks
clicks(d, 2, "Count", "Count the gaps in each column", [
    ("Open Frequencies", "Analyze › Descriptive Statistics › Frequencies."),
    ("Move the five columns", "Select Glucose, BloodPressure, SkinThickness, Insulin and BMI, and click the arrow to move them to Variable(s)."),
    ("Untick Display frequency tables", "We only want the summary, not 768 rows of values."),
    ("Click OK and read the first table", "In the Statistics table, look at the row N › Missing.")],
    ("Insulin", "374", "of 768 women have no insulin value.\n\nThat is almost half the file."))

# 8 how much is missing
s = d.new(); header(s, "Step 2 of 5", "Count · the result", "How much is missing in each column?")
card(s, MX, TOP, 820, 464)
label(s, MX + 32, TOP + 30, 700, "Missing per column · % of 768")
hbars(s, MX + 32, TOP + 76, 760, [("Insulin", 48.7), ("SkinThickness", 29.6), ("BloodPressure", 4.6), ("BMI", 1.4), ("Glucose", 0.7)], 50, gap=72, hot=lambda v: v > 20, fmt=lambda v: f"{v:.1f}", unit="%")
s.text(MX + 32, TOP + 430, 760, 26, "374 · 227 · 35 · 11 · 5 women", size=15, color="body")
callout(s, MX + 844, TOP, 420, 464, [("Read it like this\n\n", {"weight": 700, "color": "navy"}), ("Two columns have big gaps: insulin and skinfold.\n\nThe other three are almost complete.", {"color": "body"})], size=20)

# 9 step 2b complete rows
clicks(d, 2, "Count", "How many women have every value?", [
    ("Open Descriptives", "Analyze › Descriptive Statistics › Descriptives."),
    ("Move the same five columns", "Glucose, BloodPressure, SkinThickness, Insulin, BMI › arrow › Variable(s)."),
    ("Click OK", "One table appears in the Output window."),
    ("Read the last row", "Valid N (listwise) = women with no gap in any of the five.")],
    ("Complete rows", "392", "of 768 women have all five values.\n\nThe other 376 have at least one gap."))

# 10 random or not
s = d.new(); header(s, "Step 3 of 5", "Who", "Are the gaps random, or is there a reason?")
K = [("By chance", "The gap has nothing to do with the person.", "A blood sample was lost in the lab.", "Easier to handle"),
     ("For a reason", "Some kinds of people are missing more often.", "Older women were sent for the insulin test less often.", "Changes your results")]
for i, (a, b, e, t) in enumerate(K):
    x = MX + i * 644
    card(s, x, TOP, 620, 330); s.rect(x, TOP, 620, 8, fill="navy" if i else "soft", r=4)
    s.text(x + 32, TOP + 36, 560, 50, a, size=34, weight=700, color="navy")
    s.text(x + 32, TOP + 96, 560, 70, b, size=21, lh=1.45)
    label(s, x + 32, TOP + 178, 400, "Example")
    s.text(x + 32, TOP + 206, 556, 70, e, size=19, color="body", lh=1.45)
    tag(s, x + 32, TOP + 280, t, fill="yellow" if i else "tag", color="ink" if i else "navy")
callout(s, MX, TOP + 360, CW, 104, [("You will see the names MCAR, MAR and MNAR in books. ", {"weight": 700, "color": "navy"}),
        ("Today you only need the idea: we check our own data to see whether the gaps follow a pattern.", {"color": "body"})], size=19)

# 11 step 3a marker column
clicks(d, 3, "Who", "Make a column that marks the gaps", [
    ("Open Compute Variable", "Transform › Compute Variable."),
    ("Name the new column", "In Target Variable, type ins_miss."),
    ("Write the formula", "In Numeric Expression, type MISSING(Insulin)."),
    ("Click OK", "A new column appears at the end of Data View.")],
    ("What you get", None, "ins_miss = 1\nthe insulin value is missing\n\nins_miss = 0\nthe insulin value is there\n\nNow we can compare the two groups."))

# 12 step 3b compare age
clicks(d, 3, "Who", "Compare the age of the two groups", [
    ("Open the T test", "Analyze › Compare Means › Independent-Samples T Test."),
    ("Choose the columns", "Age › Test Variable(s). ins_miss › Grouping Variable."),
    ("Define Groups", "Group 1 = 1, Group 2 = 0, then Continue."),
    ("Click OK and read Group Statistics", "Look at the Mean column: average age in each group.")],
    ("What to look for", None, "If the two ages are close, the gap may be by chance.\n\nIf they are far apart, the gap follows a pattern."))

# 13 result: older
change(d, "Step 3 of 5", "Who · the result", "Women with no insulin value are older", "35.8", "30.8", "mean age · insulin missing (374 women)", "mean age · insulin recorded (394 women)",
       [("A five-year difference, p < .001. ", {"weight": 700, "color": "navy"}), ("The gaps are not by chance. If we ignore them, our results will describe a younger group than the real one.", {"color": "body"})])

# 14 option 1 delete
change(d, "Step 4 of 5", "Decide · option 1", "Option 1: delete every row with a gap", "768", "392", "women in the file · mean age 33.2", "women left · mean age 30.9",
       [("SPSS does this on its own. ", {"weight": 700, "color": "navy"}), ("Most procedures quietly drop any woman with a gap in the columns you use. Always check the n in your output.", {"color": "body"})])

# 15 option 2 mean
change(d, "Step 4 of 5", "Decide · option 2", "Option 2: fill every gap with the average", "118.8", "85.0", "spread of insulin (SD) · real values", "spread after filling 374 gaps with 155.5",
       [("It looks tidy, but it is a trap. ", {"weight": 700, "color": "navy"}), ("374 identical values make the data look less varied than it is, and the link with glucose drops from 0.58 to 0.42. Avoid it for your analysis.", {"color": "body"})])

# 16 decision guide
s = d.new(); header(s, "Step 4 of 5", "Decide", "Which option should I choose?")
table(s, MX, TOP, [("If…", 430), ("Then…", 470), ("And always", 364)],
      [["Very few gaps, and they look random", "Deleting rows is usually fine", "Write the final n"],
       ["Many gaps, linked to another column (like ours)", "Ask about multiple imputation, a method that uses all the data", "Mention what the gaps are linked to"],
       ["You are tempted to fill with the average", ("Don’t. It distorts your results", {"color": "rust", "bold": True}), "Keep the gaps as missing"]], rh=74, size=18)
callout(s, MX, TOP + 330, CW, 134, [("Not sure? Report it honestly. ", {"weight": 700, "color": "navy"}), ("How much was missing, what it was linked to, and how many women you analysed. A reviewer can work with that.", {"color": "body"})], size=20)

# 17 report
s = d.new(); header(s, "Step 5 of 5", "Report", "Write it in four sentences")
card(s, MX, TOP, CW, 300)
label(s, MX + 36, TOP + 32, 600, "Example, with our numbers")
s.text(MX + 36, TOP + 70, CW - 72, 220, "“Zero values for glucose, blood pressure, skinfold, insulin and BMI were treated as missing (652 values). Insulin was missing for 374 of 768 participants (48.7%) and skinfold for 227 (29.6%). Participants with missing insulin were older (35.8 vs 30.8 years, p < .001). Complete data on all five variables were available for 392 participants (51.0%).”", size=20, lh=1.6)
T = ["1  How you found the gaps (Step 1)", "2  How much was missing (Step 2)", "3  What the gaps were linked to (Step 3)", "4  How many women you analysed (Step 4)"]
for i, t in enumerate(T):
    x = MX + (i % 2) * 644; y = TOP + 324 + (i // 2) * 72
    card(s, x, y, 620, 60); s.text(x + 24, y, 580, 60, t, size=18, weight=600, valign="middle")

# 18-20 ask Claude
ask_claude(d, "Bonus", [
 ("How many values are missing in each column, and how many rows are complete? Treat impossible zeros as missing.", "652 missing · 392 complete"),
 ("Are women with missing insulin different from the rest in age?", "Older: 35.8 vs 30.8 years"),
 ("What happens to my sample if I delete every incomplete row?", "768 → 392, and younger")],
 "“I am a beginner in SPSS. I want to count the missing values in each variable. Give me numbered steps from the menus, no Syntax. For each step, tell me where to click, what to choose, and what I should see in the output.”")

# 21 your turn
s = d.new(); header(s, "Your turn", "Practice", "Repeat the five steps on your own")
card(s, MX, TOP, 820, 464)
T = [("Step 1 · ", "Define 0 as missing in the five columns", "Variable View › Missing"),
     ("Step 2 · ", "Write down the gaps in each column, and the complete rows", "Frequencies · Descriptives"),
     ("Step 3 · ", "Make ins_miss and compare the age of the two groups", "Compute Variable · T Test"),
     ("Step 4 · ", "Write the n before and after deleting incomplete rows", "768 → ?"),
     ("Step 5 · ", "Write the four-sentence paragraph", "Use the example as a model")]
for i, (a, b, c) in enumerate(T):
    y = TOP + 28 + i * 86
    badge(s, MX + 32, y + 4, i + 1, d=32, size=14)
    s.text(MX + 84, y, 700, 34, [(a, {"weight": 700, "color": "navy"}), (b, {"weight": 600})], size=18, valign="middle")
    s.text(MX + 84, y + 34, 700, 30, c, size=15, color="body")
s.rect(MX + 844, TOP, 420, 464, fill="navy", r=18)
label(s, MX + 880, TOP + 120, 360, "You are done when you have", color="yellow")
s.text(MX + 880, TOP + 160, 350, 240, "One small table of the gaps, and one paragraph you can paste into your Methods.", size=22, color="card", lh=1.5)

# 22 recap
s = d.new("cover"); header(s, "Recap", "Part 02 · Missing Values", "What you did today")
card(s, MX, TOP, 780, 464)
checks(s, MX + 32, TOP + 40, 720, ["Told SPSS that 0 means missing", "Counted the gaps in each column, and the complete rows", "Checked whether the gaps follow a pattern", "Saw what deleting and filling do to your results", "Wrote a missing-data paragraph with numbers"], gap=82, size=20)
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18)
label(s, MX + 840, TOP + 40, 380, "Next", color="yellow")
s.text(MX + 840, TOP + 76, 390, 120, "Outliers", size=28, weight=700, color="card", lh=1.3)
s.text(MX + 840, TOP + 150, 390, 200, "Values that are far from the rest: how to find them, and what to do with them.", size=18, color="soft", lh=1.55)

d.build("Missing_Values_Step_by_Step", "Part 02 · Missing Values · Step by step")
