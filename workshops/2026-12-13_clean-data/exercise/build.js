const pptxgen = require('/tmp/claude-0/work/deck/node_modules/pptxgenjs');
const pres = new pptxgen(); pres.layout = 'LAYOUT_16x9'; pres.title = 'تمرين الورشة · المهام المطلوبة'; pres.author = '@mrym_data';
const NAVY='1F2A88', INK='141A3A', GREY='5B6275', GOLD='F2D86B', CREAM='FBF1C7', LINE='DFE2EE', ORANGE='C2551A', BG='FFFFFF';
const R = { rtlMode: true, align: 'right', isTextBox: true, fontFace: 'Arial', margin: 0 };
function base(title, eyebrow) {
  const s = pres.addSlide(); s.background = { color: BG };
  if (eyebrow) s.addText(eyebrow, { x: 0.5, y: 0.3, w: 9, h: 0.3, fontSize: 12, bold: true, color: ORANGE, ...R });
  s.addText(title, { x: 0.5, y: 0.6, w: 9, h: 0.6, fontSize: 28, bold: true, color: INK, ...R });
  s.addText('@mrym_data', { x: 0.5, y: 5.2, w: 2, h: 0.25, fontSize: 9, bold: true, color: NAVY, fontFace: 'Arial', isTextBox: true, margin: 0 });
  return s;
}
function task(s, y, num, text, path, h) {
  h = h || 0.78;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y, w: 9, h, rectRadius: 0.08, fill: { color: 'F6F7FC' }, line: { color: LINE, width: 0.75 } });
  s.addShape(pres.shapes.OVAL, { x: 8.95, y: y + (h - 0.4) / 2, w: 0.4, h: 0.4, fill: { color: NAVY } });
  s.addText(num, { x: 8.95, y: y + (h - 0.4) / 2, w: 0.4, h: 0.4, fontSize: 11, bold: true, color: 'FFFFFF', align: 'center', valign: 'middle', fontFace: 'Arial', isTextBox: true, margin: 0 });
  s.addText(text, { x: 2.3, y: y + 0.06, w: 6.5, h: h * 0.55, fontSize: 14, bold: true, color: INK, ...R, valign: 'middle' });
  s.addText(path, { x: 2.3, y: y + h * 0.58, w: 6.5, h: h * 0.34, fontSize: 10, color: GREY, fontFace: 'Arial', align: 'right', isTextBox: true, margin: 0, valign: 'middle' });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.65, y: y + 0.14, w: 1.45, h: h - 0.28, rectRadius: 0.06, fill: { color: CREAM }, line: { color: 'F0DA8A', width: 0.75 } });
  s.addText('إجابتك', { x: 0.65, y: y + 0.14, w: 1.45, h: h - 0.28, fontSize: 10, color: GREY, align: 'center', valign: 'middle', fontFace: 'Arial', isTextBox: true, margin: 0 });
}
function axis(eyebrow, title, items, note) {
  const s = base(title, eyebrow);
  const h = items.length > 5 ? 0.6 : 0.74, gap = items.length > 5 ? 0.08 : 0.14;
  items.forEach((t, i) => task(s, 1.4 + i * (h + gap), t[0], t[1], t[2], h));
  if (note) s.addText(note, { x: 0.5, y: 4.85, w: 9, h: 0.3, fontSize: 10, italic: true, color: ORANGE, ...R });
  return s;
}

// 1 title
let s = pres.addSlide(); s.background = { color: NAVY };
s.addText('تمرين الورشة', { x: 0.6, y: 1.3, w: 8.8, h: 0.9, fontSize: 44, bold: true, color: 'FFFFFF', ...R });
s.addText('المهام المطلوبة · خطوة بخطوة', { x: 0.6, y: 2.2, w: 8.8, h: 0.6, fontSize: 24, color: GOLD, ...R });
s.addText('نظّف بياناتك قبل التحليل: SPSS و Claude · الأحد 13 ديسمبر 2026', { x: 0.6, y: 3.2, w: 8.8, h: 0.4, fontSize: 14, color: 'C9CEE6', ...R });
s.addText('@mrym_data', { x: 0.6, y: 5.0, w: 3, h: 0.3, fontSize: 11, bold: true, color: GOLD, fontFace: 'Arial', isTextBox: true, margin: 0 });

// 2 before you start
s = base('قبل ما تبدأ', 'التجهيز');
[['1', 'افتح ملف البيانات diabetes_data.xlsx في SPSS', 'File > Import Data > Excel'],
 ['2', 'احفظ نسخة باسم جديد، وخلّ الملف الأصلي كما هو', 'File > Save As'],
 ['3', 'في كل نافذة اضغط Paste بدل OK، واحفظ ملف الـ Syntax', 'هذا الملف هو سجل التنظيف'],
 ['4', 'حل المهام بالترتيب، لأن كل محور يبني على اللي قبله', '768 حالة · 10 أعمدة · CaseID رقم كل حالة']].forEach((t, i) => {
  const y = 1.4 + i * 0.86;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.5, y, w: 9, h: 0.74, rectRadius: 0.08, fill: { color: 'F6F7FC' }, line: { color: LINE, width: 0.75 } });
  s.addShape(pres.shapes.OVAL, { x: 8.95, y: y + 0.17, w: 0.4, h: 0.4, fill: { color: NAVY } });
  s.addText(t[0], { x: 8.95, y: y + 0.17, w: 0.4, h: 0.4, fontSize: 11, bold: true, color: 'FFFFFF', align: 'center', valign: 'middle', fontFace: 'Arial', isTextBox: true, margin: 0 });
  s.addText(t[1], { x: 0.8, y: y + 0.06, w: 8.0, h: 0.4, fontSize: 15, bold: true, color: INK, ...R, valign: 'middle' });
  s.addText(t[2], { x: 0.8, y: y + 0.44, w: 8.0, h: 0.25, fontSize: 10, color: GREY, fontFace: 'Arial', align: 'right', isTextBox: true, margin: 0 }); });

axis('المحور 1', 'لماذا الملف الجاهز ليس جاهزاً', [
  ['1.1', 'احسب متوسط Insulin كما هو في الملف', 'Analyze > Descriptive Statistics > Descriptives'],
  ['1.2', 'ما أقل قيمة في Insulin؟ وهل هي ممكنة طبياً؟', 'Descriptives > Options > Minimum']]);
axis('المحور 2', 'القيم المفقودة المكتوبة صفر', [
  ['2.1', 'كم حالة قيمة Insulin فيها صفر؟', 'Analyze > Descriptive Statistics > Frequencies'],
  ['2.2', 'وكم صفر في SkinThickness و BloodPressure و BMI و Glucose؟', 'Frequencies'],
  ['2.3', 'عرّف الصفر كقيمة مفقودة في الأعمدة الخمسة', 'Variable View > Missing > Discrete missing values = 0'],
  ['2.4', 'احسب متوسط Insulin وعدد القيم الفعلية من جديد', 'Descriptives > Mean, N']]);
axis('المحور 3', 'القيم المتطرفة: نحذف أم نبقي؟', [
  ['3.1', 'ما الوسيط وأعلى قيمة في Insulin؟', 'Analyze > Descriptive Statistics > Explore'],
  ['3.2', 'كم قيمة في Insulin أكبر من 361؟', 'Data > Select Cases > If: Insulin > 361'],
  ['3.3', 'الحالة صاحبة أعلى Insulin: كم قيمة Glucose فيها؟', 'Data > Sort Cases (Insulin, Descending)'],
  ['3.4', 'قرّر: تحذفها أم تعلّمها؟ واكتب السبب في سجل التنظيف', 'Transform > Compute: ins_outlier = (Insulin > 361)']]);
axis('المحور 4', 'فحص الاتساق بين الأعمدة', [
  ['4.1', 'كم حالة Glucose فيها 0 بينما Insulin أكبر من 0؟ وما رقمها؟', 'Data > Select Cases > If: Glucose = 0 & Insulin > 0'],
  ['4.2', 'كم حالة عمرها 22 أو أقل، ومسجّل لها 7 مرات حمل أو أكثر؟', 'Data > Select Cases > If: Age <= 22 & Pregnancies >= 7'],
  ['4.3', 'لكل حالة: قيمة مفقودة، أم تستحق مراجعة المصدر؟', 'اكتب القرار في سجل التنظيف']],
  'المحور 4 يُحل على القيم الخام، قبل تعريف الصفر كقيمة مفقودة.');
axis('المحور 5', 'ماذا تطلب من Claude، وماذا تراجع بعده', [
  ['5.1', 'هل ذكر Claude الأعمدة الخمسة اللي فيها أصفار مستحيلة؟', 'نعم أو لا'],
  ['5.2', 'هل المجموع اللي ذكره 652 قيمة؟', 'نعم أو لا'],
  ['5.3', 'في الأوامر اللي كتبها: هل حذف أي قيمة متطرفة؟', 'المطلوب: لا يحذف'],
  ['5.4', 'في فقرة المنهجية: هل عدد الحالات 392، وليس 768؟', 'نعم أو لا']],
  'الطلب: «أي أعمدة فيها قيم مستحيلة طبياً؟ اكتب أوامر SPSS تعرّفها كمفقودة بدون حذف، وفقرة منهجية مختصرة.»');
axis('المحور 6', 'سجل التنظيف وحجم العينة', [
  ['6.1', 'كم حالة مكتملة في الأعمدة الخمسة بعد التنظيف؟', 'Transform > Compute: nmiss = NMISS(Glucose, BloodPressure, SkinThickness, Insulin, BMI)'],
  ['6.2', 'كم نسبتها من 768؟', 'Analyze > Descriptive Statistics > Frequencies (nmiss)'],
  ['6.3', 'عبّ سجل التنظيف: الخطوة، والمتغير، والعدد، والقرار، والسبب', 'احفظ ملف الـ Syntax مع السجل']]);

// log template slide
s = base('سجل التنظيف: عبّه أثناء الورشة', 'نموذج');
const H = ['السبب', 'القرار', 'العدد', 'المتغير', 'الخطوة'];
const rows = [H.map(t => ({ text: t, options: { bold: true, color: 'FFFFFF', fill: { color: NAVY }, align: 'right', rtlMode: true } })),
  ['لا يمكن أن يكون صفراً', 'قيمة مفقودة', '374', 'Insulin', 'مثال: الأصفار'].map(t => ({ text: t, options: { italic: true, fill: { color: CREAM }, align: 'right', rtlMode: true } }))];
for (let i = 0; i < 5; i++) rows.push(['', '', '', '', ''].map(t => ({ text: t, options: { fill: { color: 'FFFFFF' } } })));
s.addTable(rows, { x: 0.5, y: 1.4, w: 9, colW: [2.6, 1.6, 1.0, 1.6, 2.2], fontSize: 12, fontFace: 'Arial', rowH: 0.42, border: { type: 'solid', color: LINE, pt: 0.75 }, valign: 'middle', color: INK });

// close
s = pres.addSlide(); s.background = { color: NAVY };
s.addText('خلصت؟', { x: 0.6, y: 1.6, w: 8.8, h: 0.9, fontSize: 40, bold: true, color: 'FFFFFF', ...R });
s.addText('قارن أرقامك مع المدرّبة، واحتفظ بملف الـ Syntax وسجل التنظيف.', { x: 0.6, y: 2.6, w: 8.8, h: 0.6, fontSize: 18, color: GOLD, ...R });
s.addText('@mrym_data', { x: 0.6, y: 5.0, w: 3, h: 0.3, fontSize: 11, bold: true, color: GOLD, fontFace: 'Arial', isTextBox: true, margin: 0 });
pres.writeFile({ fileName: 'workshop_tasks.pptx' }).then(() => console.log('ok'));
