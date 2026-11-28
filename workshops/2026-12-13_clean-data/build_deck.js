const pptxgen = require('pptxgenjs');
const { applyTheme } = require('/root/.claude/skills/synced/f4900ab4-c82e-457b-982f-a99807a0ce34_779cc1eb-0006-40b4-8ece-d1654ec033c6/pptx/scripts/apply_theme.js');
const IMG = '/home/user/GNSS-Error-Analysis/diabetes_cleaning/twitter/';
const THEME = { name: 'mrym_data light', headFontFace: 'Arial', bodyFontFace: 'Arial',
  colors: { dk1: '141A3A', lt1: 'FFFFFF', dk2: '1F2A88', lt2: 'F6F7FC', accent1: '1F2A88', accent2: 'F2D86B', accent3: 'E0712B',
    accent4: '9A3412', accent5: 'F8E1DC', accent6: '8A90A8', hlink: '1F2A88', folHlink: '5B6275' } };
const pres = new pptxgen(); pres.layout = 'LAYOUT_16x9';
pres.theme = { headFontFace: 'Arial', bodyFontFace: 'Arial' };
pres.title = 'نظّف بياناتك قبل التحليل'; pres.author = '@mrym_data';
const C = pres.SchemeColor;
const NAVY = C.accent1, GOLD = C.accent2, ORANGE = C.accent3, RUST = C.accent4, PINK = C.accent5, GREY = C.accent6, INK = C.text1, BG = C.background2;
const R = { rtlMode: true, align: 'right', isTextBox: true };

pres.defineSlideMaster({ title: 'CONTENT', background: { color: 'F6F7FC' },
  objects: [
    { text: { text: '@mrym_data', options: { x: 0.4, y: 5.2, w: 2.5, h: 0.3, fontSize: 10, bold: true, color: '1F2A88', margin: 0 } } },
    { placeholder: { options: { name: 'title', type: 'title', x: 0.5, y: 0.3, w: 9.0, h: 0.75, fontSize: 30, bold: true, color: '141A3A', align: 'right', rtlMode: true, valign: 'middle', margin: 0 }, text: '' } } ],
  slideNumber: { x: 9.2, y: 5.2, w: 0.4, h: 0.3, fontSize: 10, color: '8A90A8' } });
pres.defineSlideMaster({ title: 'DARK', background: { color: '1F2A88' },
  objects: [ { text: { text: '@mrym_data', options: { x: 0.4, y: 5.15, w: 2.5, h: 0.3, fontSize: 11, bold: true, color: 'F2D86B', margin: 0 } } } ] });

let n = 0;
function content(title, notes, section) {
  const s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: section });
  s.addText(title, { placeholder: 'title' }); if (notes) s.addNotes(notes); return s;
}
function card(s, x, y, w, h, fill) { s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: fill || C.background1 }, line: { color: 'E1E4EE', width: 0.75 }, shadow: { type: 'outer', color: '1F2A88', opacity: 0.08, blur: 6, offset: 2, angle: 90 } }); }
function stat(s, x, y, w, num, label, color, fill) { card(s, x, y, w, 1.55, fill);
  s.addText(num, { x, y: y + 0.12, w, h: 0.85, fontSize: 44, bold: true, color: color || NAVY, align: 'center', isTextBox: true, margin: 0 });
  s.addText(label, { x: x + 0.15, y: y + 0.98, w: w - 0.3, h: 0.45, fontSize: 13, color: INK, align: 'center', rtlMode: true, isTextBox: true, margin: 0 }); }
function circle(s, x, y, t, fill) { s.addShape(pres.shapes.OVAL, { x, y, w: 0.42, h: 0.42, fill: { color: fill || NAVY } });
  s.addText(String(t), { x, y, w: 0.42, h: 0.42, fontSize: 14, bold: true, color: C.background1, align: 'center', valign: 'middle', isTextBox: true, margin: 0 }); }
function step(s, x, y, w, k, head, body, fill) { card(s, x, y, w, 0.95, fill); circle(s, x + w - 0.6, y + 0.27, k);
  s.addText([{ text: head, options: { bold: true, fontSize: 15, color: INK, breakLine: true } }, { text: body, options: { fontSize: 13, color: '5B6275' } }],
    { x: x + 0.2, y: y + 0.1, w: w - 0.95, h: 0.75, ...R, valign: 'middle', margin: 0 }); }
function postImg(s, file, x) { s.addImage({ path: IMG + file, x: x ?? 0.45, y: 1.1, w: 3.2, h: 4.0, rounding: false }); }

// ===== 1 Title
pres.addSection({ title: 'الافتتاح' });
let s = pres.addSlide({ masterName: 'DARK', sectionTitle: 'الافتتاح' });
s.addText('ورشة مجانية · Zoom · 60 دقيقة', { x: 0.6, y: 0.7, w: 8.8, h: 0.4, fontSize: 14, color: 'C9CEE6', ...R, margin: 0 });
s.addText([{ text: 'نظّف بياناتك ', options: { color: 'FFFFFF' } }, { text: 'قبل', options: { color: '141A3A', highlight: 'F2D86B' } }, { text: ' التحليل', options: { color: 'FFFFFF' } }],
  { x: 0.6, y: 1.3, w: 8.8, h: 1.2, fontSize: 48, bold: true, ...R, margin: 0 });
s.addText('SPSS و Claude', { x: 0.6, y: 2.5, w: 8.8, h: 0.7, fontSize: 30, bold: true, color: 'F2D86B', ...R, margin: 0 });
s.addText('ملف حقيقي واحد · 768 حالة · كل رقم نتحقق منه', { x: 0.6, y: 3.4, w: 8.8, h: 0.5, fontSize: 16, color: 'FFFFFF', ...R, margin: 0 });
s.addText('الأحد 13 ديسمبر 2026', { x: 0.6, y: 4.6, w: 8.8, h: 0.4, fontSize: 13, color: 'C9CEE6', ...R, margin: 0 });
s.addNotes('رحّبي بالحضور. عرّفي بنفسك في جملة. الورشة 60 دقيقة، والأسئلة في آخر 5 دقائق. كل الأمثلة على ملف عام: Pima Indians Diabetes Database (768 حالة).');

// ===== 2 Agenda
s = content('وش راح نشتغل عليه؟', 'استعرضي المحاور بسرعة. كل محور مشكلة واحدة وحلها في SPSS.', 'الافتتاح');
const ag = [['لماذا الملف الجاهز ليس جاهزاً', '5'], ['القيم المفقودة المكتوبة صفر', '10'], ['القيم المتطرفة: نحذف أم نبقي؟', '10'], ['فحص الاتساق بين الأعمدة', '10'], ['ماذا تطلب من Claude، وماذا تراجع بعده', '15'], ['سجل التنظيف، ثم الأسئلة', '10']];
ag.forEach(([t, m], i) => { const col = i < 3 ? 1 : 0, row = i % 3; const x = 0.5 + col * 4.6, y = 1.3 + row * 1.2;
  card(s, x, y, 4.4, 1.0); circle(s, x + 3.8, y + 0.29, i + 1);
  s.addText(t, { x: x + 1.0, y: y + 0.15, w: 2.65, h: 0.7, fontSize: 14, bold: true, color: INK, ...R, valign: 'middle', margin: 0 });
  s.addText(m + ' د', { x: x + 0.15, y: y + 0.3, w: 0.8, h: 0.4, fontSize: 13, color: ORANGE, bold: true, align: 'center', isTextBox: true, margin: 0 }); });

// ===== 3 Why
pres.addSection({ title: '1 · الملف الجاهز' });
s = content('الملف «جاهز».. والبرنامج ما يحذّرك', 'افتحي الملف في SPSS، ثم Descriptives لعمود Insulin. قولي: البرنامج يقول المتوسط 79.8 ولا يعطينا أي تحذير. اسألي الحضور: هل تثقون بهذا الرقم؟', '1 · الملف الجاهز');
stat(s, 5.6, 1.4, 3.9, '79.8', 'متوسط Insulin في Descriptives', NAVY);
card(s, 0.5, 1.4, 4.8, 2.9);
s.addText([{ text: 'هل تثق بهذا الرقم؟', options: { bold: true, fontSize: 20, color: INK, breakLine: true } },
  { text: ' ', options: { fontSize: 8, breakLine: true } },
  { text: 'البرنامج يحسب أي رقم تعطيه إياه.', options: { fontSize: 15, color: INK, breakLine: true } },
  { text: 'المراجعة علينا نحن.', options: { fontSize: 15, color: ORANGE, bold: true } }], { x: 0.75, y: 1.6, w: 4.3, h: 2.5, ...R, valign: 'top', margin: 0 });
s.addText('Analyze ← Descriptive Statistics ← Descriptives', { x: 5.6, y: 3.15, w: 3.9, h: 0.4, fontSize: 11, color: GREY, align: 'center', isTextBox: true, margin: 0 });

// ===== 4 Zeros problem
pres.addSection({ title: '2 · الأصفار' });
s = content('الصفر هنا مو قيمة.. هو قياس ناقص', 'رتّبي عمود Insulin تصاعدياً فتظهر الأصفار. Insulin = 0 في 374 حالة من 768. باقي الأعمدة: SkinThickness 227، BloodPressure 35، BMI 11، Glucose 5. المجموع 652.', '2 · الأصفار');
postImg(s, '01_post.png');
stat(s, 6.2, 1.25, 3.3, '374', 'صف قيمة Insulin فيه صفر (48.7%)', RUST, 'FFFFFF');
const zz = [['SkinThickness', '227'], ['BloodPressure', '35'], ['BMI', '11'], ['Glucose', '5']];
card(s, 3.95, 1.25, 2.05, 3.85);
s.addText('أصفار في أعمدة أخرى', { x: 4.05, y: 1.35, w: 1.85, h: 0.45, fontSize: 12, bold: true, color: INK, ...R, margin: 0 });
zz.forEach(([v, k], i) => { s.addText([{ text: k, options: { bold: true, color: RUST, fontSize: 20, breakLine: true } }, { text: v, options: { fontSize: 11, color: '5B6275' } }],
  { x: 4.05, y: 1.85 + i * 0.75, w: 1.85, h: 0.7, align: 'center', isTextBox: true, margin: 0 }); });
stat(s, 6.2, 3.0, 3.3, '652', 'قيمة مكتوبة صفر وهي ناقصة', NAVY, 'FFFFFF');

// ===== 5 Zeros solution
s = content('الحل: نعرّف الصفر كقيمة مفقودة', 'Variable View ← عمود Missing ← Discrete missing values = 0. أعيدي Descriptives: المتوسط 155.5 و n = 394. هذا محور الصورة رقم 01.', '2 · الأصفار');
step(s, 4.9, 1.3, 4.6, 1, 'Variable View', 'افتح عرض المتغيرات');
step(s, 4.9, 2.4, 4.6, 2, 'عمود Missing', 'Discrete missing values');
step(s, 4.9, 3.5, 4.6, 3, 'اكتب 0', 'ثم أعد Descriptives');
stat(s, 0.5, 1.3, 2.0, '79.8', 'قبل', GREY);
stat(s, 2.65, 1.3, 2.0, '155.5', 'بعد · n = 394', NAVY, 'FAF0C8');
s.addText('المتوسط تضاعف تقريباً بخطوة وحدة', { x: 0.5, y: 3.15, w: 4.15, h: 0.5, fontSize: 15, bold: true, color: ORANGE, ...R, margin: 0 });
s.addText('المسار مكتوب من المعرفة بالبرنامج، يُجرَّب قبل الورشة', { x: 0.5, y: 4.55, w: 4.15, h: 0.4, fontSize: 10, color: GREY, ...R, margin: 0 });

// ===== 6 Outliers
pres.addSection({ title: '3 · المتطرفة' });
s = content('القيم المتطرفة: نحذف أم نبقي؟', 'Explore ← Boxplot لعمود Insulin. الوسيط 125، أعلى قيمة 846. بقاعدة IQR: 24 قيمة فوق 361. تنبيه: حد Boxplot في SPSS قد يختلف قليلاً بسبب طريقة حساب الربيعيات.', '3 · المتطرفة');
postImg(s, '02_post.png');
stat(s, 3.95, 1.25, 1.75, '125', 'الوسيط', NAVY);
stat(s, 5.85, 1.25, 1.75, '846', 'أعلى قيمة', RUST);
stat(s, 7.75, 1.25, 1.75, '24', 'فوق الحد 361', NAVY, 'FAF0C8');
card(s, 3.95, 3.0, 5.55, 2.05);
s.addText([{ text: 'الحالة 14: Insulin = 846', options: { bold: true, fontSize: 16, color: INK, breakLine: true } },
  { text: 'ومعها Glucose = 189', options: { fontSize: 15, color: INK, breakLine: true } },
  { text: 'يعني ممكن مريض حقيقي، مو خطأ إدخال', options: { fontSize: 15, bold: true, color: ORANGE } }], { x: 4.2, y: 3.15, w: 5.1, h: 1.75, ...R, valign: 'middle', margin: 0 });

// ===== 7 Outlier decision
s = content('قبل الحذف.. نسأل', 'الرسالة: القيمة المتطرفة لا تُحذف تلقائياً. نعلّمها بعمود جديد، ونحلّل مع وبدون (Sensitivity analysis)، ونوثّق القرار.', '3 · المتطرفة');
[['خطأ إدخال؟', 'نصحّحه من المصدر، أو نحوّله إلى قيمة مفقودة'], ['مريض حقيقي؟', 'نحتفظ به ونعلّمه بعمود جديد'], ['ما نقدر نحسم؟', 'نحلّل مع القيمة وبدونها (Sensitivity analysis)']].forEach(([h, b], i) => {
  const x = 6.55 - i * 3.0; card(s, x, 1.4, 2.85, 2.6); circle(s, x + 2.25, 1.6, i + 1);
  s.addText(h, { x: x + 0.2, y: 2.15, w: 2.45, h: 0.5, fontSize: 18, bold: true, color: NAVY, ...R, margin: 0 });
  s.addText(b, { x: x + 0.2, y: 2.7, w: 2.45, h: 1.1, fontSize: 14, color: INK, ...R, valign: 'top', margin: 0 }); });
s.addText([{ text: 'القيمة المتطرفة ', options: { color: INK } }, { text: 'لا تُحذف تلقائياً', options: { color: ORANGE } }], { x: 0.5, y: 4.3, w: 9.0, h: 0.6, fontSize: 22, bold: true, align: 'center', rtlMode: true, isTextBox: true, margin: 0 });

// ===== 8 Consistency
pres.addSection({ title: '4 · الاتساق' });
s = content('كل عمود سليم.. والصف لا', 'الحالة 732: عمر 22 و8 مرات حمل، وباقي 134 حالة بعمر 22 أو أقل قيمها من 0 إلى 4: تستحق مراجعة المصدر، لا خطأ. الحالة 183: Glucose = 0 مع Insulin = 23. الحل: Data ← Select Cases بشرط يربط عمودين. طبّقي الشرط على القيم الخام قبل تعريف الصفر كمفقود.', '4 · الاتساق');
postImg(s, '04_post.png');
card(s, 3.95, 1.25, 5.55, 1.75);
s.addText([{ text: 'الحالة 732: عمر 22 مع 8 مرات حمل', options: { bold: true, fontSize: 16, color: INK, breakLine: true } },
  { text: 'غير معتاد وليس مستحيلاً', options: { fontSize: 14, color: '5B6275', breakLine: true } },
  { text: 'يستحق مراجعة المصدر', options: { fontSize: 15, bold: true, color: NAVY } }], { x: 4.2, y: 1.35, w: 5.1, h: 1.55, ...R, valign: 'middle', margin: 0 });
card(s, 3.95, 3.15, 5.55, 1.9, 'F8E1DC');
s.addText([{ text: 'الحالة 183: Glucose = 0 مع Insulin = 23', options: { bold: true, fontSize: 16, color: INK, breakLine: true } },
  { text: 'تحليل الدم أُجري، فالصفر هنا خانة لم تُعبّأ', options: { fontSize: 14, color: '5B6275', breakLine: true } },
  { text: 'Glucose ← قيمة مفقودة', options: { fontSize: 15, bold: true, color: RUST } }], { x: 4.2, y: 3.25, w: 5.1, h: 1.7, ...R, valign: 'middle', margin: 0 });

// ===== 9 Claude divider
pres.addSection({ title: '5 · Claude' });
s = pres.addSlide({ masterName: 'DARK', sectionTitle: '5 · Claude' });
s.addText('المحور 5 · 15 دقيقة', { x: 0.6, y: 1.2, w: 8.8, h: 0.4, fontSize: 14, color: 'C9CEE6', ...R, margin: 0 });
s.addText([{ text: 'الأداة تحسب وترتّب،', options: { color: 'FFFFFF', breakLine: true } }, { text: 'والباحث ', options: { color: 'FFFFFF' } }, { text: 'يتأكد', options: { color: '141A3A', highlight: 'F2D86B' } }],
  { x: 0.6, y: 1.8, w: 8.8, h: 1.8, fontSize: 40, bold: true, ...R, margin: 0 });
s.addText('ماذا تطلب من Claude، وماذا تراجع بعده', { x: 0.6, y: 3.8, w: 8.8, h: 0.5, fontSize: 18, color: 'F2D86B', ...R, margin: 0 });
s.addNotes('نعرض لقطات مجهّزة، ثم تجربة حية قصيرة لو سمح الوقت. لا نقول «Claude أخطأ» إلا إذا ظهر ذلك فعلاً في التجربة المصوّرة.');

// ===== 10 Prompts
s = content('ثلاثة طلبات.. وماذا نراجع بعد كل واحد', 'اعرضي لقطة الرد المجهّزة لكل طلب، ثم أشيري إلى رقم المراجعة. لو الرقم مختلف، هذا بالضبط ما نعلّمه: نراجع قبل أن نعتمد.', '5 · Claude');
const pr = [['أي أعمدة في هذا الملف فيها قيم مستحيلة طبياً لازم تُعامل كمفقودة؟', 'هل ذكر الإنسولين وسُمك الجلد والضغط؟ وهل المجموع 652؟'],
  ['اكتب لي Syntax في SPSS يعرّف الصفر كقيمة مفقودة، ويعلّم القيم المتطرفة بدون حذفها', 'هل يحذف شيئاً؟ وهل عدد القيم المتطرفة قريب من 24؟'],
  ['اكتب فقرة Methods مختصرة من خطواتي، ولخّصها كسجل تنظيف', 'هل عدد الحالات بعد التنظيف 392، وليس 768؟']];
pr.forEach(([q, c], i) => { const y = 1.2 + i * 1.3; card(s, 0.5, y, 9.0, 1.15); circle(s, 8.9, y + 0.36, i + 1);
  s.addText([{ text: 'الطلب', options: { bold: true, color: NAVY, fontSize: 11, breakLine: true } }, { text: q, options: { color: INK } }], { x: 4.3, y: y + 0.1, w: 4.4, h: 0.95, fontSize: 13, ...R, valign: 'middle', margin: 0 });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 0.65, y: y + 0.15, w: 3.45, h: 0.85, rectRadius: 0.08, fill: { color: 'FAF0C8' }, line: { color: 'FAF0C8' } });
  s.addText([{ text: 'راجع', options: { bold: true, color: ORANGE, fontSize: 11, breakLine: true } }, { text: c, options: { color: INK } }], { x: 0.75, y: y + 0.15, w: 3.25, h: 0.85, fontSize: 12, ...R, valign: 'middle', margin: 0 }); });

// ===== 11 Four questions
s = content('أربعة أسئلة بعد أي نتيجة', 'هذه الأسئلة تنفع مع أي أداة، مو بس Claude.', '5 · Claude');
[['المفقود دخل في الحساب كأصفار؟', 'مثل 79.8 بدل 155.5'], ['الاختبار اختير بعد معرفة نوع المتغير؟', 'كمّي، ترتيبي، أو فئوي'], ['أرقام النص تطابق الجدول؟', 'كل رقم في الفقرة موجود في المخرجات'], ['n هو العدد بعد التنظيف؟', '392 وليس 768']].forEach(([h, b], i) => {
  const col = i % 2, row = Math.floor(i / 2); const x = 5.0 - col * 4.5, y = 1.3 + row * 1.85;
  card(s, x, y, 4.3, 1.65); circle(s, x + 3.7, y + 0.25, i + 1);
  s.addText(h, { x: x + 0.2, y: y + 0.2, w: 3.35, h: 0.75, fontSize: 16, bold: true, color: INK, ...R, valign: 'top', margin: 0 });
  s.addText(b, { x: x + 0.2, y: y + 1.0, w: 3.9, h: 0.45, fontSize: 13, color: '5B6275', ...R, margin: 0 }); });

// ===== 12 Log
pres.addSection({ title: '6 · السجل والأسئلة' });
s = content('سجل التنظيف: كل قرار مكتوب', 'في كل نافذة اضغطي Paste واحفظي ملف الـ Syntax: هذا هو السجل. عبّي ورقة سجل التنظيف مع الحضور.', '6 · السجل والأسئلة');
const rows = [['الخطوة', 'القاعدة', 'العدد', 'القرار'], ['0 ← مفقود', '5 أعمدة', '652', 'قيمة مفقودة'], ['متطرفة', 'Insulin فوق 361', '24', 'مُبقاة ومعلَّمة'], ['مستبعدة', 'Skin 99 · BP أقل من 40', '5', 'مراجعة المصدر'], ['اتساق', 'Glucose 0 مع Insulin', '1', 'قيمة مفقودة'], ['اتساق', 'عمر 22 · 8 حمل', '1', 'مراجعة المصدر'], ['العينة النهائية', 'مكتملة في 5 أعمدة', '392', 'من 768']]
  .map((r, i) => r.slice().reverse().map((t, j) => ({ text: t, options: { bold: i === 0 || i === 6, color: i === 0 ? 'FFFFFF' : '141A3A', fill: { color: i === 0 ? '1F2A88' : (i === 6 ? 'FAF0C8' : (i % 2 ? 'FFFFFF' : 'F6F7FC')) }, align: 'right', rtlMode: true } })));
s.addTable(rows, { x: 0.5, y: 1.25, w: 9.0, colW: [2.0, 1.1, 3.4, 2.5], fontSize: 13, rowH: 0.42, border: { type: 'solid', color: 'E1E4EE', pt: 0.75 }, valign: 'middle' });
s.addText([{ text: 'التنظيف اللي ما يُوثَّق ', options: { color: INK } }, { text: 'كأنه ما صار', options: { color: ORANGE } }], { x: 0.5, y: 4.45, w: 9.0, h: 0.5, fontSize: 20, bold: true, align: 'center', rtlMode: true, isTextBox: true, margin: 0 });

// ===== 13 Sample size
s = content('كم حالة تبقى فعلاً للتحليل؟', 'الملف 768 حالة، والمكتملة في الأعمدة الخمسة 392 فقط. نذكر العددين في Methods.', '6 · السجل والأسئلة');
postImg(s, '06_post.png');
stat(s, 6.95, 1.3, 2.55, '768', 'حالة في الملف', GREY);
stat(s, 4.0, 1.3, 2.75, '392', 'حالة مكتملة · 51%', NAVY, 'FAF0C8');
card(s, 4.0, 3.1, 5.5, 1.9);
s.addText([{ text: 'في قسم Methods نكتب العددين:', options: { bold: true, fontSize: 15, color: INK, breakLine: true } },
  { text: 'الكلي في الملف، والمُحلَّل بعد التنظيف', options: { fontSize: 14, color: '5B6275', breakLine: true } },
  { text: 'حجم العينة الحقيقي يُعرف بعد التنظيف', options: { fontSize: 15, bold: true, color: ORANGE } }], { x: 4.25, y: 3.2, w: 5.05, h: 1.7, ...R, valign: 'middle', margin: 0 });

// ===== 14 Close
s = pres.addSlide({ masterName: 'DARK', sectionTitle: '6 · السجل والأسئلة' });
s.addText('أسئلتكم', { x: 0.6, y: 1.0, w: 8.8, h: 1.0, fontSize: 48, bold: true, color: 'FFFFFF', ...R, margin: 0 });
s.addText('ملف التمرين وورقة سجل التنظيف تصلكم بعد الورشة', { x: 0.6, y: 2.2, w: 8.8, h: 0.5, fontSize: 18, color: 'F2D86B', ...R, margin: 0 });
s.addText('احفظ المنشور وشاركه مع أصدقائك', { x: 0.6, y: 3.3, w: 8.8, h: 0.5, fontSize: 16, color: 'FFFFFF', ...R, margin: 0 });
s.addText('#بحث_طبي', { x: 0.6, y: 3.8, w: 8.8, h: 0.4, fontSize: 14, color: 'C9CEE6', ...R, margin: 0 });
s.addNotes('آخر 5 دقائق للأسئلة. ذكّري أن التسجيل ينزل على يوتيوب بعد يوم.');

// ===== Appendix
pres.addSection({ title: 'ملحق' });
s = content('ملحق: Mean أم Median؟', 'لو سأل أحد عن الجدول الوصفي: Insulin ملتوي (Skewness 2.17)، المتوسط 155.5 والوسيط 125، و37% فقط من الحالات فوق المتوسط. نكتب median (IQR): 125 (76–190).', 'ملحق');
postImg(s, '05_post.png');
stat(s, 6.95, 1.3, 2.55, '155.5', 'المتوسط', GREY);
stat(s, 4.0, 1.3, 2.75, '125', 'الوسيط', NAVY, 'FAF0C8');
card(s, 4.0, 3.1, 5.5, 1.9);
s.addText([{ text: 'الالتواء (Skewness) = 2.17', options: { bold: true, fontSize: 15, color: INK, breakLine: true } },
  { text: 'نكتب في الجدول: median (IQR)', options: { fontSize: 14, color: '5B6275', breakLine: true } },
  { text: '125 (76–190)', options: { fontSize: 18, bold: true, color: ORANGE } }], { x: 4.25, y: 3.2, w: 5.05, h: 1.7, ...R, valign: 'middle', margin: 0 });
s = content('ملحق: مقبول حسابياً.. مستبعد طبياً', 'سُمك جلد 99 مم والقيمة اللي بعدها 63. ضغط انبساطي 24، و4 قراءات تحت 40، والمعتاد 64–80.', 'ملحق');
postImg(s, '03_post.png');
stat(s, 6.95, 1.3, 2.55, '99', 'سُمك جلد (مم)، اللي بعده 63', RUST);
stat(s, 4.0, 1.3, 2.75, '24', 'ضغط انبساطي، والمعتاد 64–80', RUST);
card(s, 4.0, 3.1, 5.5, 1.9);
s.addText([{ text: 'البرنامج ما يعتبرها خطأ', options: { bold: true, fontSize: 15, color: INK, breakLine: true } },
  { text: 'نعلّمها ⚑ ونرجع للمصدر قبل الاعتماد عليها', options: { fontSize: 14, color: '5B6275', breakLine: true } },
  { text: 'سليم برمجياً مو بالضرورة سليم طبياً', options: { fontSize: 15, bold: true, color: ORANGE } }], { x: 4.25, y: 3.2, w: 5.05, h: 1.7, ...R, valign: 'middle', margin: 0 });

(async () => { await pres.writeFile({ fileName: 'workshop_deck.pptx' }); await applyTheme('workshop_deck.pptx', THEME); console.log('ok'); })();
