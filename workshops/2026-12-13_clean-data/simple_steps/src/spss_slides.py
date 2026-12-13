"""SPSS screen slides with crimson arrows, one after each 'clicks' slide."""
from spss_ui import *

X0, Y0 = MX, TOP

def base(d, n, kicker, title):
    s = d.new(); header(s, f"Step {n} of 5" if isinstance(n, int) else n, kicker, title)
    s.credit = ILLU
    return s

def output_panel(s, x, y, w, h):
    s.rect(x, y, w, h, fill="card", r=8, border="grey", bw=1.5)
    s.rect(x, y, w, 30, fill="winbar", r=8); s.rect(x, y + 22, w, 8, fill="winbar"); s.rect(x, y + 30, w, 1, fill="grey")
    s.text(x + 14, y, w - 20, 30, "Output", size=F, weight=600, color="gtext", valign="middle")

def ok_row(s, dx, y, start=130, names=("OK", "Paste", "Reset", "Cancel", "Help"), bw=74):
    for i, t in enumerate(names):
        btn(s, dx + start + i * (bw + 6), y, bw, t, default=(i == 0))
    return dx + start, y   # position of OK

# ---------------------------------------------------------------- Step 1: Find
def find(d):
    s = base(d, 1, "Find · in SPSS", "Where to click: Variable View › Missing")
    win(s, X0, Y0, 860, 464, "diabetes_data.sav [DataSet1] · IBM SPSS Statistics Data Editor")
    cols = [("", 34), ("Name", 196), ("Type", 90), ("Width", 66), ("Decimals", 84), ("Values", 86), ("Missing", 124), ("Measure", 100)]
    gx, gy, rh = X0 + 14, Y0 + 42, 26
    xx = gx
    for t, w in cols:
        s.rect(xx, gy, w, rh, fill="winbar", border="grey", bw=0.8)
        s.text(xx + 6, gy, w - 8, rh, t, size=F, weight=600, color="gtext", valign="middle"); xx += w
    names = ["CaseID", "Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "DiabetesPedigreeFunction", "Age", "Outcome"]
    dec = {"BMI": "1", "DiabetesPedigreeFunction": "3"}
    for r, nm in enumerate(names):
        y = gy + rh * (r + 1); xx = gx
        vals = [str(r + 1), nm, "Numeric", "8", dec.get(nm, "0"), "None", "None", "Scale"]
        for c, ((t, w), v) in enumerate(zip(cols, vals)):
            s.rect(xx, y, w, rh, fill="winbar" if c == 0 else "card", border="line", bw=0.8)
            s.text(xx + 6, y, w - 10, rh, v, size=F, color="ink", valign="middle", align="right" if c == 0 else "left")
            xx += w
    # the Insulin missing cell with its ... button
    mx = gx + sum(w for _, w in cols[:6]); iy = gy + rh * 6
    s.rect(mx + 92, iy + 4, 26, 18, fill="winbar", r=3, border="grey", bw=0.8)
    s.text(mx + 92, iy + 4, 26, 18, "…", size=13, weight=700, color="gtext", align="center", valign="middle")
    hot(s, mx, iy, 124, rh, pad=2)
    # bottom tabs
    ty = Y0 + 428
    s.rect(X0 + 1, ty - 4, 858, 1, fill="grey")
    s.rect(X0 + 14, ty, 110, 28, fill="winbar", border="grey", bw=0.8)
    s.text(X0 + 14, ty, 110, 28, "Data View", size=F, color="gtext", align="center", valign="middle")
    s.rect(X0 + 128, ty, 124, 28, fill="card", border="grey", bw=0.8)
    s.text(X0 + 128, ty, 124, 28, "Variable View", size=F, weight=700, color="ink", align="center", valign="middle")
    hot(s, X0 + 128, ty, 124, 28, pad=3)
    # Missing Values dialog
    dx, dy = X0 + 300, Y0 + 238
    win(s, dx, dy, 456, 180, "Missing Values")
    radio(s, dx + 16, dy + 42, "No missing values")
    radio(s, dx + 16, dy + 68, "Discrete missing values", on=True)
    field(s, dx + 42, dy + 92, 84, "0", bold=True); field(s, dx + 134, dy + 92, 84); field(s, dx + 226, dy + 92, 84)
    hot(s, dx + 12, dy + 64, 302, 56)
    btn(s, dx + 150, dy + 140, 72, "OK", default=True); btn(s, dx + 230, dy + 140, 80, "Cancel"); btn(s, dx + 318, dy + 140, 70, "Help")
    pin(s, 1, X0 + 330, ty + 14, X0 + 258, ty + 14)
    pin(s, 2, X0 + 834, iy - 40, mx + 128, iy + 6)
    pin(s, 3, X0 + 240, dy + 60, dx + 4, dy + 86)
    pin(s, 4, X0 + 240, dy + 150, dx + 144, dy + 153)
    legend(s, 1, [("Variable View", "Click the tab at the bottom left."),
                  ("Missing cell of Insulin", "Click the cell, then the small … button."),
                  ("Discrete missing values", "Choose it and type 0 in the first box."),
                  ("OK", "Copy the cell to Glucose, BloodPressure, SkinThickness and BMI.")])
    return s

# ---------------------------------------------------------------- dialog with two lists
def two_list_dialog(s, title, left, right, side, check_t, dw=540):
    dx, dy = X0, Y0 + 52
    win(s, dx, dy, dw, 412, title)
    listbox(s, dx + 16, dy + 60, 180, 216, left)
    mover(s, dx + 206, dy + 120)
    lab(s, dx + 252, dy + 38, 170, "Variable(s):")
    listbox(s, dx + 252, dy + 60, 170, 216, right, sel=tuple(range(len(right))))
    for i, t in enumerate(side): btn(s, dx + 436, dy + 60 + i * 36, 88, t)
    check(s, dx + 16, dy + 300, check_t, on=False)
    ok = ok_row(s, dx, dy + 360)
    return dx, dy, ok

# ---------------------------------------------------------------- Step 2: Frequencies
def freq(d):
    s = base(d, 2, "Count · in SPSS", "Where to click: Frequencies")
    end = menu_path(s, X0, Y0, ["Analyze", "Descriptive Statistics", "Frequencies…"])
    dx, dy, (okx, oky) = two_list_dialog(s, "Frequencies",
        ["CaseID", "Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "BMI", "DiabetesPedigree…", "Age", "Outcome"],
        ["Insulin"], ["Statistics…", "Charts…", "Format…"], "Display frequency tables")
    hot(s, dx + 206, dy + 120, 34, 28, pad=3)
    hot(s, dx + 16, dy + 300, 206, 20)
    ox, oy = X0 + 564, Y0 + 52
    output_panel(s, ox, oy, 296, 412)
    out_table(s, ox + 14, oy + 46, 268, "Statistics", [["Insulin", "", ""], ["N", "Valid", "394"], ["", "Missing", "374"]], [80, 104, 84], hl=(2, 2))
    s.text(ox + 20, oy + 300, 256, 80, [("374 ", {"weight": 700, "color": "crimson"}), ("of 768 women have no insulin value.", {})], size=16, color="ink", lh=1.4)
    pin(s, 1, end + 44, Y0 + 16, end + 6, Y0 + 16)
    pin(s, 2, dx + 223, dy + 218, dx + 223, dy + 154)
    pin(s, 3, dx + 300, dy + 310, dx + 232, dy + 310)
    pin(s, 4, dx + 66, oky + 13, okx - 6, oky + 13)
    pin(s, 5, ox + 150, oy + 240, ox + 238, oy + 168)
    legend(s, 2, [("Open the menu", "Analyze › Descriptive Statistics › Frequencies."),
                  ("Move Insulin", "Select it on the left, then click the arrow."),
                  ("Untick the tables", "Display frequency tables: off. You only need the summary."),
                  ("OK", "The Output window opens."),
                  ("Read N › Missing", "374 of 768 women.")])
    return s

# ---------------------------------------------------------------- Step 2: Descriptives
def desc(d):
    s = base(d, 2, "Count · in SPSS", "Where to click: Descriptives")
    end = menu_path(s, X0, Y0, ["Analyze", "Descriptive Statistics", "Descriptives…"])
    dx, dy, (okx, oky) = two_list_dialog(s, "Descriptives",
        ["CaseID", "Pregnancies", "DiabetesPedigree…", "Age", "Outcome"],
        ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"], ["Options…", "Style…", "Bootstrap…"], "Save standardized values as variables")
    hot(s, dx + 252, dy + 60, 170, 116, pad=3)
    ox, oy = X0 + 564, Y0 + 52
    output_panel(s, ox, oy, 296, 412)
    out_table(s, ox + 14, oy + 46, 268, "Descriptive Statistics",
              [["", "N"], ["Glucose", "763"], ["BloodPressure", "733"], ["SkinThickness", "541"], ["Insulin", "394"], ["BMI", "757"], ["Valid N (listwise)", "392"]],
              [188, 80], hl=(6, 1))
    s.text(ox + 20, oy + 330, 256, 70, [("392 ", {"weight": 700, "color": "crimson"}), ("women have all five values.", {})], size=16, color="ink", lh=1.4)
    pin(s, 1, end + 44, Y0 + 16, end + 6, Y0 + 16)
    pin(s, 2, dx + 223, dy + 218, dx + 246, dy + 170)
    pin(s, 3, dx + 66, oky + 13, okx - 6, oky + 13)
    pin(s, 4, ox + 120, oy + 300, ox + 230, oy + 285)
    legend(s, 2, [("Open the menu", "Analyze › Descriptive Statistics › Descriptives."),
                  ("Move the five columns", "Glucose, BloodPressure, SkinThickness, Insulin, BMI."),
                  ("OK", "One table appears in the Output window."),
                  ("Read Valid N (listwise)", "Women with no gap in any of the five: 392.")])
    return s

# ---------------------------------------------------------------- Step 3: Compute Variable
def compute(d):
    s = base(d, 3, "Who · in SPSS", "Where to click: Compute Variable")
    end = menu_path(s, X0, Y0, ["Transform", "Compute Variable…"])
    dx, dy = X0, Y0 + 52
    win(s, dx, dy, 560, 412, "Compute Variable")
    lab(s, dx + 16, dy + 40, 160, "Target Variable:")
    field(s, dx + 16, dy + 62, 160, "ins_miss", bold=True)
    s.text(dx + 180, dy + 62, 26, 26, "=", size=18, weight=700, color="gtext", align="center", valign="middle")
    lab(s, dx + 210, dy + 40, 300, "Numeric Expression:")
    field(s, dx + 210, dy + 62, 334, "MISSING(Insulin)", bold=True)
    hot(s, dx + 16, dy + 62, 160, 26, pad=3); hot(s, dx + 210, dy + 62, 334, 26, pad=3)
    listbox(s, dx + 16, dy + 150, 160, 190, ["CaseID", "Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "Age"])
    lab(s, dx + 210, dy + 150, 160, "Function group:")
    listbox(s, dx + 210, dy + 172, 160, 118, ["All", "Arithmetic", "Missing Values", "Statistical"], sel=(2,))
    lab(s, dx + 384, dy + 150, 170, "Functions:")
    listbox(s, dx + 384, dy + 172, 160, 118, ["Missing", "Nmiss", "Nvalid", "Sysmis", "Value"], sel=(0,))
    okx, oky = ok_row(s, dx, dy + 360, start=150)
    ox, oy = X0 + 584, Y0 + 52
    output_panel(s, ox, oy, 276, 412); s.text(ox + 14, oy, 248, 30, "Data View · first 5 rows", size=F, weight=600, color="gtext", valign="middle")
    s.rect(ox + 1, oy + 1, 274, 29, fill="winbar", r=8); s.text(ox + 14, oy, 248, 30, "Data View · first 5 rows", size=F, weight=600, color="gtext", valign="middle")
    out_table(s, ox + 14, oy + 46, 248, "New column at the end", [["Insulin", "ins_miss"], ["0", "1"], ["0", "1"], ["0", "1"], ["94", "0"], ["168", "0"]], [124, 124])
    hot(s, ox + 140, oy + 80, 120, 168, pad=2)
    s.text(ox + 18, oy + 300, 244, 90, "1 = insulin missing\n0 = insulin recorded", size=16, color="ink", lh=1.5)
    pin(s, 1, end + 44, Y0 + 16, end + 6, Y0 + 16)
    pin(s, 2, dx + 96, dy + 124, dx + 96, dy + 96)
    pin(s, 3, dx + 377, dy + 124, dx + 377, dy + 96)
    pin(s, 4, dx + 86, oky + 13, okx - 6, oky + 13)
    pin(s, 5, ox + 80, oy + 270, ox + 132, oy + 230)
    legend(s, 3, [("Open the menu", "Transform › Compute Variable."),
                  ("Target Variable", "Type the new name: ins_miss."),
                  ("Numeric Expression", "Type MISSING(Insulin), or pick it from Function group › Missing Values."),
                  ("OK", "Works only after Step 1, when 0 is set as missing."),
                  ("Check Data View", "A new column, ins_miss, at the end.")])
    return s

# ---------------------------------------------------------------- Step 3: T test
def ttest(d):
    s = base(d, 3, "Who · in SPSS", "Where to click: Independent-Samples T Test")
    end = menu_path(s, X0, Y0, ["Analyze", "Compare Means", "Independent-Samples T Test…"])
    dx, dy = X0, Y0 + 52
    win(s, dx, dy, 540, 412, "Independent-Samples T Test")
    listbox(s, dx + 16, dy + 60, 180, 280, ["CaseID", "Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "DiabetesPedigree…", "Outcome"])
    lab(s, dx + 252, dy + 38, 170, "Test Variable(s):")
    listbox(s, dx + 252, dy + 60, 170, 110, ["Age"], sel=(0,))
    mover(s, dx + 206, dy + 100); mover(s, dx + 206, dy + 226)
    lab(s, dx + 252, dy + 196, 170, "Grouping Variable:")
    field(s, dx + 252, dy + 218, 170, "ins_miss(1 0)", bold=True)
    btn(s, dx + 252, dy + 254, 170, "Define Groups…")
    for i, t in enumerate(["Options…", "Bootstrap…"]): btn(s, dx + 436, dy + 60 + i * 36, 88, t)
    hot(s, dx + 252, dy + 60, 170, 30, pad=3); hot(s, dx + 252, dy + 218, 170, 62, pad=3)
    okx, oky = ok_row(s, dx, dy + 360)
    # Define Groups sub-dialog
    gx, gy = X0 + 564, Y0 + 52
    win(s, gx, gy, 296, 134, "Define Groups")
    radio(s, gx + 16, gy + 38, "Use specified values", on=True, w=240)
    lab(s, gx + 40, gy + 64, 80, "Group 1:"); field(s, gx + 120, gy + 60, 80, "1", bold=True)
    lab(s, gx + 40, gy + 92, 80, "Group 2:"); field(s, gx + 120, gy + 88, 80, "0", bold=True)
    btn(s, gx + 208, gy + 100, 78, "Continue", default=True)
    hot(s, gx + 120, gy + 60, 80, 54, pad=3)
    # output
    ox, oy = X0 + 564, Y0 + 198
    output_panel(s, ox, oy, 296, 266)
    yy = out_table(s, ox + 12, oy + 36, 272, "Group Statistics", [["ins_miss", "N", "Mean age"], ["1", "374", "35.80"], ["0", "394", "30.81"]], [92, 80, 100], rh=24)
    out_table(s, ox + 12, yy + 6, 272, "Independent Samples Test (part)", [["", "Sig. (2-tailed)"], ["Equal variances assumed", ".000"]], [172, 100], rh=24, hl=(1, 1))
    pin(s, 1, end + 44, Y0 + 16, end + 6, Y0 + 16)
    pin(s, 2, dx + 223, dy + 72, dx + 246, dy + 76)
    pin(s, 3, dx + 223, dy + 300, dx + 246, dy + 260)
    pin(s, 4, gx + 250, gy + 60, gx + 208, gy + 74)
    pin(s, 5, ox + 110, oy + 246, ox + 200, oy + 226)
    legend(s, 3, [("Open the menu", "Analyze › Compare Means › Independent-Samples T Test."),
                  ("Age › Test Variable(s)", "The value you compare."),
                  ("ins_miss › Grouping", "Then click Define Groups…"),
                  ("Group 1 = 1, Group 2 = 0", "Continue, then OK."),
                  ("Read Sig. (2-tailed)", "SPSS shows .000. Write p < .001. In SPSS 27 and later, the column is called Two-Sided p.")])
    return s

# ---------------------------------------------------------------- Step 4: the two fills in SPSS
def fills(d):
    s = base(d, 4, "Decide · in SPSS", "Where to click: mean fill and multiple imputation")
    # left: Replace Missing Values
    s.text(X0, Y0, 418, 28, "Transform › Replace Missing Values…", size=15, weight=700, color="crimson", valign="middle")
    dx, dy = X0, Y0 + 40
    win(s, dx, dy, 418, 424, "Replace Missing Values")
    lab(s, dx + 16, dy + 42, 300, "New Variable(s):")
    listbox(s, dx + 16, dy + 64, 386, 84, ["Insulin_1=SMEAN(Insulin)"], sel=(0,))
    s.rect(dx + 16, dy + 170, 386, 150, fill="none", r=6, border="grey", bw=1)
    s.rect(dx + 26, dy + 162, 134, 16, fill="win"); lab(s, dx + 32, dy + 160, 140, "Name and Method")
    lab(s, dx + 32, dy + 196, 70, "Name:"); field(s, dx + 110, dy + 192, 200, "Insulin_1")
    lab(s, dx + 32, dy + 238, 70, "Method:"); field(s, dx + 110, dy + 234, 200, "Series mean  ▾", bold=True)
    hot(s, dx + 110, dy + 234, 200, 26, pad=3)
    ok_row(s, dx, dy + 372, start=20, bw=70)
    # right: Impute Missing Data Values
    rx = X0 + 442
    s.text(rx, Y0, 418, 28, "Analyze › Multiple Imputation › Impute…", size=15, weight=700, color="crimson", valign="middle")
    ex, ey = rx, Y0 + 40
    win(s, ex, ey, 418, 424, "Impute Missing Data Values")
    lab(s, ex + 16, ey + 42, 300, "Variables in Model:")
    listbox(s, ex + 16, ey + 64, 386, 140, ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "Age"], sel=(3,))
    hot(s, ex + 16, ey + 64, 386, 140, pad=3)
    lab(s, ex + 16, ey + 222, 110, "Imputations:"); field(s, ex + 130, ey + 218, 60, "5", bold=True)
    lab(s, ex + 16, ey + 258, 300, "Location of Imputed Data")
    radio(s, ex + 16, ey + 286, "Create a new dataset", on=True, w=300)
    lab(s, ex + 42, ey + 318, 110, "Dataset name:"); field(s, ex + 156, ey + 314, 200, "ins_imputed", bold=True)
    hot(s, ex + 12, ey + 282, 350, 62, pad=3)
    ok_row(s, ex, ey + 372, start=20, bw=70)
    pin(s, 1, dx + 360, dy + 110, dx + 240, dy + 80)
    pin(s, 2, dx + 360, dy + 247, dx + 318, dy + 247)
    pin(s, 3, ex + 330, ey + 36, ex + 300, ey + 60)
    pin(s, 4, ex + 270, ey + 231, ex + 198, ey + 231)
    pin(s, 5, ex + 390, ey + 258, ex + 366, ey + 280)
    legend(s, 4, [("Mean fill: new column", "SPSS makes Insulin_1. Use it only to describe the sample."),
                  ("Method: Series mean", "Then OK."),
                  ("Multiple imputation", "Move the gap column and the columns that predict it."),
                  ("Imputations: 5", "The default. SPSS fills each gap five times."),
                  ("Create a new dataset", "Name it, then OK. Tests on it are pooled. Needs the Missing Values module.")])
    return s

# ---------------------------------------------------------------- Step 4a: mean fill in SPSS
def mean_fill(d):
    s = base(d, 4, "Decide · mean fill in SPSS", "Where to click: mean fill")
    s.text(X0, Y0, 418, 28, "Transform › Replace Missing Values…", size=15, weight=700, color="crimson", valign="middle")
    dx, dy = X0, Y0 + 40
    win(s, dx, dy, 418, 424, "Replace Missing Values")
    lab(s, dx + 16, dy + 42, 300, "New Variable(s):")
    listbox(s, dx + 16, dy + 64, 386, 84, ["Insulin_1=SMEAN(Insulin)"], sel=(0,))
    s.rect(dx + 16, dy + 170, 386, 150, fill="none", r=6, border="grey", bw=1)
    s.rect(dx + 26, dy + 162, 134, 16, fill="win"); lab(s, dx + 32, dy + 160, 140, "Name and Method")
    lab(s, dx + 32, dy + 196, 70, "Name:"); field(s, dx + 110, dy + 192, 200, "Insulin_1")
    lab(s, dx + 32, dy + 238, 70, "Method:"); field(s, dx + 110, dy + 234, 200, "Series mean  ▾", bold=True)
    hot(s, dx + 110, dy + 234, 200, 26, pad=3)
    ok_row(s, dx, dy + 372, start=20, bw=70)
    # right: Data View after OK
    rx = X0 + 442
    s.text(rx, Y0, 418, 28, "Data View, after OK", size=15, weight=700, color="ink", valign="middle")
    wx, wy = rx, Y0 + 40
    win(s, wx, wy, 418, 250, "diabetes_data.sav · Data View")
    cols = [("", 46), ("Glucose", 110), ("Insulin", 110), ("Insulin_1", 128)]
    gx, gy, rh = wx + 12, wy + 42, 30
    xx = gx
    for tt, w in cols:
        s.rect(xx, gy, w, rh, fill="winbar", border="grey", bw=0.8)
        s.text(xx + 6, gy, w - 12, rh, tt, size=F, weight=600, color="gtext", valign="middle", align="left" if tt == "" else "right"); xx += w
    rows = [("1", "148", "0", "155.5"), ("2", "85", "0", "155.5"), ("3", "183", "0", "155.5"), ("4", "89", "94", "94.0"), ("5", "137", "168", "168.0")]
    for r, vals in enumerate(rows):
        y = gy + rh * (r + 1); xx = gx
        for c, ((tt, w), v) in enumerate(zip(cols, vals)):
            s.rect(xx, y, w, rh, fill="winbar" if c == 0 else "card", border="line", bw=0.8)
            s.text(xx + 6, y, w - 12, rh, v, size=F, color="ink", weight=700 if (c == 3 and v == "155.5") else 400, valign="middle", align="right")
            xx += w
    icx = gx + 46 + 110 + 110
    hot(s, icx, gy, 128, rh * 6, pad=2)
    callout(s, rx, Y0 + 306, 418, 158, [("Every gap gets the same 155.5, ", {"weight": 700, "color": "navy"}),
            ("whatever her glucose or age. Use this column only to describe the sample, never for tests.", {"color": "body"})], size=17)
    pin(s, 1, dx + 360, dy + 110, dx + 240, dy + 80)
    pin(s, 2, dx + 360, dy + 247, dx + 318, dy + 247)
    pin(s, 3, icx + 64, gy + rh * 6 + 22, icx + 64, gy + rh * 6 + 4)
    legend(s, 4, [("Move Insulin across", "Transform › Replace Missing Values. SPSS names the new column Insulin_1."),
                  ("Method: Series mean", "Then OK."),
                  ("Read the new column", "Insulin_1 sits next to Insulin. The original column stays as it was.")],
           note="Mean fill: one number for every gap, in one file.")
    return s

# ---------------------------------------------------------------- Step 4b: multiple imputation in SPSS
def mi(d):
    s = base(d, 4, "Decide · multiple imputation in SPSS", "Where to click: multiple imputation")
    s.text(X0, Y0, 418, 28, "Analyze › Multiple Imputation › Impute…", size=15, weight=700, color="crimson", valign="middle")
    ex, ey = X0, Y0 + 40
    win(s, ex, ey, 418, 424, "Impute Missing Data Values")
    lab(s, ex + 16, ey + 42, 300, "Variables in Model:")
    listbox(s, ex + 16, ey + 64, 386, 140, ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "Age"], sel=(3,))
    hot(s, ex + 16, ey + 64, 386, 140, pad=3)
    lab(s, ex + 16, ey + 222, 110, "Imputations:"); field(s, ex + 130, ey + 218, 60, "5", bold=True)
    lab(s, ex + 16, ey + 258, 300, "Location of Imputed Data")
    radio(s, ex + 16, ey + 286, "Create a new dataset", on=True, w=300)
    lab(s, ex + 42, ey + 318, 110, "Dataset name:"); field(s, ex + 156, ey + 314, 200, "ins_imputed", bold=True)
    hot(s, ex + 12, ey + 282, 350, 62, pad=3)
    ok_row(s, ex, ey + 372, start=20, bw=70)
    # right: what the output looks like after a test on ins_imputed
    rx = X0 + 442
    s.text(rx, Y0, 418, 28, "Then run your test on ins_imputed", size=15, weight=700, color="ink", valign="middle")
    output_panel(s, rx, Y0 + 40, 418, 300)
    rows = [["Imputation", "Result"], ["Original data", "…"], ["1", "…"], ["2", "…"], ["3", "…"], ["4", "…"], ["5", "…"], ["Pooled", "…"]]
    oy = out_table(s, rx + 24, Y0 + 80, 370, "One test, six results and a pooled one", rows, [250, 120], rh=26, hl=(7, 0))
    callout(s, rx, Y0 + 356, 418, 108, [("Report the Pooled row. ", {"weight": 700, "color": "navy"}),
            ("It combines the five filled files into one answer.", {"color": "body"})], size=17)
    pin(s, 1, ex + 330, ey + 36, ex + 300, ey + 60)
    pin(s, 2, ex + 270, ey + 231, ex + 198, ey + 231)
    pin(s, 3, ex + 390, ey + 258, ex + 366, ey + 280)
    pin(s, 4, rx + 300, oy + 20, rx + 150, oy - 14)
    legend(s, 4, [("Variables in Model", "Insulin, plus the columns that help predict it."),
                  ("Imputations: 5", "The default. SPSS fills each gap five times."),
                  ("Create a new dataset", "Name it ins_imputed, then OK."),
                  ("Read the Pooled row", "SPSS runs your test on each filled file, then pools them.")],
           note="Needs the SPSS Missing Values module. Check your licence before the workshop.")
    return s

# ---------------------------------------------------------------- Step 4: Select Cases › If
COND = "Glucose > 0 & BloodPressure > 0 & SkinThickness > 0 & Insulin > 0 & BMI > 0"

def select_if(d):
    s = base(d, 4, "Decide · in SPSS", "Where to click: Select Cases › If")
    end = menu_path(s, X0, Y0, ["Data", "Select Cases…"])
    # Select Cases dialog
    dx, dy = X0, Y0 + 52
    win(s, dx, dy, 410, 412, "Select Cases")
    listbox(s, dx + 16, dy + 44, 136, 196, ["CaseID", "Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "Age"])
    lab(s, dx + 168, dy + 40, 100, "Select")
    radio(s, dx + 168, dy + 66, "All cases", w=220)
    radio(s, dx + 168, dy + 94, "If condition is satisfied", on=True, w=220)
    btn(s, dx + 194, dy + 122, 64, "If…")
    radio(s, dx + 168, dy + 160, "Random sample of cases", w=220)
    radio(s, dx + 168, dy + 188, "Based on time or case range", w=220)
    radio(s, dx + 168, dy + 216, "Use filter variable", w=220)
    hot(s, dx + 164, dy + 90, 222, 60)
    lab(s, dx + 16, dy + 256, 100, "Output")
    radio(s, dx + 16, dy + 282, "Filter out unselected cases", on=True, w=330)
    radio(s, dx + 16, dy + 308, "Copy selected cases to a new dataset", w=330)
    radio(s, dx + 16, dy + 334, "Delete unselected cases", w=330)
    hot(s, dx + 12, dy + 278, 224, 26)
    okx, oky = ok_row(s, dx, dy + 372, start=20, bw=70)
    # If sub-dialog
    ix, iy = X0 + 430, Y0 + 52
    win(s, ix, iy, 430, 412, "Select Cases: If")
    listbox(s, ix + 16, iy + 44, 130, 196, ["CaseID", "Pregnancies", "Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI", "Age"])
    s.rect(ix + 160, iy + 44, 254, 120, fill="card", border="grey", bw=1)
    s.text(ix + 170, iy + 50, 236, 110, COND, size=14, weight=700, color="ink", lh=1.45)
    hot(s, ix + 160, iy + 44, 254, 120, pad=3)
    keys = [["+", "<", ">", "7", "8", "9"], ["-", "<=", ">=", "4", "5", "6"], ["*", "=", "~=", "1", "2", "3"], ["/", "&", "|", "0", ".", "Del"]]
    for r, row in enumerate(keys):
        for c, k in enumerate(row):
            kx, ky = ix + 160 + c * 42, iy + 178 + r * 32
            s.rect(kx, ky, 38, 28, fill="card", r=4, border="grey", bw=1)
            s.text(kx, ky, 38, 28, k, size=13, weight=700 if k in ("&", ">") else 400, color="gtext", align="center", valign="middle")
    hot(s, ix + 160 + 84, iy + 178, 38, 28, pad=2); hot(s, ix + 160 + 42, iy + 178 + 96, 38, 28, pad=2)
    for i, t in enumerate(["Continue", "Cancel", "Help"]):
        btn(s, ix + 110 + i * 100, iy + 372, 92, t, default=(i == 0))
    pin(s, 1, end + 44, Y0 + 16, end + 6, Y0 + 16)
    pin(s, 2, dx + 300, dy + 146, dx + 262, dy + 136)
    pin(s, 3, ix + 96, iy + 272, ix + 172, iy + 170)
    pin(s, 4, ix + 60, iy + 385, ix + 104, iy + 385)
    pin(s, 5, dx + 300, dy + 298, dx + 244, dy + 292)
    legend(s, 4, [("Open the menu", "Data › Select Cases."),
                  ("If condition is satisfied", "Choose it, then click If…"),
                  ("Type the condition", "All five above 0. & means and."),
                  ("Continue", "You are back in Select Cases."),
                  ("Filter out unselected cases", "Then OK. Rows are hidden, not deleted.")],
           note="Never pick Delete unselected cases. Those rows leave the file for good.")
    return s

# ---------------------------------------------------------------- Step 4: Age before / after
def age_change(d):
    s = base(d, 4, "Decide · in SPSS", "Run Descriptives on Age before and after")
    end = menu_path(s, X0, Y0, ["Analyze", "Descriptive Statistics", "Descriptives…"])
    ox, oy = X0, Y0 + 52
    output_panel(s, ox, oy, 860, 412)
    hdr = ["", "N", "Minimum", "Maximum", "Mean", "Std. Deviation"]
    wd = [150, 64, 84, 84, 74, 116]
    tw = sum(wd)
    tx = ox + 20
    s.text(tx, oy + 40, tw, 22, "Before Select Cases · all rows", size=13, weight=700, color="muted", valign="middle")
    y1 = out_table(s, tx, oy + 62, tw, "Descriptive Statistics",
                   [hdr, ["Age", "768", "21", "81", "33.24", "11.760"], ["Valid N (listwise)", "768", "", "", "", ""]], wd, rh=26, hl=(1, 4))
    s.text(tx, y1 + 22, tw, 22, "After Select Cases · complete rows only", size=13, weight=700, color="crimson", valign="middle")
    y2 = out_table(s, tx, y1 + 44, tw, "Descriptive Statistics",
                   [hdr, ["Age", "392", "21", "81", "30.86", "10.201"], ["Valid N (listwise)", "392", "", "", "", ""]], wd, rh=26, hl=(1, 4))
    # right: the change
    rx, rw = tx + tw + 24, 860 - (tw + 24) - 40
    s.rect(rx, oy + 62, rw, 222, fill="win", r=8)
    s.text(rx, oy + 76, rw, 22, "Mean age", size=14, weight=700, color="muted", align="center", valign="middle")
    s.text(rx, oy + 102, rw, 44, "33.24", size=34, weight=700, color="ink", align="center", valign="middle")
    s.text(rx, oy + 146, rw, 26, "↓", size=22, weight=700, color="crimson", align="center", valign="middle")
    s.text(rx, oy + 172, rw, 44, "30.86", size=34, weight=700, color="crimson", align="center", valign="middle")
    s.text(rx + 10, oy + 222, rw - 20, 56, "2.4 years younger, with 376 women gone", size=14, color="ink", align="center", lh=1.35)
    # bottom: switch back
    by = y2 + 18
    s.rect(tx, by, 820, 404 + oy - by, fill="card", r=8, border=CR, bw=2)
    s.text(tx + 18, by, 790, 404 + oy - by, [("Before you go on: ", {"weight": 700, "color": "crimson"}),
           ("Data › Select Cases › All cases › OK. Otherwise every later test uses only 392 women.", {})], size=15, color="ink", valign="middle", lh=1.35)
    pin(s, 1, end + 44, Y0 + 16, end + 6, Y0 + 16)
    pin(s, 2, tx + 480, y1 + 30, tx + 444, oy + 150)
    pin(s, 3, tx + 330, y1 + 33, tx + 274, y1 + 33)
    pin(s, 4, tx + 330, y1 + 139, tx + 382, y1 + 126)
    pin(s, 5, rx + rw - 14, by - 2, rx + rw - 40, by + 10)
    legend(s, 4, [("Descriptives on Age first", "Before Select Cases. Move Age into Variable(s), then OK."),
                  ("Read Mean: 33.24", "All 768 women."),
                  ("Select Cases, then run it again", "Same Descriptives. SPSS now uses the selected rows only."),
                  ("Read Mean: 30.86", "392 women, and the SD drops from 11.76 to 10.20."),
                  ("Back to All cases", "Data › Select Cases › All cases, then OK.")])
    return s
