# Series 01–07 · verified numbers (Pima, n = 768)

Case numbers are 1-based (file row); pandas index = case − 1.

| # | Idea | Key numbers | Rows used |
|---|---|---|---|
| 01 | Zeros = hidden missing | Insulin 0 in 374 (48.7%), Skin 227, BP 35, BMI 11, Glucose 5; total 652 zeros; rows with ≥1 zero 376; mean Insulin 79.8 → 155.5 | cases 1–8 |
| 02 | Outliers (IQR) | Insulin n=394, Q1 76.25, Q3 190, upper fence 360.625, 24 above, median 125, max 846 (case 14, Glucose 189) | 14, 229, 248, 585, 410, 287, 297 (360), 55 (342) |
| 03 | Implausible | Skin max 99 (case 580), next 63; BP < 40 in 4 rows: 24 (598), 30 (19), 30 (126), 38 (600); IQR BP 64–80, Skin 22–36 | 2, 4, 7, 19, 126, 580, 598, 600 |
| 04 | Row consistency | case 183: Glucose 0 with Insulin 23 → NA; case 732: Age 22, 8 pregnancies → verify | 180–183, 730–733 |
| 05 | Mean vs median | Insulin mean 155.5, SD 118.8, median 125, IQR 76–190, skew 2.17, 37% above mean; other skews < 0.7 | variable table |
| 06 | Real sample size | n after 0→NA: Glucose 763, BP 733, Skin 541, Insulin 394, BMI 757; complete on all 5 = 392 (51.0%); funnel 768→763→752→724→532→392 | variable table |
| 07 | Cleaning log | 652 → NA · 24 outliers kept + flagged · 5 implausible to verify · 1 Glucose→NA (already in 652) · 1 verify · final 392 | 1, 3, 8, 14, 183, 580 |

Dataset: Smith J.W. et al. (1988), Proc. Symp. Comput. Appl. Med. Care, 261–265 (UCI / NIDDK).
Column names: Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age, Outcome.
