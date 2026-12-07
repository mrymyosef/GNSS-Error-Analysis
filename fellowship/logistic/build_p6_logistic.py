from kitc import *

import math
NAVY, YEL, MUT, INK, LINE = "#1E3A8A", "#F6D77A", "#5A5D6E", "#1E1B2E", "#E6E7EC"
def svg_open(w, h): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Readex Pro, sans-serif">'
def scurve(w=1000, h=560):
    L, R, T, B = 110, 40, 30, 90; X0, X1 = 40, 200
    sx = lambda x: L + (x - X0) / (X1 - X0) * (w - L - R); sy = lambda v: T + (1 - v) * (h - T - B)
    s = svg_open(w, h)
    for v in (0, .25, .5, .75, 1):
        s += f'<line x1="{L}" y1="{sy(v):.1f}" x2="{w-R}" y2="{sy(v):.1f}" stroke="{LINE}" stroke-width="2"/><text x="{L-16}" y="{sy(v)+9:.1f}" text-anchor="end" font-size="24" fill="{MUT}">{int(v*100)}%</text>'
    for x in (50, 100, 150, 200):
        s += f'<text x="{sx(x):.1f}" y="{h-B+40}" text-anchor="middle" font-size="24" fill="{MUT}">{x}</text>'
    s += f'<text x="{(L+w-R)/2:.1f}" y="{h-12}" text-anchor="middle" font-size="25" fill="{MUT}">Glucose (mg/dL)</text>'
    pts = " ".join(f"{sx(x):.1f},{sy(1/(1+math.exp(5.715-0.041*x))):.1f}" for x in range(40, 201, 2))
    s += f'<polyline points="{pts}" fill="none" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>'
    for x, v, lab in [(80, .073, "7%"), (110, .256, "26%"), (130, .387, "39%"), (150, .537, "54%"), (180, .824, "82%")]:
        s += f'<circle cx="{sx(x):.1f}" cy="{sy(v):.1f}" r="13" fill="{YEL}" stroke="{INK}" stroke-width="2"/><text x="{sx(x)-22:.1f}" y="{sy(v)-4:.1f}" text-anchor="end" font-size="24" font-weight="700" font-family="Montserrat" fill="{INK}">{lab}</text>'
    return s + "</svg>"
def forest(rows, w=1000, h=520):
    L, R, T = 400, 150, 30; lo, hi = 0.7, 2.4; rowh = (h - T - 70) / len(rows)
    sx = lambda v: L + (math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo)) * (w - L - R)
    s = svg_open(w, h)
    for v in (0.75, 1, 1.5, 2):
        dash = 'stroke-dasharray="8 6"' if v == 1 else ""
        s += f'<line x1="{sx(v):.1f}" y1="{T-10}" x2="{sx(v):.1f}" y2="{h-60}" stroke="{NAVY if v == 1 else LINE}" stroke-width="{3 if v == 1 else 2}" {dash}/><text x="{sx(v):.1f}" y="{h-24}" text-anchor="middle" font-size="24" fill="{MUT}">{v:g}</text>'
    for i, (lab, orr, a, b, sig) in enumerate(rows):
        y = T + rowh * (i + .5); c = NAVY if sig else "#A9ADBB"
        s += f'<text x="{L-24}" y="{y+9:.1f}" text-anchor="end" font-size="26" fill="{INK}">{lab}</text>'
        s += f'<line x1="{sx(a):.1f}" y1="{y:.1f}" x2="{sx(b):.1f}" y2="{y:.1f}" stroke="{c}" stroke-width="6" stroke-linecap="round"/><rect x="{sx(orr)-12:.1f}" y="{y-12:.1f}" width="24" height="24" rx="4" fill="{YEL if sig else "#fff"}" stroke="{c}" stroke-width="4"/>'
        s += f'<text x="{w-R+20}" y="{y+9:.1f}" font-size="26" font-weight="700" font-family="Montserrat" fill="{c}">{orr:.2f}</text>'
    return s + "</svg>"
def cutbars(w=1000, h=500):
    data = [(".50", 57.0, 88.4, 107), (".40", 66.3, 82.5, 84), (".30", 78.3, 73.1, 54)]
    L, B, T = 60, 120, 40; gw = (w - L - 20) / 3; bw = gw * .3; sy = lambda v: T + (1 - v / 100) * (h - T - B)
    s = svg_open(w, h) + f'<line x1="{L}" y1="{h-B}" x2="{w-20}" y2="{h-B}" stroke="{MUT}" stroke-width="3"/>'
    for i, (c, se, sp, miss) in enumerate(data):
        x0 = L + gw * i + gw * .18
        for j, (v, col) in enumerate([(se, NAVY), (sp, "#DCE3F5")]):
            x = x0 + j * (bw + 10)
            s += f'<rect x="{x:.1f}" y="{sy(v):.1f}" width="{bw:.1f}" height="{h-B-sy(v):.1f}" rx="8" fill="{col}"/><text x="{x+bw/2:.1f}" y="{sy(v)-12:.1f}" text-anchor="middle" font-size="26" font-weight="700" font-family="Montserrat" fill="{INK}">{v:.0f}%</text>'
        cx = x0 + bw + 5
        s += f'<text x="{cx:.1f}" y="{h-B+42}" text-anchor="middle" font-size="27" font-weight="600" fill="{INK}">cut-off {c}</text><text x="{cx:.1f}" y="{h-B+82}" text-anchor="middle" font-size="24" fill="#D63B2F">{miss} missed</text>'
    return s + "</svg>"
ROC = [[0.0, 0.0], [0.0, 0.004], [0.002, 0.004], [0.002, 0.004], [0.004, 0.012], [0.004, 0.024], [0.006, 0.036], [0.008, 0.044], [0.008, 0.056], [0.008, 0.064], [0.008, 0.08], [0.011, 0.096], [0.011, 0.12], [0.013, 0.137], [0.013, 0.157], [0.013, 0.165], [0.015, 0.181], [0.019, 0.201], [0.021, 0.205], [0.021, 0.213], [0.023, 0.241], [0.023, 0.245], [0.023, 0.257], [0.029, 0.293], [0.032, 0.305], [0.034, 0.313], [0.036, 0.321], [0.04, 0.341], [0.044, 0.357], [0.044, 0.361], [0.048, 0.378], [0.048, 0.39], [0.053, 0.418], [0.055, 0.43], [0.057, 0.434], [0.061, 0.446], [0.061, 0.462], [0.067, 0.474], [0.069, 0.478], [0.074, 0.49], [0.074, 0.506], [0.078, 0.51], [0.086, 0.51], [0.093, 0.518], [0.095, 0.522], [0.095, 0.526], [0.099, 0.534], [0.101, 0.538], [0.105, 0.546], [0.112, 0.558], [0.116, 0.57], [0.118, 0.574], [0.122, 0.582], [0.133, 0.602], [0.135, 0.602], [0.141, 0.61], [0.145, 0.631], [0.152, 0.631], [0.158, 0.647], [0.162, 0.655], [0.175, 0.663], [0.185, 0.671], [0.187, 0.691], [0.194, 0.703], [0.198, 0.707], [0.211, 0.715], [0.217, 0.735], [0.225, 0.743], [0.242, 0.759], [0.255, 0.775], [0.269, 0.783], [0.291, 0.787], [0.305, 0.799], [0.314, 0.803], [0.326, 0.819], [0.343, 0.831], [0.362, 0.843], [0.381, 0.859], [0.385, 0.876], [0.411, 0.888], [0.432, 0.9], [0.448, 0.904], [0.459, 0.924], [0.476, 0.936], [0.491, 0.936], [0.52, 0.948], [0.545, 0.96], [0.571, 0.968], [0.606, 0.976], [0.642, 0.98], [0.676, 0.988], [0.707, 0.992], [0.756, 0.996], [0.794, 0.996], [0.84, 0.996], [0.867, 1.0], [0.905, 1.0], [0.956, 1.0], [0.981, 1.0], [1.0, 1.0], [1.0, 1.0]]
def roccurve(w=620, h=620):
    P = 80; sx = lambda v: P + v * (w - P - 30); sy = lambda v: 20 + (1 - v) * (h - P - 20)
    s = svg_open(w, h) + f'<rect x="{P}" y="20" width="{w-P-30}" height="{h-P-20}" fill="#fff" stroke="{LINE}" stroke-width="2"/>'
    s += f'<line x1="{sx(0)}" y1="{sy(0)}" x2="{sx(1)}" y2="{sy(1)}" stroke="#A9ADBB" stroke-width="3" stroke-dasharray="8 6"/>'
    s += f'<polyline points="{" ".join(f"{sx(a):.1f},{sy(b):.1f}" for a, b in ROC)}" fill="none" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>'
    for a, b, lab in [(.116, .570, ".50"), (.175, .663, ".40"), (.269, .783, ".30")]:
        s += f'<circle cx="{sx(a):.1f}" cy="{sy(b):.1f}" r="12" fill="{YEL}" stroke="{INK}" stroke-width="2"/><text x="{sx(a)+20:.1f}" y="{sy(b)+30:.1f}" font-size="24" font-weight="700" font-family="Montserrat" fill="{INK}">{lab}</text>'
    for v in (0, .5, 1):
        s += f'<text x="{sx(v):.1f}" y="{h-P+36}" text-anchor="middle" font-size="22" fill="{MUT}">{v:g}</text><text x="{P-14}" y="{sy(v)+8:.1f}" text-anchor="end" font-size="22" fill="{MUT}">{v:g}</text>'
    s += f'<text x="{(P+w-30)/2:.1f}" y="{h-8}" text-anchor="middle" font-size="23" fill="{MUT}">1 − specificity</text><text x="22" y="{h/2-30:.1f}" font-size="23" fill="{MUT}" transform="rotate(-90 22 {h/2-30:.1f})" text-anchor="middle">Sensitivity</text>'
    return s + "</svg>"
# Lesson 6.4 · Binary logistic regression (Pima Indians Diabetes, public dataset, n = 768)
# All numbers computed in Python (statsmodels) on the cleaned file; verify in SPSS before recording.
d = Deck("Part 06 · Logistic Regression", "Part 06 – Logistic Regression")
L = "6.4"
d.cover("Part 06 · Lesson 6.4", "Logistic Regression", "When the outcome is yes or no: what predicts it, by how much, and how good is the model at deciding?", "health.jpg", 5)

d.std(L, "Learning outcomes", "By the end of this lesson you will be able to…",
 '<div class="g2 mt fill" style="align-items:stretch">' +
 card('<div class="lbl">Model a yes/no outcome</div>' + dots(["Tell when logistic, not linear, regression is the right tool", "Turn probability into odds and odds ratios", "Run Binary Logistic in SPSS and check its assumptions", "Read the omnibus test, Nagelkerke R² and Hosmer-Lemeshow"])) +
 card('<div class="lbl">Interpret &amp; decide</div>' + dots(["Read B, Exp(B) and its 95% CI", "Read the classification table: sensitivity and specificity", "Choose a cut-off for a real decision", "Write the result in APA style"])) + "</div>")

d.divider("6.4", "Logistic regression", "Diabetic or not. Admitted or not. Passed or not. The outcome has two values, so the model changes.", "d2_nurse.jpg")

d.std(L, "Why not linear regression?", "A 0/1 outcome breaks the straight line",
 '<div class="g2 mt fill" style="align-items:stretch">' +
 card('<span class="pill s" style="align-self:flex-start">Linear regression</span><p style="margin-top:20px">Predicts a <b>number</b>. With a 0/1 outcome it can predict 1.3 or −0.2, which are not probabilities, and its residuals cannot be normal.</p>') +
 card('<span class="pill n" style="align-self:flex-start">Logistic regression</span><p style="margin-top:20px">Predicts the <b>probability</b> of the outcome, always between 0 and 1, through the log-odds:</p><p class="mono" style="font-size:34px;margin-top:16px">ln(odds) = b<sub>0</sub> + b<sub>1</sub>X<sub>1</sub> + b<sub>2</sub>X<sub>2</sub> + …</p><p class="muted" style="margin-top:14px">Outcome coded 0/1. Predictors can be scale or categorical.</p>') + "</div>")

d.std(L, "The one idea to master", "Probability, odds and odds ratio",
 '<div class="g3 mt-s" style="align-items:stretch">' +
 card('<div class="lbl">Probability</div><p>Chance of the event out of all cases</p><p class="mono" style="font-size:40px;margin-top:18px">p = .75</p>') +
 card('<div class="lbl">Odds</div><p>Event against no event</p><p class="mono" style="font-size:40px;margin-top:18px">.75 / .25 = 3</p>') +
 card('<div class="lbl">Odds ratio · Exp(B)</div><p>How the odds change when X rises by 1 unit</p><p class="mono" style="font-size:40px;margin-top:18px">OR = 1.10</p><p class="muted">odds × 1.10, i.e. 10% higher</p>') + "</div>" +
 note("<b>OR &gt; 1</b> the odds rise · <b>OR = 1</b> no change · <b>OR &lt; 1</b> the odds fall. If the 95% CI includes 1, the effect is not significant."))

d.std(L, "The data", "Pima Indians Diabetes: a public file",
 '<div class="g64 mt-s" style="align-items:start">' +
 tbl(["Variable", "Meaning"], [["Outcome", "Diabetes: 1 = yes, 0 = no"], ["Glucose", "Plasma glucose (mg/dL)"], ["BMI", "Body mass index"], ["Age", "Years"], ["Pregnancies", "Number of pregnancies"], ["DiabetesPedigreeFunction", "Family-history score (0.08 – 2.42)"], ["BloodPressure", "Diastolic blood pressure (mm Hg)"]], cls="tbl dict") +
 '<div class="kv"><div><b>768</b><span>women, aged 21+</span></div><div><b>268</b><span>with diabetes (34.9%)</span></div></div>' + "</div>" +
 note("Insulin and SkinThickness are left out of the model: after cleaning, using them would cut the sample from <b>724</b> to <b>392</b>."))

d.std(L, "Step 1 · clean first", "Zeros that are not zeros",
 '<div class="g64 mt-s" style="align-items:start">' +
 tbl(["Variable", "Recorded as 0", "Decision"], [["Glucose", "5", "Missing"], ["BloodPressure", "35", "Missing"], ["BMI", "11", "Missing"], ["SkinThickness", "227", "Missing · not in model"], ["Insulin", "374", "Missing · not in model"]], cls="tbl sm") +
 card('<div class="paths">' + path("Variable View", "Missing", "Discrete missing values: 0") + '</div><p class="mt-s">A glucose, blood pressure or BMI of 0 is impossible in a living person. It is a missing value written as a number.</p><p class="muted" style="margin-top:14px">Logistic regression drops any case with a missing predictor: <b>44</b> cases, final <b>n = 724</b>.</p>') + "</div>")

d.std(L, "Why step 1 matters", "Uncleaned zeros create a finding",
 '<div class="g2 mt-s" style="align-items:stretch">' +
 '<div>' + spss("BloodPressure · zeros kept as 0 (n = 768)", ["", "B", "Sig.", "Exp(B)"], [["BloodPressure", "−0.013", ".008", "0.987"]], key=[".008"]) + '<p class="illus" style="margin-top:12px">“Higher blood pressure lowers the odds of diabetes”</p></div>' +
 '<div>' + spss("BloodPressure · zeros set as missing (n = 724)", ["", "B", "Sig.", "Exp(B)"], [["BloodPressure", "−0.009", ".301", "0.991"]], key=[".301"]) + '<p class="illus" style="margin-top:12px">No significant effect</p></div>' + "</div>" +
 note("The 35 women recorded with a blood pressure of 0 were pulling the result. Same model, same predictors: <b>only the cleaning changed</b>, and a significant effect disappeared.", warn=True))

d.std(L, "Start simple", "One predictor: glucose",
 '<div class="g64 mt-s" style="align-items:start">' +
 '<div>' + spss("Variables in the Equation · glucose only (n = 763)", ["", "B", "S.E.", "Wald", "Sig.", "Exp(B)"], [["Glucose", ".041", ".003", "144.35", "&lt;.001", "1.041"], ["Constant", "−5.715", ".438", "170.18", "&lt;.001", ".003"]], key=["1.041"]) +
 '<div class="kv mt-s"><div><b>× 1.04</b><span>odds per 1 mg/dL</span></div><div><b>× 1.50</b><span>odds per 10 mg/dL</span></div></div></div>' +
 card('<div class="lbl">Read Exp(B)</div><p>Each extra 1 mg/dL of glucose multiplies the odds of diabetes by <b>1.041</b>.</p><p class="mt-s">One unit is small, so report a meaningful step: per <b>10 mg/dL</b> the odds are <b>1.50</b> times higher (1.041<sup>10</sup>).</p>') + "</div>")

d.std(L, "See it", "The S-curve: probability rises with glucose",
 '<div class="g64 mt-s" style="grid-template-columns:1.5fr 1fr;align-items:center">' +
 '<div class="card" style="padding:26px 30px">' + scurve() + '</div>' +
 card('<div class="lbl">Read the chart</div><p>The <b>line</b> is the model: predicted probability of diabetes at each glucose level.</p><p class="mt-s">The <b>yellow dots</b> are the observed % with diabetes in five glucose bands, from 7% below 100 mg/dL to 82% at 160 and above.</p><p class="muted" style="margin-top:14px">Never below 0, never above 1: that is why the model is logistic.</p>') + "</div>")

d.std(L, "Step 2 · run it", "Binary Logistic in SPSS",
 '<div class="g64 mt-s" style="align-items:stretch">' +
 card('<div class="paths">' + path("Analyze", "Regression", "Binary Logistic") + '</div>' + steps(["Dependent: <b>Outcome</b>", "Covariates: Glucose, BMI, Age, Pregnancies, DiabetesPedigreeFunction, BloodPressure", "Method: <b>Enter</b>", "Categorical: only for categorical predictors (none here)"])) +
 card('<div class="lbl">Options</div>' + checks(["Hosmer-Lemeshow goodness-of-fit", "CI for exp(B): 95%", "Casewise listing of residuals", "Classification cutoff: .5"]) + '<div class="lbl" style="margin-top:26px">Save</div><p>Probabilities · Group membership</p>') + "</div>")

d.std(L, "Step 3 · assumptions", "Checks before you trust the model",
 tbl(["Check", "How", "This model"],
     [["Outcome is binary", "Two values, coded 0/1", "Outcome 0/1 ✓"],
      ["Independent cases", "One row per person", "✓"],
      ["Enough events", "At least 10 events per predictor", "249 events / 6 = 41.5 ✓"],
      ["No multicollinearity", "VIF from Linear Regression with the same predictors: &lt; 5", "1.04 – 1.63 ✓"],
      ["Linear in the logit", "Box-Tidwell: add X × ln(X) for each scale predictor", "Check in SPSS"],
      ["Influential cases", "Casewise list: |ZResid| &gt; 3", "7 of 724 cases"]], cls="tbl sm mt") +
 '<p class="illus" style="margin-top:12px">Unlike linear regression, normal residuals and equal spread are not required.</p>')

d.std(L, "Step 4 · is the model useful?", "Model fit",
 '<div class="kv mt-s"><div><b>65.6%</b><span>Block 0: guess “no” for everyone</span></div><div><b>χ²(6) = 259.08</b><span>Omnibus test, p &lt; .001</span></div><div><b>.42</b><span>Nagelkerke R²</span></div></div>' +
 '<div class="g2 mt-s" style="align-items:start">' +
 spss("Model Summary", ["−2 Log likelihood", "Cox &amp; Snell R²", "Nagelkerke R²"], [["672.86", ".30", ".42"]], key=[".42"]) +
 spss("Hosmer and Lemeshow Test", ["Chi-square", "df", "Sig."], [["12.00", "8", ".151"]], key=[".151"]) + "</div>" +
 note("Omnibus <b>p &lt; .001</b>: the predictors improve on guessing. Hosmer-Lemeshow <b>p &gt; .05</b>: predicted and observed rates match. Nagelkerke R² is a pseudo R², not “42% of variance explained”."))

d.std(L, "Step 5 · the predictors", "Variables in the Equation",
 spss("Variables in the Equation · outcome: diabetes (n = 724)", ["", "B", "S.E.", "Wald", "Sig.", "Exp(B)", "95% CI lower", "95% CI upper"],
      [["Glucose", ".035", ".004", "95.32", "&lt;.001", "1.036", "1.029", "1.043"],
       ["BMI", ".091", ".016", "33.37", "&lt;.001", "1.095", "1.062", "1.130"],
       ["Age", ".017", ".010", "2.97", ".085", "1.017", "0.998", "1.037"],
       ["Pregnancies", ".118", ".033", "12.44", "&lt;.001", "1.125", "1.054", "1.201"],
       ["DiabetesPedigreeFunction", ".961", ".306", "9.83", ".002", "2.613", "1.433", "4.764"],
       ["BloodPressure", "−.009", ".009", "1.07", ".301", "0.991", "0.975", "1.008"],
       ["Constant", "−8.962", ".821", "119.19", "&lt;.001", ".000", "", ""]], key=["2.613"], style="width:100%;margin-top:24px") +
 '<p class="illus" style="margin-top:12px">Age and BloodPressure: the 95% CI includes 1, so p &gt; .05.</p>')

d.std(L, "Step 6 · interpret", "Say it in steps people understand",
 tbl(["Predictor", "Exp(B)", "In words, other predictors held constant"],
     [["Glucose", "1.036", "Per <b>10 mg/dL</b> higher: odds × <b>1.42</b>"],
      ["BMI", "1.095", "Per <b>5 points</b> higher: odds × <b>1.58</b>"],
      ["Pregnancies", "1.125", "Each extra pregnancy: odds × <b>1.13</b>"],
      ["DiabetesPedigreeFunction", "2.613", "Per <b>0.5</b> higher (range 0.08 – 2.42): odds × <b>1.62</b>"],
      ["Age, BloodPressure", "—", "No significant effect once the others are in the model"]], cls="tbl sm mt-s") +
 note("Glucose alone gave × 1.50 per 10 mg/dL; in the full model it is × 1.42. Part of its effect was shared with BMI, age and the others."))

d.std(L, "See it", "Odds ratios with their 95% CI",
 '<div class="g64 mt-s" style="grid-template-columns:1.5fr 1fr;align-items:center">' +
 '<div class="card" style="padding:26px 30px">' + forest([("Glucose (+10 mg/dL)", 1.42, 1.32, 1.53, 1), ("BMI (+5)", 1.58, 1.35, 1.84, 1), ("Pedigree (+0.5)", 1.62, 1.20, 2.18, 1), ("Pregnancies (+1)", 1.13, 1.05, 1.20, 1), ("Age (+10 years)", 1.18, 0.98, 1.44, 0), ("Blood pressure (+10)", 0.91, 0.77, 1.08, 0)]) + '</div>' +
 card('<div class="lbl">Read the chart</div><p>Each square is an odds ratio for a meaningful step; the line is its 95% CI.</p><p class="mt-s">Lines that <b>cross the dashed line at 1</b> (age, blood pressure) are not significant.</p><p class="muted" style="margin-top:14px">Log scale: 0.75 and 1.5 are the same distance from 1.</p>') + "</div>")

d.std(L, "Step 7 · classification", "How often is the model right?",
 '<div class="g64 mt-s" style="align-items:start">' +
 '<div>' + spss("Classification Table · cut value .50", ["Observed", "Predicted: no", "Predicted: yes", "% correct"],
      [["No diabetes", "420", "55", "88.4"], ["Diabetes", "107", "142", "57.0"], ["Overall", "", "", "77.6"]], key=["57.0"]) + '</div>' +
 card('<div class="lbl">Two different rates</div><p><b>Specificity 88.4%</b>: of 475 without diabetes, 420 correctly predicted “no”.</p><p><b>Sensitivity 57.0%</b>: of 249 with diabetes, only 142 caught.</p><p class="muted" style="margin-top:14px">Overall 77.6% vs 65.6% by guessing.</p>') + "</div>" +
 note("At the default cut-off the model <b>misses 107 of 249</b> women with diabetes. Whether that is acceptable is a decision, not a statistic.", warn=True))

d.std(L, "From model to decision", "Choose the cut-off for the purpose",
 '<div class="g64 mt-s" style="grid-template-columns:1.5fr 1fr;align-items:center">' +
 '<div class="card" style="padding:26px 30px">' + cutbars() + '<p class="illus" style="margin-top:4px"><b style="color:#1E3A8A">■</b> Sensitivity &nbsp;&nbsp;<b style="color:#B9C6EA">■</b> Specificity &nbsp;·&nbsp; missed = women with diabetes predicted “no” (of 249)</p></div>' +
 card('<div class="lbl">Screening</div><p>Missing a case is costly: lower the cut-off and accept more false alarms.</p><div class="lbl" style="margin-top:24px">Confirming</div><p>False alarms are costly: keep a higher cut-off.</p>') + "</div>")
d.std(L, "See it", "The ROC curve: every cut-off at once",
 '<div class="g64 mt-s" style="grid-template-columns:1fr 1.1fr;align-items:center">' +
 '<div class="card" style="padding:22px 26px;display:flex;justify-content:center">' + roccurve() + '</div>' +
 '<div>' + '<div class="kv"><div><b>AUC = .84</b><span>95% CI .81 – .88</span></div></div>' +
 card('<p>The curve plots sensitivity against false alarms for every possible cut-off. The yellow points are the three cut-offs from the previous slide.</p><p class="mt-s">AUC is the chance that a random woman with diabetes gets a higher predicted probability than a random woman without: <b>.84</b>. The dashed line (.50) is guessing.</p><div class="paths mt-s">' + path("Analyze", "Classify", "ROC Curve") + '</div><p class="cap">Test variable: the saved probability (PRE_1) · State variable: Outcome = 1</p>', style="margin-top:28px") + '</div></div>')

d.std(L, "Step 8 · write it", "APA paragraph and table",
 apa("A binary logistic regression examined whether glucose, BMI, age, number of pregnancies, diabetes pedigree function and diastolic blood pressure predicted diabetes (<i>n</i> = 724). The model was significant, χ²(6) = 259.08, <i>p</i> &lt; .001, Nagelkerke <i>R</i>² = .42, and correctly classified 77.6% of cases (sensitivity 57.0%, specificity 88.4%). Higher glucose (<i>OR</i> = 1.04, 95% CI [1.03, 1.04]), BMI (<i>OR</i> = 1.10, 95% CI [1.06, 1.13]), pregnancies (<i>OR</i> = 1.13, 95% CI [1.05, 1.20]) and diabetes pedigree function (<i>OR</i> = 2.61, 95% CI [1.43, 4.76]) were associated with higher odds of diabetes. Age (<i>p</i> = .085) and blood pressure (<i>p</i> = .301) were not significant.") +
 '<p class="illus" style="margin-top:16px">In the table: B, SE, OR, 95% CI for OR, and p for each predictor; the omnibus χ², Nagelkerke R² and n in the note.</p>')

d.std(L, "Common mistakes", "What examiners question in logistic regression",
 '<div class="g2 mt" style="align-items:stretch">' +
 card(dots(["“42% more likely”: OR is about <b>odds</b>, not probability", "Reporting Nagelkerke R² as variance explained", "Leaving impossible zeros in the predictors", "Reporting overall % correct without sensitivity"])) +
 card(dots(["Fewer than 10 events per predictor", "Not saying which group is coded 1", "Causal language: “glucose causes diabetes”", "Reporting B instead of Exp(B) and its CI"])) + "</div>")

d.std(L, "Using Claude responsibly", "Claude explains, SPSS decides",
 '<div class="g2 mt fill" style="align-items:stretch">' +
 card('<div class="lbl">Ask Claude to</div>' + dots(["Explain an Exp(B) in plain words for your variable and unit", "Check your APA paragraph against the SPSS table you paste", "List what a reviewer will ask about your cut-off"])) +
 card('<div class="lbl">Then you</div>' + checks(["Check every OR and CI against Variables in the Equation", "Check odds wording: never “times more likely”", "Keep the Syntax file as proof"])) + "</div>")

d.std("Project 6.4", "Public data · hands-on", "Project: Who needs a follow-up test?",
 '<div class="g64 mt-s fill" style="align-items:stretch">' +
 '<div class="card stack" style="padding:0;overflow:hidden"><div class="ph" style="height:270px;border-radius:0;background-image:url(../assets/photos/d4_task.jpg)"></div><div style="padding:34px 44px"><div class="lbl">The scenario</div><p>A clinic wants a simple rule: which women should be invited for a diabetes test? Build the model, then recommend a cut-off and justify it.</p><div class="lbl" style="margin-top:26px">Your data</div><div class="files"><div class="file"><span class="mono">pima_diabetes_raw.xlsx</span></div></div></div></div>' +
 card('<div class="lbl">Your tasks</div>' + steps(["Set impossible zeros as missing", "Run Binary Logistic with the six predictors", "Report fit, ORs and the classification table", "Compare cut-offs .50 and .30", "Write one APA paragraph and a half-page decision brief"])) + "</div>")

d.add("pink", '<div class="body"><div class="top"><span class="code">Recap</span><span>Part 06 · Logistic Regression</span></div><h1>What you can do now</h1><div class="g64 mt fill" style="align-items:stretch">' +
 card(checks(["Choose logistic regression for a yes/no outcome", "Read Exp(B), its CI and the model-fit tables", "Judge a model by sensitivity and specificity, not overall % alone", "Pick a cut-off that matches the decision"])) +
 '<div class="card" style="display:flex;flex-direction:column;justify-content:space-between;background:#1E3A8A;border-color:#1E3A8A;color:#fff"><div><div class="lbl" style="color:#F6D77A">Remember</div><p style="color:#fff;font-size:34px;font-weight:400;line-height:1.35">The model gives a probability. <b>People</b> choose the cut-off, and that choice is the decision.</p></div><div style="display:inline-block;align-self:flex-start;background:#fff;color:#1E1B2E;border:1px solid #E6E7EC;border-radius:999px;padding:14px 30px;font-size:28px">Questions? DMs are open</div></div></div></div>')
d.save("06b Logistic Regression.html")
