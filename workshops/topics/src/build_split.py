from simple import *
from taskkit import make

# ---------------- 03 · Zeros deck ----------------
d = Deck("Data Cleaning · Zeros")
simple_cover(d, "Impossible\nZeros", "Some zeros are real values. Others mean “not measured”. Tell them apart before you calculate anything.", "Data Cleaning · Zeros", "zeros")
idea(d, "1", "Spot it", "A zero that isn’t a value", [("652 zeros in five columns", "Glucose, BP, skinfold, insulin, BMI"), ("Insulin = 0 in 374 rows", "48.7% of the file"), ("0 here means “not measured”", "Nobody alive has a BP of 0")], "zeros")
s = d.new(); header(s, "2", "Think first", "Not every zero is wrong")
stat(s, MX, TOP, 400, 220, "111", "women with 0 pregnancies · a real value, keep it", color="navy")
stat(s, MX, TOP + 244, 400, 220, "500", "Outcome = 0 · means “no diabetes”, keep it", color="navy")
card(s, MX + 424, TOP, 840, 464); label(s, MX + 456, TOP + 30, 700, "Zeros that are impossible · count per column")
hbars(s, MX + 456, TOP + 76, 776, [("Insulin", 374), ("SkinThickness", 227), ("BloodPressure", 35), ("BMI", 11), ("Glucose", 5)], 374, gap=74, hot=lambda v: v > 100)
s.text(MX + 456, TOP + 430, 776, 26, "Ask for each column: can this measurement really be 0?", size=16, color="body")
big_change(d, "3", "Why it matters", "One step changes the mean", "79.8", "155.5", "mean insulin with the zeros", "zeros set as missing · n = 394",
           [("Nothing about the patients changed, ", {"weight": 700}), ("only how missing tests were coded.", {})], picture="zeros")
steps(d, "4", "Do it in SPSS", "Set 0 as missing", [("Open Variable View", "Tab at the bottom-left"), ("Click the Missing cell", "Only for the five clinical columns, not Pregnancies"),
      ("Discrete missing values: 0", "SPSS now leaves 0 out of every calculation"), ("Run Descriptives again", "Check the mean and the N")], result=("Result", "155.5", "mean insulin on 394 real values · was 79.8"))
idea(d, "5", "Report it", "Say it in one sentence", [("What you treated as missing", "Zeros in glucose, BP, skinfold, insulin, BMI"), ("How many values", "652 in total · insulin 374"), ("What you kept", "Pregnancies = 0 is a real value")], "log")
tasks(d, "Your turn", [("Count", " the zeros in each column"), ("Decide", " which columns can really be 0"), ("Set", " 0 as missing in the five clinical columns"),
      ("Compare", " the insulin mean before and after"), ("Write", " one sentence for Methods")], "The file with zeros set as missing, and one Methods sentence.")
d.build("03_Zeros", "Data Cleaning · Zeros")

# ---------------- 04 · Duplicates deck ----------------
d = Deck("Data Cleaning · Duplicates")
simple_cover(d, "Duplicate\nCases", "The same patient entered twice inflates your sample. Find the copies, compare them, then decide.", "Data Cleaning · Duplicates", "duplicates")
idea(d, "1", "Why it matters", "The same patient, twice", [("Inflates your n", "779 rows for 768 women"), ("Double-counts people", "Their values weigh twice"), ("Hides conflicts", "Which copy is right?")], "duplicates",
     note=[("Practice file: ", {"weight": 700}), ("a training copy of the public file with 11 duplicate rows added on purpose.", {})])
idea(d, "2", "Two kinds", "Same ID is not always the same record", [("Exact copy", "Same ID, same values · keep one"), ("Same ID, a value differs", "Case 77: BMI 32.6 or 42.6? · check the source"), ("Same values, new ID", "Cases 150 and 769 · likely double entry")], "sameid")
s = d.new(); header(s, "3", "In the practice file", "What you search on changes what you find")
for i, (n, c, colr) in enumerate([("779", "rows in the practice file", "navy"), ("9", "extra rows sharing an ID", "rust"), ("8", "extra rows with identical values (ID ignored)", "rust"), ("768", "rows after cleaning", "cream")]):
    x = MX + (i % 2) * 644; y = TOP + (i // 2) * 244
    stat(s, x, y, 620, 220, n, c, color="navy" if colr == "cream" else colr, fill="cream" if colr == "cream" else "card", border="cream" if colr == "cream" else "line")
steps(d, "4", "Do it in SPSS", "Identify Duplicate Cases", [("Data › Identify Duplicate Cases", "Define matching cases by: CaseID"), ("Keep the indicator", "PrimaryLast = 0 marks the extra copies"),
      ("Run it again on the values", "Match on all variables except CaseID"), ("Check every conflict", "Never delete before you compare the copies")], result=("Found", "9 + 2", "9 extra rows by ID, plus 2 copies with a new ID"))
idea(d, "5", "Decide", "Keep one, check the rest", [("6 exact copies", "Delete the extra copy"), ("3 conflicts (cases 77, 300, 455)", "Go back to the source"), ("2 copies with a new ID", "Check, then delete the new ID")], "decide")
tasks(d, "Your turn", [("Count", " the rows in the practice file"), ("Find", " duplicates by CaseID"), ("Find", " duplicates by values, ignoring CaseID"),
      ("List", " the 3 cases whose copies disagree"), ("Write", " the final n and log every decision")], "A clean file with 768 rows and a log of every deleted copy.")
d.build("04_Duplicates", "Data Cleaning · Duplicates")

# ---------------- Arabic task files + keys ----------------
Zs = [("1", "أين الأصفار؟", "صفر مو قيمة", [
        ("1", "كم صفر في Insulin؟", "Analyze › Descriptive Statistics › Frequencies", "374"),
        ("2", "كم صفر في الأعمدة الخمسة كلها؟", "Glucose · BloodPressure · SkinThickness · Insulin · BMI", "652"),
        ("3", "كم امرأة عدد مرات حملها 0؟ وهل هذا صفر صحيح؟", "Frequencies · Pregnancies", "111 · قيمة صحيحة")]),
      ("2", "المعالجة", "خطوة وحدة تغيّر المتوسط", [
        ("4", "متوسط Insulin مع الأصفار", "Descriptives", "79.8"),
        ("5", "متوسط Insulin بعد تعريف الصفر كقيمة مفقودة", "Variable View › Missing › 0 · Descriptives", "155.5"),
        ("6", "كم عدد القيم الفعلية (N) في Insulin بعد التعريف؟", "Descriptives › N", "394")])]
Ds = [("1", "اكتشاف التكرار", "نفس الحالة مرتين", [
        ("1", "كم صف في الملف التدريبي؟", "diabetes_practice", "779"),
        ("2", "كم صف إضافي يتكرر فيه CaseID؟", "Data › Identify Duplicate Cases · Match: CaseID", "9"),
        ("3", "كم صف إضافي قيمه متطابقة (بدون CaseID)؟", "Match: كل المتغيرات ما عدا CaseID", "8")]),
      ("2", "القرار", "راجع قبل ما تحذف", [
        ("4", "ما الحالات اللي نسختاها مختلفتان في قيمة؟", "قارن النسختين لكل CaseID مكرر", "77 · 300 · 455"),
        ("5", "الحالة 77: أكبر قيمة BMI مسجّلة لها", "Select Cases · CaseID = 77", "42.6"),
        ("6", "كم صف يبقى بعد التنظيف؟", "احذف النسخ الزائدة بعد المراجعة", "768")])]
DZ = ("الملف بعد تعريف الأصفار كقيم مفقودة، وجملة للمنهجية.", ["عدّيت الأصفار في كل عمود", "فرّقت بين الصفر الصحيح والمستحيل", "عرّفت الصفر كقيمة مفقودة", "قارنت المتوسط قبل وبعد", "كتبت جملة المنهجية"])
DD = ("ملف نظيف فيه 768 صفاً، وسجل لكل نسخة حذفتها.", ["عدّيت صفوف الملف", "بحثت بالـ CaseID", "بحثت بالقيم بدون CaseID", "راجعت النسخ المختلفة", "كتبت العدد النهائي في السجل"])
ZD = "نفس ملف الورشة:\ndiabetes_data\n768 حالة · 10 أعمدة\n\nالأصفار موجودة كما هي في الملف الأصلي."
DDt = "ملف تدريبي:\ndiabetes_practice\n779 صفاً\n\nنسخة من الملف العام أُضيف لها 11 صفاً مكرراً عمداً للتدريب."
for key in (False, True):
    sfx = "_KEY" if key else ""
    make("03_Tasks_Zeros" + sfx, "Zeros · الأصفار المستحيلة", "ملف المهام\nالأصفار المستحيلة", "فرّق بين الصفر الحقيقي والصفر اللي معناه «ما انقاس».", Zs, DZ, key, data_text=ZD)
    make("04_Tasks_Duplicates" + sfx, "Duplicates · القيم المكررة", "ملف المهام\nالقيم المكررة", "اكتشف الحالات المكررة، وراجعها، ثم قرّر.", Ds, DD, key, data_text=DDt)
