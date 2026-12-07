from kitc import *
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

d.std(L, "Step 7 · classification", "How often is the model right?",
 '<div class="g64 mt-s" style="align-items:start">' +
 '<div>' + spss("Classification Table · cut value .50", ["Observed", "Predicted: no", "Predicted: yes", "% correct"],
      [["No diabetes", "420", "55", "88.4"], ["Diabetes", "107", "142", "57.0"], ["Overall", "", "", "77.6"]], key=["57.0"]) + '</div>' +
 card('<div class="lbl">Two different rates</div><p><b>Specificity 88.4%</b>: of 475 without diabetes, 420 correctly predicted “no”.</p><p><b>Sensitivity 57.0%</b>: of 249 with diabetes, only 142 caught.</p><p class="muted" style="margin-top:14px">Overall 77.6% vs 65.6% by guessing.</p>') + "</div>" +
 note("At the default cut-off the model <b>misses 107 of 249</b> women with diabetes. Whether that is acceptable is a decision, not a statistic.", warn=True))

d.std(L, "From model to decision", "Choose the cut-off for the purpose",
 '<div class="g64 mt-s" style="align-items:start">' +
 tbl(["Cut-off", "Sensitivity", "Specificity", "Missed cases"],
     [[".50 (default)", "57.0%", "88.4%", "107"], [".40", "66.3%", "82.5%", "84"], [".30", "78.3%", "73.1%", "54"]], cls="tbl sm") +
 card('<div class="lbl">Screening</div><p>Missing a case is costly: lower the cut-off and accept more false alarms.</p><div class="lbl" style="margin-top:24px">Confirming</div><p>False alarms are costly: keep a higher cut-off.</p>') + "</div>" +
 '<div class="kv mt-s"><div><b>AUC = .84</b><span>95% CI .81 – .88 · ROC curve, all cut-offs at once</span></div></div>')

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
