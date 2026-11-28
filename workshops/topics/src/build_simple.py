from simple import *

# ================= A · Missing values =================
d = Deck("Data Cleaning · Missing Values")
simple_cover(d, "Missing\nValues", "Find the gaps, understand why they are there, and choose a way to handle them that you can defend.", "Data Cleaning · Missing values", "missing")
idea(d, "1", "Spot it", "Missing is not always blank", [("An empty cell", "SPSS shows a dot and skips it"), ("A code: 0, 99, 999", "SPSS counts it as a real value"), ("Text: “NA”, “-”", "The column may be read as text")], "missing",
     note=[("In our file the code is ", {}), ("0", {"weight": 700, "color": "rust"}), (": 652 zeros in five columns.", {})])
s = d.new(); header(s, "2", "Describe it", "How much is missing?")
card(s, MX, TOP, 820, 464); label(s, MX + 32, TOP + 30, 700, "Missing per variable · % of 768")
hbars(s, MX + 32, TOP + 76, 760, [("Insulin", 48.7), ("SkinThickness", 29.6), ("BloodPressure", 4.6), ("BMI", 1.4), ("Glucose", 0.7)], 50, gap=74, hot=lambda v: v > 20, fmt=lambda v: f"{v:.1f}", unit="%")
stat(s, MX + 844, TOP, 420, 220, "376", "rows with at least one gap", color="rust")
stat(s, MX + 844, TOP + 244, 420, 220, "392", "rows complete on all five", fill="cream", border="cream")
idea(d, "3", "Look for structure", "Gaps come in patterns", [("11 patterns", "Navy = missing, one row per pattern"), ("192 rows lack skinfold and insulin", "The two tests were skipped together"), ("Skinfold is never missing alone", "227 of 227 also lack insulin")], "patterns")
s = d.new(); header(s, "4", "Why it matters", "Why is it missing?")
M = [("MCAR", "Nothing to do with any value", "A tube broke in transit"), ("MAR", "Linked to something you measured", "Older women tested less often"), ("MNAR", "Linked to the missing value itself", "Very high values not recorded")]
for i, (a, b, e) in enumerate(M):
    x = MX + i * 428; card(s, x, TOP, 408, 320); s.rect(x, TOP, 408, 8, fill="navy" if i == 1 else "soft", r=4)
    s.text(x + 30, TOP + 40, 350, 60, a, size=44, weight=700, color="navy")
    s.text(x + 30, TOP + 120, 350, 70, b, size=22, weight=600, lh=1.35)
    s.text(x + 30, TOP + 220, 350, 70, "e.g. " + e, size=18, color="body", lh=1.4)
callout(s, MX, TOP + 350, CW, 110, [("The reason decides the method. ", {"weight": 700, "color": "navy"}), ("You can test MCAR against MAR with your own data; MNAR needs knowledge of how the data were collected.", {})], size=19)
idea(d, "5", "Test it with our data", "Missing insulin is linked to age", stats=[("35.8", "mean age · insulin missing", "rust"), ("30.8", "mean age · insulin recorded", "navy")],
     picture="askcheck", note=[("p < .001", {"weight": 700, "color": "navy"}), (" · not linked to diagnosis (p = .29) or glucose (p = .39). So: not MCAR.", {})])
big_change(d, "6", "Option 1 · delete rows", "Deleting rows changes your sample", "768", "392", "women in the file · mean age 33.2", "complete rows · mean age 30.9",
           [("The complete rows are younger. ", {"weight": 700}), ("Your results describe them, not all 768 women.", {})], picture="decide")
big_change(d, "7", "Option 2 · fill with the mean", "Filling with the mean is a trap", "118.8", "85.0", "SD of insulin · real values", "SD after filling 374 gaps with 155.5",
           [("The mean stays the same; everything else gets worse. ", {"weight": 700}), ("The correlation with glucose drops from 0.58 to 0.42.", {})], picture="decide")
steps(d, "8", "Do it in SPSS", "Four steps", [("Define the codes as missing", "Variable View › Missing › Discrete missing values = 0"), ("Describe the gaps", "Frequencies · or Analyze › Missing Value Analysis"),
      ("Compare groups", "Compute ins_miss = MISSING(Insulin) · T Test by ins_miss"), ("Choose and report", "Complete cases, or Analyze › Multiple Imputation")], picture="log")
s = d.S[-1]; s.notes = "Missing Value Analysis and Multiple Imputation need the SPSS Missing Values module."
idea(d, "9", "Report it", "Say it in four sentences", [("How it was coded", "Zeros treated as missing (652 values)"), ("How much", "Insulin 48.7%, skinfold 29.6%"), ("What it was linked to, and the final n", "Older age · 392 complete cases")], "log")
tasks(d, "Your turn", [("Define", " 0 as missing in the five columns"), ("Count", " the gaps per variable, and rows with any gap"), ("Find", " the most common pattern"),
      ("Compare", " age and diagnosis for insulin missing vs recorded"), ("Write", " the four-sentence paragraph")], "A missing-data table and one Methods paragraph.")
d.build("01_Missing_Values", "Data Cleaning · Missing Values")

# ================= B · Outliers =================
d = Deck("Data Cleaning · Outliers")
simple_cover(d, "Outliers", "Find extreme values and unusual combinations, decide what to do, and show that your result holds.", "Data Cleaning · Outliers", "outlier")
s = d.new(); header(s, "1", "Before any rule", "Three kinds of outlier")
K = [("Error", "A typo or a faulty reading", "Skinfold 99 mm, next value 63", "Correct or set missing"), ("Real extreme", "True but rare", "Insulin 846 with glucose 189", "Keep and flag"), ("Unusual mix", "Normal alone, rare together", "Skinfold 63 with insulin 14", "Check the source")]
for i, (a, b, e, tg) in enumerate(K):
    x = MX + i * 428; card(s, x, TOP, 408, 360)
    s.text(x + 30, TOP + 36, 350, 50, a, size=32, weight=700, color="navy")
    s.text(x + 30, TOP + 100, 350, 40, b, size=21, weight=600)
    s.text(x + 30, TOP + 160, 350, 80, "e.g. " + e, size=18, color="body", lh=1.4)
    tag(s, x + 30, TOP + 290, tg, fill="yellow", color="ink")
from charts import boxplot, scatter
s = d.new(); header(s, "2", "See it", "One picture: the boxplot")
card(s, MX, TOP, CW, 290); boxplot(s, MX + 20, TOP + 20, CW - 40, 260)
for i, (n, c) in enumerate([("125", "median insulin"), ("360.6", "upper fence (Q3 + 1.5 × IQR)"), ("24", "values beyond the fence")]):
    stat(s, MX + i * 428, TOP + 314, 408, 150, n, c, color="rust" if i == 2 else "navy")
idea(d, "3", "Two common rules", "Two rules, two answers", stats=[("5", "insulin values with |z| > 3.29", "navy"), ("24", "insulin values beyond 1.5 × IQR", "rust")], picture="outlier",
     note=[("Insulin is skewed (2.17). ", {"weight": 700}), ("z-scores assume a bell shape, so use the boxplot rule here.", {})])
idea(d, "4", "Look at whole rows", "Unusual combinations", stats=[("7", "cases flagged by Mahalanobis distance (5 variables)", "rust")], picture="outlier",
     lines=[("Case 446", "Skinfold 63 mm with insulin 14 µU/mL")], note=[("Regression › Linear › Save › Mahalanobis", {"color": "navy", "weight": 600}), (" · cut-off 20.52", {})])
idea(d, "5", "Decide", "Keep or remove?", [("An error?", "Correct it from the source, or set missing"), ("A real patient?", "Keep it, and flag it in a new column"), ("Not sure?", "Analyse with and without it")], "decide")
s = d.new(); header(s, "6", "Check the impact", "Does the result change?")
card(s, MX, TOP, 640, 464); scatter(s, MX + 10, TOP + 10, 620, 444)
stat(s, MX + 664, TOP, 290, 220, "0.58", "r(glucose, insulin) · all 393")
stat(s, MX + 974, TOP, 290, 220, "0.56", "without the 24 · 369 cases", fill="cream", border="cream")
callout(s, MX + 664, TOP + 244, 600, 220, [("Almost the same.\n", {"weight": 700, "color": "navy"}), ("Keep the values and report both results in one sentence.", {"color": "body"})], size=21)
steps(d, "7", "Do it in SPSS", "Four steps", [("Boxplot", "Analyze › Descriptive Statistics › Explore › Plots"), ("z-scores", "Descriptives › Save standardized values · flag |Z| > 3.29"),
      ("Mahalanobis", "Regression › Linear › Save › Mahalanobis"), ("Flag, don’t delete", "Compute ins_outlier = (Insulin > 361)")], picture="log")
idea(d, "8", "Report it", "Say it in four sentences", [("Which rule", "Boxplot 1.5 × IQR; Mahalanobis, p < .001"), ("How many", "24 insulin values; 7 combinations"), ("Your decision, and the check", "Kept · r = .58 vs .56 without them")], "log")
tasks(d, "Your turn", [("Draw", " the insulin boxplot and read the fence"), ("Count", " values beyond the fence, and |z| > 3.29"), ("Compute", " Mahalanobis and list the flagged cases"),
      ("Decide", " for case 14 and case 446"), ("Compare", " the correlation with and without the 24")], "An outlier table, a decision for each case, and one Methods paragraph.")
d.build("02_Outliers", "Data Cleaning · Outliers")

# ================= C · Duplicates & zeros =================
d = Deck("Data Cleaning · Duplicates & Zeros")
simple_cover(d, "Duplicates\n& Zeros", "Two quick checks before any analysis: zeros that are really blanks, and patients entered twice.", "Data Cleaning · Duplicates & zeros", "duplicates")
idea(d, "1", "Part 1 · Zeros", "A zero that isn’t a value", [("652 zeros in five columns", "Glucose, BP, skinfold, insulin, BMI"), ("Insulin = 0 in 374 rows", "48.7% of the file"), ("0 here means “not measured”", "Nobody alive has a BP of 0")], "zeros")
big_change(d, "2", "Part 1 · Zeros", "One step changes the mean", "79.8", "155.5", "mean insulin with the zeros", "zeros set as missing · n = 394",
           [("Nothing about the patients changed, ", {"weight": 700}), ("only how missing tests were coded.", {})], picture="zeros")
steps(d, "3", "Part 1 · Do it in SPSS", "Set 0 as missing", [("Open Variable View", "Tab at the bottom-left"), ("Click the Missing cell", "For the five clinical columns"),
      ("Discrete missing values: 0", "SPSS now leaves 0 out"), ("Run Descriptives again", "Check the mean and the N")], result=("Result", "155.5", "mean insulin on 394 real values · was 79.8"))
idea(d, "4", "Part 2 · Duplicates", "The same patient, twice", [("Inflates your n", "779 rows for 768 women"), ("Double-counts people", "Their values weigh twice"), ("Hides conflicts", "Which copy is right?")], "duplicates",
     note=[("Practice file: ", {"weight": 700}), ("a training copy of the public file with 11 duplicate rows added on purpose.", {})])
idea(d, "5", "Part 2 · Two kinds", "Same ID is not always the same record", [("Exact copy", "Same ID, same values · keep one"), ("Same ID, a value differs", "Case 77: BMI 32.6 or 42.6? · check the source"), ("Same values, new ID", "Cases 150 and 769 · likely double entry")], "sameid")
s = d.new(); header(s, "6", "Part 2 · In the practice file", "What you search on changes what you find")
for i, (n, c, colr) in enumerate([("779", "rows in the practice file", "navy"), ("9", "extra rows sharing an ID", "rust"), ("8", "extra rows with identical values (ID ignored)", "rust"), ("768", "rows after cleaning", "cream")]):
    x = MX + (i % 2) * 644; y = TOP + (i // 2) * 244
    stat(s, x, y, 620, 220, n, c, color="navy" if colr == "cream" else colr, fill="cream" if colr == "cream" else "card", border="cream" if colr == "cream" else "line")
steps(d, "7", "Part 2 · Do it in SPSS", "Identify Duplicate Cases", [("Data › Identify Duplicate Cases", "Define matching cases by: CaseID"), ("Keep the indicator", "PrimaryLast = 0 marks the extra copies"),
      ("Run it again on the values", "Match on all variables except CaseID"), ("Check every conflict", "Never delete before you compare the copies")], result=("Found", "9 + 2", "9 extra rows by ID, plus 2 copies with a new ID"))
idea(d, "8", "Part 2 · Decide", "Keep one, check the rest", [("6 exact copies", "Delete the extra copy"), ("3 conflicts (cases 77, 300, 455)", "Go back to the source"), ("2 copies with a new ID", "Check, then delete the new ID")], "decide")
tasks(d, "Your turn", [("Set", " 0 as missing and compare the insulin mean"), ("Open", " the practice file and count its rows"), ("Find", " duplicates by CaseID, then by values"),
      ("List", " the 3 cases whose copies disagree"), ("Write", " the final n and log every decision")], "A clean file with 768 rows and a cleaning log.")
d.build("03_Duplicates_and_Zeros", "Data Cleaning · Duplicates & Zeros")
