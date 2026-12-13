"""Missing Values, focused edition: one storyline (the insulin zeros), 15 slides, real photos (Wikimedia Commons)."""
import json, os
from PIL import Image
from kit import *
import spss_slides as SP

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


def vbars(s, x, y, w, h, data, hot=(), labels=None, unit="", stack=None, title=None, note=None, maxv=None):
    """native vertical bars: data=[(label, value)]; hot = indices drawn in rust; stack={i: (base, top)} splits a bar"""
    if title: label(s, x, y, w, title); y += 40; h -= 40
    foot = 54 if note else 0
    ph = h - 34 - foot - 30            # plot height (value labels above, axis labels below)
    base = y + 30 + ph
    maxv = maxv or max(v for _, v in data)
    n = len(data); slot = w / n; bw = min(64, slot * 0.62)
    s.rect(x, base, w, 2, fill="line")
    for i, (lab, v) in enumerate(data):
        cx = x + i * slot + slot / 2; bx = int(cx - bw / 2)
        if stack and i in stack:
            b, t = stack[i]
            hb = int(ph * b / maxv); ht = int(ph * t / maxv)
            s.rect(bx, base - hb, int(bw), hb, fill="navy", r=4)
            s.rect(bx, base - hb - ht - 2, int(bw), ht, fill="rust", r=4)
            top = base - hb - ht - 2
        else:
            hh = max(4, int(ph * v / maxv)); top = base - hh
            s.rect(bx, top, int(bw), hh, fill="rust" if i in hot else "navy", r=4)
        show = labels is None or i in labels
        if show:
            s.text(int(cx - slot / 2), top - 30, int(slot), 26, f"{v:g}{unit}", size=16, weight=700, color="ink", align="center", valign="middle")
        s.text(int(cx - slot / 2), base + 8, int(slot), 24, lab, size=14, color="body", align="center", valign="middle")
    if note: s.text(x, base + 40, w, foot, note, size=14, color="muted", lh=1.4)

# 1 cover
def cover_photo(s, x, y, w, h):
    photo(s, x, y, w, h, "lab_2", 0.55, 0.45, r=22)
cover(d, "Step by step · Data Cleaning", "Missing\nValues", "Find the gaps in SPSS, count them, and decide what to do. One click at a time.",
      sublabel="Data Cleaning · Missing values", panel=cover_photo)
c = d.S[-1]; c.text(812, 552, 540, 20, c.credit, size=11, color="muted", align="right", valign="middle"); c.credit = None
c.notes = "Focused edition: one storyline from start to end, the insulin zeros. Same file: Pima Indians Diabetes Database, 768 women. Try every SPSS path once on your own SPSS before the session."

# 2 the problem: what it looks like in the file
s = d.new(); header(s, "Start here", "The problem", "374 women have an insulin value of 0")
photo(s, MX, TOP, 400, 464, "tubes_2", 0.5, 0.55)
X = MX + 424
card(s, X, TOP, 840, 274)
label(s, X + 28, TOP + 24, 700, "The first five rows of diabetes_data.sav")
rows = [["1", "148", "72", "35", "0", "33.6"], ["2", "85", "66", "29", "0", "26.6"], ["3", "183", "64", "0", "0", "23.3"], ["4", "89", "66", "23", "94", "28.1"], ["5", "137", "40", "35", "168", "43.1"]]
table(s, X + 28, TOP + 56, [("Case", 100), ("Glucose", 140), ("BP", 110), ("Skinfold", 140), ("Insulin", 140), ("BMI", 154)],
      [[(v, {"color": "rust", "bold": True}) if (v == "0") else v for v in r] for r in rows], rh=30, size=15)
s.rect(X, TOP + 294, 840, 170, fill="navy", r=18)
s.text(X + 32, TOP + 312, 776, 134, [("374 of 768", {"weight": 700, "color": "yellow"}), (" women show 0 in Insulin. Nobody has an insulin level of 0: ", {"color": "card"}),
       ("here, 0 means “not measured”. SPSS does not know that, and uses every 0 as a real number.", {"color": "soft"})], size=21, lh=1.55, valign="middle")

# 3 step 1 clicks
clicks(1, "Find", "Tell SPSS that 0 means missing", [
    ("Open Variable View", "Open diabetes_data.sav, then click the Variable View tab at the bottom left."),
    ("Click the Missing cell of Insulin", "In the Insulin row, click the cell under Missing, then the small … button."),
    ("Choose Discrete missing values", "Type 0 in the first box, then click OK. The cell now shows 0."),
    ("Do the same for four more columns", "Right-click the cell › Copy. Select the Missing cells of Glucose, BloodPressure, SkinThickness and BMI › right-click › Paste."),
    ("Check", "All five rows show 0 in the Missing column.")],
    "lab_7", ("Why it matters", None, "Before: SPSS counts every 0 as a real value.\nAfter: SPSS skips them.\nAlready shows 0? This step is done."), 0.5, 0.45)
SP.find(d)

# 4 result: chart of the values, then the two means
s = d.new(); header(s, "Step 1 of 5", "Find · the result", "One setting changes the result")
card(s, MX, TOP, 740, 464)
vbars(s, MX + 32, TOP + 28, 676, 420, [("0", 374), ("1–49", 37), ("50–99", 107), ("100–149", 95), ("150–199", 66), ("200–249", 32), ("250–299", 19), ("300+", 38)],
      hot=(0,), title="Insulin values of 768 women · number of women", note="374 women sit at exactly 0. Those zeros pull the average down.")
X = MX + 764; Wd = CW - 764
card(s, X, TOP, Wd, 270)
label(s, X + 28, TOP + 26, Wd - 56, "Mean insulin")
s.text(X + 28, TOP + 60, Wd - 56, 64, [("79.8", {"color": "muted"})], size=56, weight=700, valign="middle")
s.text(X + 28, TOP + 122, Wd - 56, 24, "zeros counted as real values", size=15, color="body")
s.text(X + 28, TOP + 158, Wd - 56, 64, "155.5", size=56, weight=700, color="navy", valign="middle")
s.text(X + 28, TOP + 220, Wd - 56, 24, "zeros set as missing (n = 394)", size=15, color="navy", weight=600)
callout(s, X, TOP + 294, Wd, 170, [("Same file, same 768 women. ", {"weight": 700, "color": "navy"}), ("Check: Analyze › Descriptive Statistics › Descriptives › Insulin.", {"color": "body"})], size=18)

# 5 step 2 count
clicks(2, "Count", "How many insulin values are missing?", [
    ("Open Frequencies", "Analyze › Descriptive Statistics › Frequencies."),
    ("Move Insulin", "Select Insulin and click the arrow to move it to Variable(s)."),
    ("Untick Display frequency tables", "We only want the summary, not a long list of values."),
    ("Click OK and read the first table", "In the Statistics table, look at the row N › Missing.")],
    "tubes_4", ("Insulin · missing", "374", "of 768 women.\nAlmost half the file."), 0.45, 0.6)
SP.freq(d)

# 6 complete rows
clicks(2, "Count", "How many women have every value?", [
    ("Open Descriptives", "Analyze › Descriptive Statistics › Descriptives."),
    ("Move the five columns", "Glucose, BloodPressure, SkinThickness, Insulin, BMI › arrow › Variable(s)."),
    ("Click OK", "One table appears in the Output window."),
    ("Read the last row", "Valid N (listwise) = women with no gap in any of the five.")],
    "lab_0", ("Complete rows", "392", "of 768 women have all five values."), 0.55, 0.45)
SP.desc(d)

# 6b count result: where the gaps are
s = d.new(); header(s, "Step 2 of 5", "Count · the result", "Where are the gaps?")
card(s, MX, TOP, 760, 464)
label(s, MX + 32, TOP + 28, 700, "Missing values per column · number of women")
hbars(s, MX + 32, TOP + 80, 700, [("Insulin", 374), ("SkinThickness", 227), ("BloodPressure", 35), ("BMI", 11), ("Glucose", 5)], 374, label_w=190, gap=70, hot=lambda v: v == 374, fmt=lambda v: f"{v}")
s.text(MX + 32, TOP + 424, 700, 24, "Insulin and skinfold hold most of the gaps.", size=15, color="muted")
X = MX + 784; Wd = CW - 784
card(s, X, TOP, Wd, 464)
label(s, X + 28, TOP + 28, Wd - 56, "Rows with every value")
bw_ = Wd - 56; c1 = int(bw_ * 392 / 768)
s.rect(X + 28, TOP + 76, c1, 56, fill="navy", r=4); s.rect(X + 28 + c1 + 2, TOP + 76, bw_ - c1 - 2, 56, fill="rust", r=4)
s.text(X + 28, TOP + 144, c1, 56, [("392\n", {"weight": 700, "color": "navy"}), ("complete", {"color": "body"})], size=18, lh=1.3)
s.text(X + 30 + c1, TOP + 144, bw_ - c1 - 2, 56, [("376\n", {"weight": 700, "color": "rust"}), ("at least one gap", {"color": "body"})], size=18, lh=1.3, align="right")
s.rect(X + 28, TOP + 236, Wd - 56, 1, fill="line")
s.text(X + 28, TOP + 256, Wd - 56, 180, [("Almost half the women have a gap somewhere. ", {"weight": 700, "color": "navy"}), ("Any test that uses all five columns can only use 392 of them.", {"color": "body"})], size=19, lh=1.55)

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
SP.compute(d)

# 9 t test
clicks(3, "Who", "Compare the age of the two groups", [
    ("Open the T test", "Analyze › Compare Means › Independent-Samples T Test."),
    ("Choose the columns", "Age › Test Variable(s). ins_miss › Grouping Variable."),
    ("Define Groups", "Group 1 = 1, Group 2 = 0, then Continue."),
    ("Click OK and read Sig. (2-tailed)", "Group Statistics shows the mean age of each group. Sig. tells you if the gap is random.")],
    "laptop_3", ("How to read Sig.", None, "p ≥ .05 → no link with age.\nThe gap looks random.\n\np < .05 → the gap is linked to age.\nIt is not random."), 0.5, 0.5)
SP.ttest(d)

# 10 result older: who is missing, by age group
s = d.new(); header(s, "Step 3 of 5", "Who · the result", "Women with no insulin value are older")
card(s, MX, TOP, 740, 464)
vbars(s, MX + 32, TOP + 28, 676, 420, [("21–25", 37.5), ("26–30", 44.7), ("31–40", 52.9), ("41–50", 62.8), ("51+", 65.4)], unit="%", maxv=70,
      title="Insulin missing, by age group · % of women", note="The older the group, the more often insulin is missing.")
X = MX + 764; Wd = CW - 764
card(s, X, TOP, Wd, 270)
label(s, X + 28, TOP + 26, Wd - 56, "Mean age")
s.text(X + 28, TOP + 60, Wd - 56, 64, "35.8", size=56, weight=700, color="rust", valign="middle")
s.text(X + 28, TOP + 122, Wd - 56, 24, "insulin missing (374 women)", size=15, color="body")
s.text(X + 28, TOP + 158, Wd - 56, 64, "30.8", size=56, weight=700, color="navy", valign="middle")
s.text(X + 28, TOP + 220, Wd - 56, 24, "insulin recorded (394 women)", size=15, color="navy", weight=600)
callout(s, X, TOP + 294, Wd, 170, [("p < .001: linked to age. ", {"weight": 700, "color": "navy"}), ("So the insulin gaps are not random. Keep this answer for Step 4.", {"color": "body"})], size=18)

# 11 the decision: two questions -> three choices
s = d.new(); header(s, "Step 4 of 5", "Decide · the rule", "Two questions tell you what to do")
BW, GAP, RH = 340, 122, 214
xs = [MX, MX + BW + GAP, MX + 2 * (BW + GAP)]
for i, (q, how) in enumerate([("Is less than 5% of the column missing?", "Missing ÷ 768 × 100.\nInsulin: 374 ÷ 768 = 48.7%."),
                              ("Is the gap random, with no link?", "Use the T test from Step 3.\np ≥ .05 means no link with age.")]):
    card(s, xs[i], TOP, BW, RH)
    label(s, xs[i] + 26, TOP + 24, BW - 52, f"Question {i + 1}")
    s.text(xs[i] + 26, TOP + 54, BW - 52, 74, q, size=21, weight=700, color="ink", lh=1.3)
    s.text(xs[i] + 26, TOP + 134, BW - 52, 70, how, size=16, color="body", lh=1.45)
    # yes arrow to the right
    s.rect(xs[i] + BW + 14, TOP + RH // 2 - 1, GAP - 28, 3, fill="navy")
    s.text(xs[i] + BW + 4, TOP + RH // 2 - 22, GAP - 8, 40, "›", size=40, color="navy", align="right", valign="middle")
    s.text(xs[i] + BW, TOP + RH // 2 - 40, GAP, 26, "Yes", size=16, weight=700, color="navy", align="center", valign="middle")
    # no arrow down
    s.rect(xs[i] + BW // 2 - 1, TOP + RH + 8, 3, 34, fill="navy")
    s.text(xs[i] + BW // 2 + 14, TOP + RH + 8, 120, 34, "No", size=16, weight=700, color="navy", valign="middle")
# outcome: delete rows / mean fill
x3 = xs[2]
s.rect(x3, TOP, BW, RH, fill="cream", r=18)
s.text(x3 + 26, TOP + 22, BW - 52, 36, "Delete rows", size=24, weight=700, color="navy", valign="middle")
s.text(x3 + 26, TOP + 60, BW - 52, 50, "For tests and models. SPSS does it by default.", size=16, color="ink", lh=1.4)
s.rect(x3 + 26, TOP + 116, BW - 52, 1.5, fill="line")
s.text(x3 + 26, TOP + 126, BW - 52, 32, "Mean fill", size=20, weight=700, color="rust", valign="middle")
s.text(x3 + 26, TOP + 158, BW - 52, 50, "Only to describe the sample. Never for tests.", size=16, color="ink", lh=1.4)
# outcome: multiple imputation
y2 = TOP + RH + 50; h2 = 464 - RH - 50
s.rect(MX, y2, CW - BW - GAP, h2, fill="navy", r=18)
s.text(MX + 32, y2 + 24, 700, 40, "Multiple imputation", size=28, weight=700, color="yellow", valign="middle")
s.text(MX + 32, y2 + 72, CW - BW - GAP - 64, 120, "SPSS fills each gap several times, using the other columns, then combines the results. Use it when you need this column in your analysis. If you don't need it, leave the column out.", size=18, color="card", lh=1.5)
card(s, x3, y2, BW, h2)
s.text(x3 + 26, y2, BW - 52, h2, [("5% ", {"weight": 700, "color": "navy"}), ("is a common rule of thumb, not a law. Your supervisor or journal may use another cut-off.", {"color": "body"})], size=16, lh=1.5, valign="middle")

# 12 three choices side by side
s = d.new(); header(s, "Step 4 of 5", "Decide · the three choices", "What each choice does, and what it costs")
CWd = (CW - 48) // 3
cols_ = [("Delete rows", "navy", "card",
          [("Use it when", "Under 5% missing, and no link"), ("What it does", "Leaves out every woman with a gap in the columns you test"),
           ("In SPSS", "Nothing to click. Most procedures do it on their own"), ("The cost", "Smaller n. If the gap is linked, the group left is different")]),
         ("Mean fill", "rust", "card",
          [("Use it when", "Under 5%, no link, and only to describe the sample"), ("What it does", "Puts the column average in every gap"),
           ("In SPSS", "Transform › Replace Missing Values › Series mean"), ("The cost", "Shrinks the SD and weakens correlations")]),
         ("Multiple imputation", "navy", "card",
          [("Use it when", "5% or more, or the gap is linked to another column"), ("What it does", "Estimates each gap several times from the other columns, then pools"),
           ("In SPSS", "Analyze › Multiple Imputation › Impute Missing Data Values"), ("The cost", "More steps. Needs the Missing Values module")])]
for i, (t, band, _, rows_) in enumerate(cols_):
    x = MX + i * (CWd + 24)
    card(s, x, TOP, CWd, 464)
    s.rect(x, TOP, CWd, 62, fill=band, r=18); s.rect(x, TOP + 44, CWd, 18, fill=band)
    s.text(x + 24, TOP, CWd - 48, 62, t, size=22, weight=700, color="card", valign="middle")
    for j, (k, v) in enumerate(rows_):
        y = TOP + 80 + j * 96
        label(s, x + 24, y, CWd - 48, k, color=band if band != "navy" else "navy")
        s.text(x + 24, y + 26, CWd - 48, 64, v, size=17, weight=600 if j == 0 else 400, color="ink" if j == 0 else "body", lh=1.4)

# 12b mean fill vs multiple imputation: one guess or five
s = d.new(); header(s, "Step 4 of 5", "Decide · two different fills", "Mean fill guesses once. Multiple imputation guesses five times.", tsize=38)
RB = {"bold": True, "color": "rust"}; NB = {"bold": True, "color": "navy"}
LW = 400
card(s, MX, TOP, LW, 340)
s.rect(MX, TOP, LW, 62, fill="rust", r=18); s.rect(MX, TOP + 44, LW, 18, fill="rust")
s.text(MX + 24, TOP, LW - 48, 62, "Mean fill", size=22, weight=700, color="card", valign="middle")
table(s, MX + 24, TOP + 82, [("Woman", 120), ("Glucose", 112), ("Insulin", 120)],
      [["Row 526", "87", ("155.5", RB)], ["Row 8", "115", ("155.5", RB)], ["Row 623", "183", ("155.5", RB)]], rh=40, size=16, head_fill="rust")
s.text(MX + 24, TOP + 264, LW - 48, 64, "The same number for every woman. Her glucose and age are ignored. One file.", size=16, color="body", lh=1.4)
RX = MX + LW + 24; RW = CW - LW - 24
card(s, RX, TOP, RW, 340)
s.rect(RX, TOP, RW, 62, fill="navy", r=18); s.rect(RX, TOP + 44, RW, 18, fill="navy")
s.text(RX + 24, TOP, RW - 48, 62, "Multiple imputation", size=22, weight=700, color="card", valign="middle")
table(s, RX + 24, TOP + 82, [("Woman", 118), ("Glucose", 104), ("Age", 72), ("1", 100), ("2", 100), ("3", 100), ("4", 100), ("5", 98)],
      [["Row 526", "87", "21", ("88", NB), ("60", NB), ("115", NB), ("66", NB), ("55", NB)],
       ["Row 8", "115", "29", ("120", NB), ("96", NB), ("120", NB), ("63", NB), ("92", NB)],
       ["Row 623", "183", "45", ("304", NB), ("200", NB), ("200", NB), ("185", NB), ("277", NB)]], rh=40, size=16)
s.text(RX + 24, TOP + 264, RW - 48, 64, "Five filled files. Each value comes from her glucose, BMI and age, with some random spread. Higher glucose, higher insulin.", size=16, color="body", lh=1.4)
# bottom strip: when to use each
BH = 108; BY = TOP + 356
s.rect(MX, BY, LW, BH, fill="cream", r=18)
s.text(MX + 24, BY, LW - 48, BH, [("Use it ", {"weight": 700, "color": "rust"}), ("for a few random gaps, and only to describe the sample.", {"color": "ink"})], size=17, lh=1.4, valign="middle")
s.rect(RX, BY, RW, BH, fill="navy", r=18)
s.text(RX + 24, BY + 8, RW - 48, 62, [("Use it ", {"weight": 700, "color": "yellow"}), ("when many values are missing or the gap is linked to another column, and you test with it. SPSS then pools the five results into one.", {"color": "card"})], size=17, lh=1.4, valign="middle")
s.text(RX + 24, BY + 72, RW - 48, 28, "Illustration: five draws computed in Python on this file. SPSS will give other values, because the draws are random.", size=12, color="soft", valign="middle")
s.notes = ("Mean fill puts one value, the column average 155.5, in every gap. Multiple imputation makes five filled copies of the file; "
           "each gap gets a different plausible value predicted from the woman's other columns. The test runs on each copy and SPSS pools them. "
           "Values shown: predictive mean matching in Python, seed 1, predictors Glucose, BMI and Age. Illustration only.")

SP.mean_fill(d)
SP.mi(d)

# 13 apply it to our file
s = d.new(); header(s, "Step 4 of 5", "Decide · our file", "Apply the two questions to each column")
NV = {"bold": True, "color": "navy"}
table(s, MX, TOP, [("Column", 250), ("Missing", 170), ("% of 768", 190), ("Linked to age?", 330), ("Decision", 324)],
      [["Glucose", "5", "0.7%", "No  (p = .38)", "Delete rows"],
       ["BMI", "11", "1.4%", "No  (p = .43)", "Delete rows"],
       ["BloodPressure", "35", "4.6%", "No  (p = .19)", "Delete rows"],
       ["SkinThickness", "227", ("29.6%", NV), ("Yes, older  (p < .001)", NV), ("Multiple imputation", NV)],
       ["Insulin", "374", ("48.7%", NV), ("Yes, older  (p < .001)", NV), ("Multiple imputation", NV)]], rh=50, size=17)
callout(s, MX, TOP + 354, CW, 110, [("Deleting rows for the three small columns costs 44 women (768 → 724). ", {"weight": 700, "color": "navy"}),
        ("Do it for all five columns and only 392 are left. BloodPressure sits close to 5%, so check it with your supervisor.", {"color": "body"})], size=18)

SP.select_if(d)
SP.age_change(d)

# 14 why not delete for insulin: before / after table
s = d.new(); header(s, "Step 4 of 5", "Decide · why not delete?", "Deleting the gaps changes who is left")
photo(s, MX, TOP, 400, 464, "eraser_0", 0.45, 0.5)
X = MX + 424
card(s, X, TOP, 840, 274)
label(s, X + 28, TOP + 24, 700, "The file before and after deleting every row with a gap")
table(s, X + 28, TOP + 58, [("", 300), ("Before", 240), ("After deleting", 244)],
      [["Women", "768", ("392", {"bold": True, "color": "rust"})], ["Mean age", "33.2", ("30.9", {"bold": True, "color": "rust"})], ["Have diabetes", "34.9%", ("33.2%", {"bold": True, "color": "rust"})]], rh=44, size=17)
callout(s, X, TOP + 294, 840, 170, [("The gap is linked to age, so deleting is not neutral. ", {"weight": 700, "color": "navy"}), ("Half the file goes, and the group left is younger. SPSS does this quietly, so always check the n in your output.", {"color": "body"})], size=19)

# 15 why not mean fill for insulin: the spike
s = d.new(); header(s, "Step 4 of 5", "Decide · why not mean fill insulin?", "The average makes a fake peak")
card(s, MX, TOP, 740, 464)
vbars(s, MX + 32, TOP + 28, 676, 420, [("1–49", 37), ("50–99", 107), ("100–149", 95), ("150–199", 440), ("200–249", 32), ("250–299", 19), ("300+", 38)],
      stack={3: (66, 374)}, labels=(3,), title="Insulin after filling 374 gaps with 155.5 · number of women", note="Rust: 374 women given the same value, 155.5. One bar towers over the rest.")
X = MX + 764; Wd = CW - 764
card(s, X, TOP, Wd, 190)
photo(s, X, TOP, 150, 190, "eggs_5", 0.5, 0.5)
label(s, X + 174, TOP + 26, Wd - 200, "Spread of insulin (SD)")
s.text(X + 174, TOP + 60, Wd - 200, 60, [("118.8", {"color": "muted"}), (" → ", {"color": "navy"}), ("85.0", {"color": "navy"})], size=40, weight=700, valign="middle")
s.text(X + 174, TOP + 124, Wd - 200, 50, "374 identical values, like eggs in a box", size=15, color="body", lh=1.35)
s.rect(X, TOP + 214, Wd, 250, fill="navy", r=18)
s.text(X + 28, TOP + 236, Wd - 56, 206, [("A small harm for 5 gaps. A big one for 374.\n", {"weight": 700, "color": "card"}),
       ("The SD shrinks and the link with glucose drops from 0.58 to 0.42. That is why insulin needs multiple imputation.", {"color": "soft"})], size=19, lh=1.5, valign="middle")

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
     ("Decide · ", "Fill the decision table for the five columns", "% missing · linked to age?"),
     ("Report · ", "Write the four-sentence paragraph", "Use the example as a model")]
for i, (a, b, c_) in enumerate(T):
    y = TOP + 28 + i * 86
    badge(s, MX + 32, y + 4, i + 1, d=32, size=14)
    s.text(MX + 84, y, 700, 34, [(a, {"weight": 700, "color": "navy"}), (b, {"weight": 600})], size=18, valign="middle")
    s.text(MX + 84, y + 34, 700, 30, c_, size=15, color="body")
s.rect(MX + 844, TOP, 420, 464, fill="navy", r=18)
photo(s, MX + 844, TOP, 420, 140, "lab_2", 0.6, 0.45)
label(s, MX + 876, TOP + 160, 360, "You are done when you have", color="yellow")
s.text(MX + 876, TOP + 186, 356, 60, "One small table of the gaps, and one paragraph for your Methods.", size=16, color="card", lh=1.45)
s.rect(MX + 876, TOP + 262, 356, 1, fill="card")
label(s, MX + 876, TOP + 278, 360, "Next lesson", color="yellow")
s.text(MX + 876, TOP + 300, 356, 44, "Outliers", size=32, weight=700, color="card", valign="middle")
s.text(MX + 876, TOP + 350, 356, 100, [("Insulin goes up to 846, and 24 women sit above 361. ", {"weight": 700}),
       ("Delete them or keep them? You will decide with a Boxplot in Explore.", {})], size=15, color="card", lh=1.45)

# 28 contact: work with me
CT = '/tmp/claude-0/work/pro/contact/'
s = d.new(); header(s, "Contact", "Let's work together", "Need help with your data?")
card(s, MX, TOP, 1264, 464)
# photo, no frame: a soft cream circle behind the round photo
s.circle(MX + 46, TOP + 34, 260, fill="cream")
s.img(MX + 56, TOP + 44, 240, 240, "file://" + CT + "me_round.png", fit="cover"); s.items[-1]["localsrc"] = CT + "me_round.png"
s.text(MX + 6, TOP + 314, 340, 40, "Maryam Alburai", size=28, weight=700, color="navy", align="center", valign="middle")
s.text(MX + 6, TOP + 356, 340, 28, "Senior Data Analyst", size=17, color="body", align="center", valign="middle")
s.rect(MX + 376, TOP + 44, 1, 376, fill="line")
# what I help with, kept general
s.text(MX + 416, TOP + 40, 480, 30, "Happy to help you with", size=20, weight=700, color="ink", valign="middle")
SV = [("Statistical analysis for your research", "From choosing the test to reading the result"),
      ("Data cleaning and preparation", "Missing values, outliers, coding"),
      ("Writing up your results", "Clear tables and plain interpretation")]
for i, (a_, b_) in enumerate(SV):
    y = TOP + 88 + i * 66
    s.circle(MX + 418, y + 9, 14, fill="yellow")
    s.text(MX + 446, y, 450, 28, a_, size=19, weight=700, valign="middle")
    s.text(MX + 446, y + 28, 450, 26, b_, size=15, color="body", valign="middle")
CR = [("WhatsApp", "+968 7698 4791"), ("LinkedIn", "linkedin.com/in/maryamalburai")]
for i, (a_, b_) in enumerate(CR):
    y = TOP + 300 + i * 58
    s.rect(MX + 416, y, 480, 46, fill="bg", r=23)
    s.text(MX + 440, y, 110, 46, a_, size=14, weight=700, color="muted", valign="middle", upper=True, spacing=1)
    s.text(MX + 556, y, 330, 46, b_, size=18, weight=700, color="navy", valign="middle", ltr=True)
# QR on a soft cream panel
s.rect(MX + 936, TOP + 34, 296, 396, fill="cream", r=20)
s.rect(MX + 980, TOP + 62, 208, 208, fill="card", r=14)
s.img(MX + 988, TOP + 70, 192, 192, "file://" + CT + "wa_qr.png", fit="contain"); s.items[-1]["localsrc"] = CT + "wa_qr.png"
s.text(MX + 956, TOP + 288, 256, 56, "Scan to message me\non WhatsApp", size=16, color="ink", align="center", valign="middle", lh=1.4)
s.text(MX + 956, TOP + 352, 256, 34, "+968 7698 4791", size=21, weight=700, color="navy", align="center", valign="middle", ltr=True)
s.notes = "Contact slide: WhatsApp +968 7698 4791 (QR opens wa.me/96876984791), LinkedIn linkedin.com/in/maryamalburai."

for sl in d.S[1:]: credit_line(sl)
d.build("Missing_Values_Focused", "Part 02 · Missing Values · Focused")
