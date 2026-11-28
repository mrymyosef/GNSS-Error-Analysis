from kit import *
import pandas as pd, numpy as np

df = pd.read_csv('/home/user/GNSS-Error-Analysis/diabetes_cleaning/code_posts/diabetes.csv')
Z = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
for c in Z: df.loc[df[c] == 0, c] = np.nan
ins = df.Insulin.dropna()
Q1, MED, Q3 = 76.25, 125.0, 190.0; FENCE = 360.625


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

