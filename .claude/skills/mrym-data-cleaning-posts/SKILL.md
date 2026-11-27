---
name: mrym-data-cleaning-posts
description: >
  The @mrym_data method for teaching data cleaning and research-data quality in Arabic: one small problem per post,
  shown as BEFORE → AFTER tables taken from the same real, public file, with the flawed cells marked, 2–3 short
  numbered notes, a one-line Gulf-Arabic verdict, and a tweet ≤ 280 characters. Use this skill whenever the user wants
  a post, carousel, tweet, slide, Excel sheet or course lesson that explains a data problem (zeros as missing values,
  outliers, implausible values, row inconsistency, mean vs median, real sample size, cleaning log, duplicates, coding
  errors…), wants to continue the "DATA · CLEANING" series, or wants material for the SPSS / Claude course — even if they
  only say "سوي بوست عن…", "نفس أسلوب التنظيف", "فكرة جديدة للسلسلة" or "درس للكورس".
---

# @mrym_data · أسلوب شرح تنظيف البيانات

The audience is Arabic-speaking researchers and postgraduate students. They trust content they can **verify**, and they
remember content that shows **one** problem on **real** data. Everything below serves those two facts.

## The method (لماذا ينجح)

1. **One problem per post.** A post that explains zeros *and* outliers teaches neither. If an idea has two parts, make two posts.
2. **Same real file, before and after.** Use one public dataset for the whole series (default: Pima Indians Diabetes, 768 cases)
   so the reader sees the *same rows* change. Never invent rows or numbers — compute every figure from the file and
   re-check it before rendering. Show case numbers so anyone can find the row.
3. **Show where the flaw is, don't just say it.** In the BEFORE table, the problematic cells are pink with a rust outline and a
   numbered badge; the numbered notes below refer to the same numbers.
4. **The AFTER table shows a decision, not a deletion.** Prefer recode-to-NA or a flag column (`Outlier · kept`, `⚑ verify`)
   over deleting. The series' core message: cleaning is documented decisions.
5. **Careful wording.** Unusual ≠ wrong. Write «يستحق مراجعة المصدر» for rare-but-possible values (e.g. age 22 with 8
   pregnancies), «مستبعد طبياً» for extreme values, and reserve «مستحيل/خطأ» for things that truly cannot happen
   (BP = 0 in a living person, Glucose = 0 when Insulin was measured).
6. **Verdict line in light Gulf Arabic**, short, with a contrast: «الصفر هنا مو قيمة.. هو قياس ناقص»،
   «القيمة المتطرفة لا تُحذف تلقائياً»، «اقرأ الصف مو العمود بس»، «التنظيف اللي ما يُوثَّق كأنه ما صار».
7. **Table text stays English** (column names, NA, bands) like real software output; explanations are Arabic.

## Workflow

1. **Pick the problem** and say it in one sentence. Check `references/series.md` — ideas 01–07 already exist with verified numbers.
2. **Compute the numbers** from the data with pandas (or Excel formulas) and pick 5–8 rows that show the problem clearly
   (include 1–2 normal rows for contrast, e.g. values just under a threshold).
3. **Write the spec** (JSON, format below) and render with `scripts/render_post.py`.
4. **Look at the PNG** before sending: nothing overlapping the footer, verdict centred, badges inside cells.
5. **Write the tweet** (format below) and count characters.
6. If the user wants Excel or a course lesson, read `references/excel_and_course.md`.

## Visual identity

- Canvas 1600×2000 (4:5). Background `#f6f7fc` with a faint 64px grid and soft blue/pink glows.
- Header: `@mrym_data` (Inter 800, navy `#1f2a8a`) left; `DATA · CLEANING · NN` (letter-spaced grey `#8a90a8`) right.
- Title: white pill, IBM Plex Sans Arabic 700 ~80px; the key words `قبل وبعد` highlighted with a gold `#f2d86b` underline-bar.
- BEFORE band grey `#8a90a8`, AFTER band navy `#1f2a88`. Problem cells pink `#f8e1dc` + rust text/outline `#9a3412`.
  Changed/flagged cells cream `#faf0c8` bold. Muted values `#b4b9cc`. Key takeaway chip gold.
- Footer: `Pima Indians Diabetes Database · بيانات عامة منشورة`.
- Fonts: Inter + IBM Plex Sans Arabic (+ JetBrains Mono only for code). If missing, install them before rendering.

## Spec format for `scripts/render_post.py`

```json
{
  "num": 2,
  "title_html": "القيم المتطرفة <span class=\"hl\">قبل وبعد</span>",
  "verdict_html": "القيمة المتطرفة <span>لا تُحذف تلقائياً</span>",
  "before": {"band": "BEFORE · Insulin sorted ↓", "right": "sorted · 394 values",
             "head": ["", "Glucose", "Insulin"],
             "rows": [[["14","id"], ["189","bad ring"], ["<n>1</n>846","bad ring"]]]},
  "after":  {"band": "AFTER · flagged, not deleted", "right": "IQR fence = 361",
             "head": ["", "Glucose", "Insulin", "Flag"],
             "rows": [[["14","id"], ["189",""], ["846","fix"], ["Outlier · kept","fix sm"]]]},
  "notes": [["846 أعلى من الوسيط (125) بحوالي 7 مرات", "وفي العمود 24 قيمة فوق الحد 361"]],
  "widths": ["96px", null, null]
}
```
Cell classes: `id`, `bad`, `bad ring`, `fix`, `mute`, `l` (left-align), `sm` (smaller). `<n>1</n>` inserts a numbered badge.
Run: `python3 scripts/render_post.py spec.json out.png` (needs node + playwright; it auto-scales content to fit).
Variants: `--mode before_after` (no notes) and `--mode flaw` (BEFORE + notes only) for two-image posts.

## Tweet format (≤ 280 chars, one image)

```
<الخلاصة كجملة جذب> 👇

<الرقم الأساسي من الملف، سطر أو سطران>
<لماذا هي مشكلة / ماذا يعني>

<القرار أو الحل في سطر>

#تنظيف_البيانات #تحليل_البيانات
```

## Things that went wrong before (avoid)

- Two-tone verdict lines split to both sides of the canvas → keep `.verdict` a centred block.
- Arabic next to code like `count()` flips order (bidi) → write «دالة count» without parentheses inside Arabic text.
- Long chip rows overlapping the footer → fewer chips, or let the renderer's auto-zoom shrink content.
- Counting the same value twice in a cleaning log (Glucose 0 is already inside "0 → NA") → say «ضمن الـ652».
