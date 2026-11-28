from kit import *

# ======================= ZEROS =======================
d = Deck("Part 02 · Impossible Zeros")
cover(d, "Deep dive · Data Cleaning", "Impossible\nZeros", "Some zeros are real values. Others mean “not measured”. Find out which is which before you calculate anything.",
      sublabel="Data Cleaning · Impossible zeros", panel=lambda s, x, y, w, h: vimg(s, x, y, w, h, "div_zeros", r=22))
s = d.new(); header(s, "Part 02", "Learning outcomes", "By the end of this part you will be able to…")
card(s, MX, TOP, 620, 380); card(s, MX + 644, TOP, 620, 380)
label(s, MX + 32, TOP + 32, 500, "Think"); label(s, MX + 676, TOP + 32, 500, "Do in SPSS")
checks(s, MX + 32, TOP + 76, 560, ["Tell a real zero from “not measured”", "Decide, column by column, whether 0 is possible", "Explain how zeros bias means and correlations", "Describe what you changed, in one sentence"])
checks(s, MX + 676, TOP + 76, 560, ["Count zeros with Frequencies", "Set 0 as a missing value in Variable View", "Check the result: Valid and Missing rows", "Compare statistics before and after"])
callout(s, MX, TOP + 404, CW, 84, [("A zero is a number. ", {}), ("If nobody measured anything, it should not be a number.", {"color": "navy", "weight": 600})])

d.divider("3.1", "When zero\nisn’t zero", "A zero can be a real count, or a blank someone filled in.", panel=img_panel("div_zeros"))
s = d.new(); header(s, "3.1", "Count them", "652 zeros where zero is impossible")
stat(s, MX, TOP, 400, 220, "374", "women with Insulin = 0 (48.7%)", color="rust")
stat(s, MX, TOP + 244, 400, 220, "652", "zeros in five clinical columns", fill="cream", border="cream")
card(s, MX + 424, TOP, 840, 464); label(s, MX + 460, TOP + 32, 600, "Zeros per column · Frequencies")
hbars(s, MX + 460, TOP + 84, 776, [("Insulin", 374), ("SkinThickness", 227), ("BloodPressure", 35), ("BMI", 11), ("Glucose", 5)], 374, gap=70, hot=lambda v: v > 100)
s.text(MX + 460, TOP + 430, 760, 26, "Analyze › Descriptive Statistics › Frequencies", size=15, color="body")
s = d.new(); header(s, "3.1", "Column by column", "Can this value really be 0?")
table(s, MX, TOP, [("Variable", 330), ("Zeros", 150), ("Can it be 0?", 250), ("Decision", 534)],
      [["Pregnancies", "111", ("Yes", {"color": "navy", "bold": True}), "Keep · never pregnant"],
       ["Glucose · BloodPressure · BMI", "5 · 35 · 11", ("No", {"color": "rust", "bold": True}), "Set as missing"],
       ["SkinThickness · Insulin", "227 · 374", ("No", {"color": "rust", "bold": True}), "Set as missing · test not done"],
       ["Outcome", "500", ("Yes", {"color": "navy", "bold": True}), "Keep · 0 means no diabetes"],
       ["Age · Pedigree function", "0 · 0", "—", "Nothing to do"]], rh=58, size=17)
callout(s, MX, TOP + 380, CW, 84, [("Rule: ", {"weight": 700, "color": "navy"}), ("decide from what the variable measures, not from how many zeros it has.", {})])

d.divider("3.2", "What zeros do\nto your results", "Zeros pull means down, inflate spread, and invent or hide relationships.", panel=img_panel("zeros_ba"))
s = d.new(); header(s, "3.2", "Same file, before and after", "The insulin mean almost doubles")
vimg(s, MX, TOP - 12, 404, 506, "zeros_ba", fit="contain")
card(s, MX + 444, TOP, 820, 220); label(s, MX + 480, TOP + 32, 700, "Mean insulin")
s.text(MX + 480, TOP + 70, 330, 110, "79.8", size=88, weight=700, color="muted", lh=1)
s.text(MX + 790, TOP + 70, 60, 110, "→", size=60, color="navy", align="center", valign="middle")
s.text(MX + 870, TOP + 70, 380, 110, "155.5", size=88, weight=700, color="navy", lh=1)
s.text(MX + 480, TOP + 172, 300, 30, "With zeros · n = 768", size=16, color="body")
s.text(MX + 870, TOP + 172, 380, 30, "Zeros as missing · n = 394", size=16, color="navy", weight=600)
callout(s, MX + 444, TOP + 244, 820, 220, [("Median: 30.5 → 125.\n", {"weight": 700}), ("Every summary of insulin changes, though no patient changed.", {"color": "body"})], size=21)
s = d.new(); header(s, "3.2", "Every column", "Means before and after")
table(s, MX, TOP, [("Variable", 330), ("Mean with zeros", 260), ("Mean, zeros as missing", 300), ("n after", 180), ("SD after", 194)],
      [["Insulin", "79.8", ("155.5", {"bold": True, "color": "navy"}), "394", "118.8"], ["SkinThickness", "20.5", ("29.2", {"bold": True, "color": "navy"}), "541", "10.5"],
       ["BloodPressure", "69.1", ("72.4", {"bold": True, "color": "navy"}), "733", "12.4"], ["BMI", "32.0", "32.5", "757", "6.9"], ["Glucose", "120.9", "121.7", "763", "30.5"]], rh=56, size=18)
s.text(MX, TOP + 390, CW, 60, "The more zeros a column has, the more its mean moves.", size=18, color="body", valign="middle")
s = d.new(); header(s, "3.2", "Relationships", "Zeros invent links, and hide real ones")
table(s, MX, TOP, [("Correlation", 420), ("With zeros", 260), ("Zeros as missing", 300), ("What happened", 284)],
      [["Skinfold × Insulin", ("0.44", {"bold": True, "color": "rust"}), "0.19", "Invented by shared zeros"],
       ["Glucose × Insulin", "0.33", ("0.58", {"bold": True, "color": "navy"}), "Real link was hidden"],
       ["BMI × Skinfold", "0.39", ("0.65", {"bold": True, "color": "navy"}), "Real link was hidden"]], rh=62, size=18)
callout(s, MX, TOP + 300, CW, 150, [("Why skinfold and insulin looked linked: ", {"weight": 700, "color": "navy"}),
        ("All 227 women without a skinfold value also have insulin = 0, so the two are 0 together. The correlation measured the gaps, not the patients.", {})], size=20)

d.divider("3.3", "Fix it in SPSS,\nand check it", "Tell SPSS which code means missing, then confirm it counted what you expect.", panel=img_panel("zeros_ba"))
s = d.new(); header(s, "3.3", "Two ways", "Define as missing, or recode")
for i, (t, b, tg, f) in enumerate([("Define as missing", "Variable View › Missing › Discrete missing values = 0. The 0 stays in the file but is left out of every calculation.", "Recommended · easy to undo", "cream"),
                                   ("Recode to blank", "Transform › Recode into Same Variables · 0 → System-missing. The 0 is replaced by an empty cell.", "Do it on a copy", "card")]):
    x = MX + i * 644; card(s, x, TOP, 620, 360, fill=f, border="cream" if f == "cream" else "line")
    badge(s, x + 32, TOP + 32, i + 1, d=40, size=18)
    s.text(x + 32, TOP + 96, 560, 44, t, size=28, weight=700)
    s.text(x + 32, TOP + 150, 556, 130, b, size=19, color="body", lh=1.55)
    tag(s, x + 32, TOP + 296, tg, fill="yellow" if i == 0 else "tag", color="ink" if i == 0 else "navy")
callout(s, MX, TOP + 384, CW, 80, [("Never set 0 as missing for Pregnancies or Outcome: ", {"weight": 700}), ("there, 0 is a real answer.", {})])
s = d.new(); header(s, "3.3", "Do it in SPSS", "Define missing values in Variable View")
card(s, MX, TOP, 780, 464)
for i, (a, b) in enumerate([("Open Variable View", "Tab at the bottom-left of the window"), ("Click the Missing cell", "Only for Glucose, BloodPressure, SkinThickness, Insulin, BMI"),
                            ("Discrete missing values: 0", "Click OK; repeat or copy the cell to the other four"), ("Run Frequencies", "Check the Valid and Missing rows")]):
    y = TOP + 36 + i * 104; badge(s, MX + 32, y + 6, i + 1, d=36, size=16)
    s.text(MX + 88, y, 660, 34, a, size=22, weight=700); s.text(MX + 88, y + 38, 660, 30, b, size=17, color="body")
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18); label(s, MX + 840, TOP + 40, 380, "Check", color="yellow")
s.text(MX + 840, TOP + 80, 390, 120, "394", size=96, weight=700, color="card", lh=1)
s.text(MX + 840, TOP + 200, 390, 220, "Valid insulin values.\nMissing: 374 (user-missing).\nTotal still 768.", size=20, color="soft", lh=1.6)
s = d.new(); header(s, "3.3", "Reporting", "A zeros sentence for Methods")
card(s, MX, TOP, CW, 260); label(s, MX + 36, TOP + 32, 600, "Example, with this file’s numbers")
s.text(MX + 36, TOP + 70, CW - 72, 180, "“Values of zero for glucose, diastolic blood pressure, skinfold thickness, insulin and BMI are not physiologically possible and were treated as missing (652 values in total; insulin 374, skinfold 227). Zero values for number of pregnancies were retained.”", size=21, lh=1.6)
checks(s, MX, TOP + 290, CW, ["Which variables, and why 0 is impossible", "How many values were affected", "Which zeros you kept"], gap=46, size=18)

ask_claude(d, "3.4", [
 ("Which columns have zeros that are medically impossible? How many in each?", "652 · Insulin 374 · keep Pregnancies"),
 ("Treat those zeros as missing, then compare the means before and after.", "Insulin 79.8 → 155.5"),
 ("Does the skinfold–insulin correlation change after the fix?", "0.44 → 0.19")],
 "“I want to set 0 as a missing value for Insulin in SPSS. Give me numbered steps from the menus, no Syntax. For each step, tell me where to click, what to choose, and what I should see in the output. Then tell me how to report it.”")
project(d, "Project 03", "Project: the zero audit", [("A colleague reports a mean insulin of ", {}), ("79.8", {"weight": 700}), (" for the clinic. Check whether the zeros in the file are real values, fix them, and show what changes.", {})],
        ["diabetes_data.xlsx", "diabetes_data.sav"], ["Count zeros in every column", "Decide which zeros are impossible", "Set them as missing in SPSS", "Compare means and correlations before and after"], "div_zeros")
s = d.new(); header(s, "Project 03", "Step by step", "Your tasks")
card(s, MX, TOP, 820, 464)
for i, (a, b) in enumerate([("Count", " zeros in all nine variables with Frequencies"), ("Classify", " each column: can 0 be a real value?"), ("Define", " 0 as missing in the five clinical columns only"),
                            ("Compare", " the insulin mean, median and N before and after"), ("Recompute", " r(skinfold, insulin) before and after"), ("Write", " the Methods sentence")]):
    y = TOP + 30 + i * 70; badge(s, MX + 32, y + 4, i + 1, d=30); s.text(MX + 80, y, 710, 62, [(a, {"weight": 700}), (b, {})], size=18, lh=1.4)
s.rect(MX + 844, TOP, 420, 464, fill="navy", r=18); label(s, MX + 880, TOP + 160, 360, "Deliverable", color="yellow")
s.text(MX + 880, TOP + 196, 350, 200, "A before/after table and one Methods sentence, with the Syntax file.", size=22, color="card", lh=1.5)
s = d.new("cover"); header(s, "Recap", "Part 02 · Impossible Zeros", "What you can do now")
card(s, MX, TOP, 780, 464)
checks(s, MX + 32, TOP + 40, 720, ["Tell a real zero from a blank", "Decide column by column, not by count", "Show how zeros bias means and correlations", "Set 0 as missing and check the counts", "Report it in one sentence"], gap=82, size=20)
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18); label(s, MX + 840, TOP + 40, 380, "Next", color="yellow")
s.text(MX + 840, TOP + 76, 390, 120, "Duplicate Cases", size=28, weight=700, color="card", lh=1.3)
s.text(MX + 840, TOP + 150, 390, 200, "The same patient entered twice: find the copies, compare them, then decide.", size=18, color="soft", lh=1.55)
d.build("Topic03_Zeros_full", "Part 02 · Impossible Zeros")

# ======================= DUPLICATES =======================
d = Deck("Part 02 · Duplicate Cases")
cover(d, "Deep dive · Data Cleaning", "Duplicate\nCases", "The same patient entered twice inflates your sample. Find the copies, compare them, and decide before any analysis.",
      sublabel="Data Cleaning · Duplicate cases", panel=lambda s, x, y, w, h: vimg(s, x, y, w, h, "div_dups", r=22))
s = d.new(); header(s, "Part 02", "Learning outcomes", "By the end of this part you will be able to…")
card(s, MX, TOP, 620, 380); card(s, MX + 644, TOP, 620, 380)
label(s, MX + 32, TOP + 32, 500, "Think"); label(s, MX + 676, TOP + 32, 500, "Do in SPSS")
checks(s, MX + 32, TOP + 76, 560, ["Explain why duplicates bias results", "Tell exact copies from conflicting records", "Know that the matching key changes what you find", "Decide what to keep, and document it"])
checks(s, MX + 676, TOP + 76, 560, ["Use Identify Duplicate Cases", "Match on the ID, then on the values", "Compare the copies side by side", "Remove extra copies on a saved copy of the file"])
callout(s, MX, TOP + 404, CW, 84, [("Practice file: ", {"weight": 700}), ("a training copy of the public Pima file with 11 duplicate rows added on purpose (779 rows). Not for analysis.", {})])

d.divider("4.1", "What counts as\na duplicate", "Same person, same visit, entered more than once.", panel=img_panel("div_dups"))
s = d.new(); header(s, "4.1", "Why it matters", "The same patient, twice")
stat(s, MX, TOP, 400, 220, "779", "rows in the practice file · for 768 women", color="rust")
stat(s, MX, TOP + 244, 400, 220, "11", "extra rows to find and resolve", fill="cream", border="cream")
card(s, MX + 424, TOP, 840, 464); label(s, MX + 460, TOP + 32, 700, "What duplicates do")
for i, (a, b) in enumerate([("Inflate n", "Tests think you have more independent people than you do"), ("Double-weight some people", "Their values count twice in every mean and model"),
                            ("Hide conflicts", "Two copies with different values: which one is true?")]):
    y = TOP + 80 + i * 120; badge(s, MX + 460, y + 4, i + 1, d=36, size=16)
    s.text(MX + 512, y, 700, 40, a, size=24, weight=700); s.text(MX + 512, y + 44, 700, 60, b, size=18, color="body", lh=1.4)
s = d.new(); header(s, "4.1", "Three kinds", "Not every duplicate looks the same")
table(s, MX, TOP, [("Kind", 320), ("What it looks like", 470), ("In the file", 160), ("Example", 314)],
      [["Exact copy", "Same CaseID, every value identical", ("6", {"bold": True, "color": "navy"}), "Case 25 (rows 25, 41)"],
       ["Conflicting copy", "Same CaseID, one value differs", ("3", {"bold": True, "color": "rust"}), "Case 77: BMI 32.6 / 42.6"],
       ["Copy with a new ID", "Different CaseID, every value identical", ("2", {"bold": True, "color": "navy"}), "Cases 150 and 769"]], rh=62, size=18)
callout(s, MX, TOP + 300, CW, 150, [("Identical values with a different ID are almost always a double entry ", {"weight": 700, "color": "navy"}),
        ("when nine measurements all match. Still, confirm with the source before you delete.", {})], size=20)

d.divider("4.2", "Find them", "What you match on decides what you find.", panel=img_panel("div_dups"))
s = d.new(); header(s, "4.2", "Two searches", "Match on the ID, then on the values")
for i, (n, c, colr, f) in enumerate([("9", "extra rows sharing a CaseID\n6 exact + 3 conflicting", "rust", "card"), ("8", "extra rows with identical values, ID ignored\n6 exact + 2 with a new ID", "rust", "card"),
                                     ("6", "found by both searches", "navy", "cream"), ("11", "extra rows in total · 779 − 11 = 768", "navy", "cream")]):
    x = MX + (i % 2) * 644; y = TOP + (i // 2) * 244
    stat(s, x, y, 620, 220, n, c, color=colr, fill=f, border="cream" if f == "cream" else "line")
s = d.new(); header(s, "4.2", "Do it in SPSS", "Identify Duplicate Cases")
card(s, MX, TOP, 780, 464)
for i, (a, b) in enumerate([("Data › Identify Duplicate Cases", "Define matching cases by: CaseID"), ("Keep the indicator variable", "PrimaryLast: 1 = first copy, 0 = extra copy"),
                            ("Run it again on the values", "Match on all variables except CaseID"), ("List the extra copies", "Select Cases: PrimaryLast = 0, then compare")]):
    y = TOP + 36 + i * 104; badge(s, MX + 32, y + 6, i + 1, d=36, size=16)
    s.text(MX + 88, y, 660, 34, a, size=22, weight=700); s.text(MX + 88, y + 38, 660, 30, b, size=17, color="body")
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18); label(s, MX + 840, TOP + 40, 380, "Tip", color="yellow")
s.text(MX + 840, TOP + 80, 390, 300, "Sort by CaseID first so the copies sit next to each other. SPSS adds a count variable too: MatchSequence shows which copy is which.", size=20, color="card", lh=1.55)

d.divider("4.3", "Compare, then\ndecide", "Delete a copy only after you know it is a copy.", panel=img_panel("div_dups"))
s = d.new(); header(s, "4.3", "Conflicts", "Three cases whose copies disagree")
table(s, MX, TOP, [("CaseID", 160), ("Variable", 220), ("Copy 1", 180), ("Copy 2", 180), ("What to do", 524)],
      [["77", "BMI", "32.6", ("42.6", {"bold": True, "color": "rust"}), "Check the source record"], ["300", "Age", "58", ("68", {"bold": True, "color": "rust"}), "Check the source record"],
       ["455", "Glucose", "100", ("120", {"bold": True, "color": "rust"}), "Check the source record"]], rh=62, size=18)
callout(s, MX, TOP + 290, CW, 160, [("If the source can’t be checked, ", {"weight": 700, "color": "navy"}), ("keep one copy, set the conflicting value to missing, and write it in the cleaning log.", {})], size=21)
s = d.new(); header(s, "4.3", "Decision guide", "What to do with each kind")
for i, (t, b, tg) in enumerate([("Exact copy", "Delete the extra copy. Keep the first.", "6 rows"), ("Conflicting copy", "Check the source. Keep the correct one, or set the value missing.", "3 rows"), ("New ID, same values", "Confirm it is the same person, then delete the new ID.", "2 rows")]):
    x = MX + i * 428; card(s, x, TOP, 408, 300); badge(s, x + 32, TOP + 32, i + 1, d=40, size=18)
    s.text(x + 32, TOP + 96, 350, 40, t, size=26, weight=700); s.text(x + 32, TOP + 146, 340, 90, b, size=19, color="body", lh=1.5)
    tag(s, x + 32, TOP + 242, tg, fill="yellow", color="ink")
callout(s, MX, TOP + 330, CW, 130, [("Work on a copy of the file. ", {"weight": 700, "color": "navy"}), ("Data › Select Cases › Delete unselected cases cannot be undone after you save.", {"color": "body"})], size=21)
s = d.new(); header(s, "4.3", "Before and after", "What the cleaning changes")
table(s, MX, TOP, [("", 380), ("Practice file", 300), ("After removing 11", 300), ("Original file", 284)],
      [["Rows", ("779", {"bold": True, "color": "rust"}), ("768", {"bold": True, "color": "navy"}), "768"], ["Has diabetes", "34.7%", "34.9%", "34.9%"], ["Mean age", "33.28", "33.24", "33.24"]], rh=58, size=18)
callout(s, MX, TOP + 250, CW, 140, [("Small changes here, because 11 of 779 rows were copies. ", {"weight": 700}), ("In registers and merged files, duplicates can be a large share of the data, and the bias grows with them.", {"color": "body"})], size=20)
s = d.new(); header(s, "4.3", "Reporting", "A duplicates sentence for Methods")
card(s, MX, TOP, CW, 240); label(s, MX + 36, TOP + 32, 600, "Example, with the practice file’s numbers")
s.text(MX + 36, TOP + 70, CW - 72, 160, "“Duplicate records were identified by participant ID and by identical values on all variables. Eleven duplicate rows were found (six exact copies, three conflicting copies resolved against source records, two copies under a new ID) and removed, leaving 768 participants.”", size=21, lh=1.6)
checks(s, MX, TOP + 270, CW, ["How you searched (ID and values)", "How many duplicates of each kind", "How conflicts were resolved, and the final n"], gap=46, size=18)

ask_claude(d, "4.4", [
 ("Are there duplicate rows in this file? Sort them by kind.", "11 extra: 6 exact, 3 conflicting, 2 new ID"),
 ("Show me the copies that disagree, side by side.", "Cases 77, 300 and 455"),
 ("How many rows remain after removing the extra copies?", "768")],
 "“I want to find duplicate cases by CaseID in SPSS. Give me numbered steps from the menus, no Syntax. For each step, tell me where to click, what to choose, and what I should see in the output. Then tell me how to report it.”")
project(d, "Project 04", "Project: the duplicate audit", [("A merged file arrives with ", {}), ("779 rows", {"weight": 700}), (" for a study of 768 women. Find every duplicate, decide what to keep, and document each decision.", {})],
        ["diabetes_practice.xlsx", "diabetes_practice.sav"], ["Search for duplicates by ID and by values", "Classify each duplicate by kind", "Compare conflicting copies", "Report the final n with a cleaning log"], "div_dups")
s = d.new(); header(s, "Project 04", "Step by step", "Your tasks")
card(s, MX, TOP, 820, 464)
for i, (a, b) in enumerate([("Open", " the practice file and count the rows"), ("Identify", " duplicates by CaseID and count the extra copies"), ("Identify", " duplicates by values, ignoring CaseID"),
                            ("Compare", " the 3 conflicting cases side by side"), ("Remove", " the extra copies on a saved copy of the file"), ("Log", " every decision and the final n")]):
    y = TOP + 30 + i * 70; badge(s, MX + 32, y + 4, i + 1, d=30); s.text(MX + 80, y, 710, 62, [(a, {"weight": 700}), (b, {})], size=18, lh=1.4)
s.rect(MX + 844, TOP, 420, 464, fill="navy", r=18); label(s, MX + 880, TOP + 160, 360, "Deliverable", color="yellow")
s.text(MX + 880, TOP + 196, 350, 200, "A clean file with 768 rows and a log of every removed copy.", size=22, color="card", lh=1.5)
s = d.new("cover"); header(s, "Recap", "Part 02 · Duplicate Cases", "What you can do now")
card(s, MX, TOP, 780, 464)
checks(s, MX + 32, TOP + 40, 720, ["Explain how duplicates bias results", "Search by ID and by values", "Tell exact, conflicting and re-ID’d copies apart", "Resolve conflicts before deleting", "Report the final n and the method"], gap=82, size=20)
s.rect(MX + 804, TOP, 460, 464, fill="navy", r=18); label(s, MX + 840, TOP + 40, 380, "Next", color="yellow")
s.text(MX + 840, TOP + 76, 390, 120, "Part 03 · Restructuring & Reshaping Data", size=26, weight=700, color="card", lh=1.3)
s.text(MX + 840, TOP + 180, 390, 200, "Clean data, now in the right shape: wide and long formats, merging files, computing new variables.", size=18, color="soft", lh=1.55)
d.build("Topic04_Duplicates_full", "Part 02 · Duplicate Cases")
