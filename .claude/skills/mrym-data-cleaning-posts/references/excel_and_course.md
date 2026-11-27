# Excel version and SPSS / Claude course

## Excel (one workbook for the series)
- Sheets: `00_Index` (hyperlinks, key number per idea, colour key) · one sheet per idea · `Data_Raw` · `Data_Clean`.
- `Data_Clean` is formulas only: `=IF(Data_Raw!C2=0,"NA",Data_Raw!C2)`, flag columns
  (`Insulin_outlier = F2 > fence`, `Check_source = Skin > 80 OR BP < 40`, `Row_check` text), fence via `QUARTILE`.
- Each idea sheet mirrors the post: title, grey BEFORE band + table (INDEX formulas into Data_Raw), ↓, navy AFTER band,
  chip rows as text formulas, then «وين الخلل؟» with ringed cells and rich-text notes ①②③, verdict, source.
- Arial font, formulas not hardcoded values, recalc and check zero errors (xlsx skill), verify the numbers above.

## Course lesson template (SPSS + Claude)
1. **المشكلة**: the post image.
2. **SPSS (menus + syntax)**:
   - 01 `MISSING VALUES Glucose BloodPressure SkinThickness Insulin BMI (0).`
   - 02 `EXAMINE VARIABLES=Insulin /PLOT BOXPLOT /STATISTICS DESCRIPTIVES EXTREME.` + `COMPUTE` flag
   - 03 `DESCRIPTIVES` min/max + `COMPUTE check_source = SkinThickness > 80 OR BloodPressure < 40.`
   - 04 `COMPUTE` rule across columns — apply on raw values (after MISSING VALUES, `Glucose = 0` no longer tests true; or use `VALUE()`)
   - 05 `EXAMINE` → skewness, median, IQR
   - 06 `COMPUTE nmiss = NMISS(Glucose TO BMI).` + `FREQUENCIES`
   - 07 the commented .sps file itself is the cleaning log
   Note for teaching: SPSS percentiles (HAVERAGE / Tukey hinges) differ slightly from pandas/Excel, so the fence may not be exactly 360.6.
3. **Claude**: a ready prompt per problem + a verification habit (compare the answer with the known numbers 374 / 392 / 652).
4. **تمرين**: same file; the student must reproduce the number.
SPSS syntax written without SPSS available must be marked "untested — run once before class".
