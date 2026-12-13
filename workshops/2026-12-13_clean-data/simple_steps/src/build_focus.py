"""Missing Values, focused edition: one storyline (the insulin zeros), 15 slides, real photos (Wikimedia Commons)."""
import json, os
from PIL import Image
from kit import *

PH = '/tmp/claude-0/work/pro/photos/'
CAND = json.load(open(PH + 'cand.json'))
os.makedirs(PH + 'crop', exist_ok=True)

def credit_of(key):
    r = CAND[key]
    return f"Photo: {r['artist']} · {r['lic']} · Wikimedia Commons"

def photo(s, x, y, w, h, key, fx=0.5, fy=0.5, r=18):
    """crop the photo to the exact box ratio (so PPTX and PDF match), focus point fx/fy"""
    im = Image.open(PH + key + '.jpg').convert('RGB')
    W0, H0 = im.size; target = w / h
    if W0 / H0 > target:
        cw, ch = int(H0 * target), H0
    else:
        cw, ch = W0, int(W0 / target)
    left = int(max(0, min(W0 - cw, fx * W0 - cw / 2))); top = int(max(0, min(H0 - ch, fy * H0 - ch / 2)))
    im = im.crop((left, top, left + cw, top + ch))
    sc = min(1, (w * 2) / cw); im = im.resize((int(cw * sc), int(ch * sc)), Image.LANCZOS)
    fn = f"{PH}crop/{key}_{w}x{h}_{int(fx*100)}_{int(fy*100)}.jpg"; im.save(fn, quality=88)
    s.img(x, y, w, h, "file://" + fn, fit="cover", r=r); s.items[-1]["localsrc"] = fn
    s.credit = credit_of(key)

def credit_line(s):
    if getattr(s, "credit", None):
        s.text(MX, 752, 760, 24, s.credit, size=11, color="muted", valign="middle")

d = Deck("Part 02 · Missing Values")

def clicks(n, kicker, title, items, key, panel, fx=0.5, fy=0.5):
    """numbered clicks on the left; photo on top of a navy panel on the right"""
    s = d.new(); header(s, f"Step {n} of 5", kicker, title)
    card(s, MX, TOP, 800, 464)
    gap = 434 / len(items)
    for i, (a, b) in enumerate(items):
        y = int(TOP + 26 + i * gap)
        badge(s, MX + 28, y + 2, i + 1, d=34, size=15)
        s.text(MX + 80, y - 2, 690, 34, a, size=21, weight=700, valign="middle")
        s.text(MX + 80, y + 34, 690, gap - 40, b, size=16, color="body", lh=1.35)
    s.rect(MX + 824, TOP, 440, 464, fill="navy", r=18)
    photo(s, MX + 824, TOP, 440, 200, key, fx, fy)
    lab, big, txt = panel
    label(s, MX + 856, TOP + 222, 380, lab, color="yellow")
    if big:
        s.text(MX + 856, TOP + 252, 380, 76, big, size=64, weight=700, color="card", lh=1)
        s.text(MX + 856, TOP + 338, 376, 110, txt, size=18, color="soft", lh=1.5)
    else:
        s.text(MX + 856, TOP + 254, 376, 200, txt, size=18, color="card", lh=1.5)
    return s

def change(num, kicker, title, before, after, cap_b, cap_a, note, key=None, fx=0.5, fy=0.5, sep="→"):
    s = d.new(); header(s, num, kicker, title)
    if key:  # photo on the left, numbers and note on the right
        photo(s, MX, TOP, 400, 464, key, fx, fy)
        X = MX + 424; Wd = CW - 424; half = Wd // 2
        card(s, X, TOP, Wd, 270)
        s.text(X + 20, TOP + 46, half - 60, 110, before, size=80, weight=700, color="muted", align="center", valign="middle", lh=1)
        s.text(X + half - 36, TOP + 66, 72, 70, sep, size=52 if sep == "→" else 30, color="navy", align="center", valign="middle")
        s.text(X + half + 40, TOP + 46, half - 60, 110, after, size=80, weight=700, color="navy", align="center", valign="middle", lh=1)
        s.text(X + 24, TOP + 176, half - 40, 76, cap_b, size=17, color="body", align="center", lh=1.4)
        s.text(X + half + 16, TOP + 176, half - 40, 76, cap_a, size=17, color="navy", weight=600, align="center", lh=1.4)
        callout(s, X, TOP + 294, Wd, 170, note, size=20)
        return s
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
def cover_photo(s, x, y, w, h):
    photo(s, x, y, w, h, "lab_2", 0.55, 0.45, r=22)
cover(d, "Step by step · Data Cleaning", "Missing\nValues", "Find the gaps in SPSS, count them, and decide what to do. One click at a time.",
      sublabel="Data Cleaning · Missing values", panel=cover_photo)
c = d.S[-1]; c.text(812, 552, 540, 20, c.credit, size=11, color="muted", align="right", valign="middle"); c.credit = None
c.notes = "Focused edition: one storyline from start to end, the insulin zeros. Same file: Pima Indians Diabetes Database, 768 women. Try every SPSS path once on your own SPSS before the session."

# 2 the problem
s = d.new(); header(s, "Start here", "The problem", "374 women have an insulin value of 0")
photo(s, MX, TOP, 560, 464, "tubes_2", 0.5, 0.55)
card(s, MX + 584, TOP, 680, 222)
label(s, MX + 616, TOP + 30, 600, "In our file · diabetes_data.sav")
s.text(MX + 616, TOP + 64, 620, 100, [("374", {"color": "rust"}), (" of 768", {"color": "navy"})], size=88, weight=700, lh=1, valign="middle")
s.text(MX + 616, TOP + 170, 620, 32, "women show 0 in the Insulin column.", size=20, color="body", valign="middle")
s.rect(MX + 584, TOP + 242, 680, 222, fill="navy", r=18)
s.text(MX + 616, TOP + 270, 620, 170, [("Nobody has an insulin level of 0.\n", {"weight": 700, "color": "card"}),
       ("Here, 0 means “not measured”. But SPSS does not know that: it uses every 0 as a real number.", {"color": "soft"})], size=22, lh=1.55, valign="middle")

# 3 step 1 clicks
clicks(1, "Find", "Tell SPSS that 0 means missing", [
    ("Open Variable View", "Open diabetes_data.sav, then click the Variable View tab at the bottom left."),
    ("Click the Missing cell of Insulin", "In the Insulin row, click the cell under Missing, then the small … button."),
    ("Choose Discrete missing values", "Type 0 in the first box, then click OK. The cell now shows 0."),
    ("Do the same for four more columns", "Right-click the cell › Copy. Select the Missing cells of Glucose, BloodPressure, SkinThickness and BMI › right-click › Paste."),
    ("Check", "All five rows show 0 in the Missing column.")],
    "lab_7", ("Why it matters", None, "Before: SPSS counts every 0 as a real value.\nAfter: SPSS skips them.\nAlready shows 0? This step is done."), 0.5, 0.45)

# 4 result
change("Step 1 of 5", "Find · the result", "One setting changes the result", "79.8", "155.5", "Mean insulin, zeros counted as real values", "Mean insulin, zeros set as missing (n = 394)",
       [("Same file, same 768 women. ", {"weight": 700, "color": "navy"}), ("The only change is telling SPSS what 0 means. Check: Analyze › Descriptive Statistics › Descriptives › Insulin.", {"color": "body"})], "tubes_0", 0.35, 0.45)

# 5 step 2 count
clicks(2, "Count", "How many insulin values are missing?", [
    ("Open Frequencies", "Analyze › Descriptive Statistics › Frequencies."),
    ("Move Insulin", "Select Insulin and click the arrow to move it to Variable(s)."),
    ("Untick Display frequency tables", "We only want the summary, not a long list of values."),
    ("Click OK and read the first table", "In the Statistics table, look at the row N › Missing.")],
    "tubes_4", ("Insulin · missing", "374", "of 768 women.\nAlmost half the file."), 0.45, 0.6)

# 6 complete rows
clicks(2, "Count", "How many women have every value?", [
    ("Open Descriptives", "Analyze › Descriptive Statistics › Descriptives."),
    ("Move the five columns", "Glucose, BloodPressure, SkinThickness, Insulin, BMI › arrow › Variable(s)."),
    ("Click OK", "One table appears in the Output window."),
    ("Read the last row", "Valid N (listwise) = women with no gap in any of the five.")],
    "lab_0", ("Complete rows", "392", "of 768 women have all five values."), 0.55, 0.45)

# 7 random or not
s = d.new(); header(s, "Step 3 of 5", "Who", "Is the gap random, or is there a reason?")
photo(s, MX, TOP, 560, 464, "pressure_6", 0.5, 0.5)
card(s, MX + 584, TOP, 680, 222)
s.text(MX + 616, TOP + 28, 620, 44, "By chance", size=32, weight=700, color="navy")
s.text(MX + 616, TOP + 80, 620, 60, "The gap has nothing to do with the woman.", size=21, lh=1.45)
s.text(MX + 616, TOP + 140, 620, 60, "Example: a blood sample was lost in the lab.", size=18, color="body", lh=1.45)
s.rect(MX + 584, TOP + 242, 680, 222, fill="navy", r=18)
s.text(MX + 616, TOP + 270, 620, 44, "For a reason", size=32, weight=700, color="yellow")
s.text(MX + 616, TOP + 322, 620, 60, "Some women are missing more often than others.", size=21, color="card", lh=1.45)
s.text(MX + 616, TOP + 382, 620, 60, "Example: older women were tested less often.", size=18, color="soft", lh=1.45)

# 8 marker column
clicks(3, "Who", "Make a column that marks the gaps", [
    ("Open Compute Variable", "Transform › Compute Variable."),
    ("Name the new column", "In Target Variable, type ins_miss."),
    ("Write the formula", "In Numeric Expression, type MISSING(Insulin)."),
    ("Click OK", "A new column appears at the end of Data View.")],
    "laptop_5", ("What you get", None, "ins_miss = 1 → insulin is missing\nins_miss = 0 → insulin is there\n\nNow we can compare the two groups."), 0.5, 0.55)

# 9 t test
clicks(3, "Who", "Compare the age of the two groups", [
    ("Open the T test", "Analyze › Compare Means › Independent-Samples T Test."),
    ("Choose the columns", "Age › Test Variable(s). ins_miss › Grouping Variable."),
    ("Define Groups", "Group 1 = 1, Group 2 = 0, then Continue."),
    ("Click OK and read Group Statistics", "Look at the Mean column: average age in each group.")],
    "laptop_3", ("What to look for", None, "Ages close together: the gap may be by chance.\n\nAges far apart: the gap follows a pattern."), 0.5, 0.5)

# 10 result older
change("Step 3 of 5", "Who · the result", "Women with no insulin value are older", "35.8", "30.8", "mean age · insulin missing (374 women)", "mean age · insulin recorded (394 women)",
       [("A five-year difference, p < .001. ", {"weight": 700, "color": "navy"}), ("The gaps are not by chance. If we ignore them, our results describe a younger group than the real one.", {"color": "body"})], "pressure_3", 0.5, 0.5, sep="vs")

# 11 delete
change("Step 4 of 5", "Decide · option 1", "Option 1: delete every row with a gap", "768", "392", "women in the file · mean age 33.2", "women left · mean age 30.9",
       [("SPSS does this on its own. ", {"weight": 700, "color": "navy"}), ("Most procedures quietly drop any woman with a gap in the columns you use. Always check the n in your output.", {"color": "body"})], "eraser_0", 0.45, 0.5)

# 12 mean fill
s = d.new(); header(s, "Step 4 of 5", "Decide · option 2", "Why not fill every gap with the average?")
photo(s, MX, TOP, 560, 464, "eggs_5", 0.5, 0.5)
card(s, MX + 584, TOP, 680, 222)
label(s, MX + 616, TOP + 30, 600, "Spread of insulin (SD)")
s.text(MX + 616, TOP + 64, 620, 100, [("118.8", {"color": "muted"}), ("  →  ", {"color": "navy"}), ("85.0", {"color": "navy"})], size=72, weight=700, lh=1, valign="middle")
s.text(MX + 616, TOP + 170, 620, 32, "after filling 374 gaps with the same value, 155.5", size=19, color="body", valign="middle")
s.rect(MX + 584, TOP + 242, 680, 222, fill="navy", r=18)
s.text(MX + 616, TOP + 262, 620, 186, [("374 identical values, like eggs in a box.\n", {"weight": 700, "color": "card"}),
       ("The data looks calmer than it is, and the link with glucose drops from 0.58 to 0.42. Avoid it. With many gaps linked to age, like ours: report them, and ask about multiple imputation.", {"color": "soft"})], size=19, lh=1.5, valign="middle")

# 13 report
s = d.new(); header(s, "Step 5 of 5", "Report", "Write it in four sentences")
photo(s, MX, TOP, 400, 464, "notebook_2", 0.45, 0.5)
card(s, MX + 424, TOP, 840, 464)
label(s, MX + 456, TOP + 30, 700, "Example, with our numbers")
s.rect(MX + 456, TOP + 66, 6, 250, fill="yellow", r=3)
s.text(MX + 484, TOP + 62, 740, 260, "“Zero values for glucose, blood pressure, skinfold, insulin and BMI were treated as missing (652 values). Insulin was missing for 374 of 768 participants (48.7%). Participants with missing insulin were older (35.8 vs 30.8 years, p < .001). Complete data on all five variables were available for 392 participants (51.0%).”", size=19, lh=1.6)
T = ["1  How you found the gaps", "2  How much was missing", "3  What the gaps were linked to", "4  How many women you analysed"]
for i, t in enumerate(T):
    x = MX + 456 + (i % 2) * 392; y = TOP + 342 + (i // 2) * 56
    s.rect(x, y, 380, 46, fill="tag", r=12); s.text(x + 18, y, 350, 46, t, size=16, weight=600, color="navy", valign="middle")

# 14 Claude check
s = d.new(); header(s, "Check", "Ask Claude, then check in SPSS", "Claude explains the clicks. SPSS gives the number.")
photo(s, MX, TOP, 400, 464, "magnify_5", 0.5, 0.5)
card(s, MX + 424, TOP, 840, 464)
label(s, MX + 456, TOP + 30, 700, "Copy this request")
s.rect(MX + 456, TOP + 66, 6, 190, fill="yellow", r=3)
s.text(MX + 484, TOP + 62, 740, 200, "“I am a beginner in SPSS. In diabetes_data.sav, 0 in Insulin means not measured. Give me numbered steps from the menus, no Syntax, to count the missing insulin values. Tell me where to click and what I should see in the output.”", size=19, lh=1.6)
label(s, MX + 456, TOP + 290, 700, "Then check in SPSS")
for i, (a, b) in enumerate([("374", "missing insulin values"), ("392", "complete rows")]):
    x = MX + 456 + i * 392
    s.rect(x, TOP + 326, 380, 108, fill="cream", r=14)
    s.text(x + 22, TOP + 326, 120, 108, a, size=40, weight=700, color="navy", valign="middle")
    s.text(x + 140, TOP + 326, 220, 108, b, size=18, color="ink", valign="middle", lh=1.35)

# 15 your turn + recap
s = d.new(); header(s, "Your turn", "Practice", "Repeat the five steps on your own")
card(s, MX, TOP, 820, 464)
T = [("Find · ", "Define 0 as missing", "Variable View › Missing"),
     ("Count · ", "Write down the missing values and the complete rows", "Frequencies · Descriptives"),
     ("Who · ", "Make ins_miss and compare the age of the two groups", "Compute Variable · T Test"),
     ("Decide · ", "Write the n before and after deleting incomplete rows", "768 → ?"),
     ("Report · ", "Write the four-sentence paragraph", "Use the example as a model")]
for i, (a, b, c_) in enumerate(T):
    y = TOP + 28 + i * 86
    badge(s, MX + 32, y + 4, i + 1, d=32, size=14)
    s.text(MX + 84, y, 700, 34, [(a, {"weight": 700, "color": "navy"}), (b, {"weight": 600})], size=18, valign="middle")
    s.text(MX + 84, y + 34, 700, 30, c_, size=15, color="body")
s.rect(MX + 844, TOP, 420, 464, fill="navy", r=18)
photo(s, MX + 844, TOP, 420, 200, "lab_2", 0.6, 0.45)
label(s, MX + 876, TOP + 222, 360, "You are done when you have", color="yellow")
s.text(MX + 876, TOP + 254, 356, 110, "One small table of the gaps, and one paragraph for your Methods.", size=19, color="card", lh=1.5)
s.text(MX + 876, TOP + 384, 356, 60, [("Next · ", {"weight": 700, "color": "yellow"}), ("Outliers", {"weight": 700, "color": "card"})], size=20, valign="middle")

for sl in d.S[1:]: credit_line(sl)
d.build("Missing_Values_Focused", "Part 02 · Missing Values · Focused")
