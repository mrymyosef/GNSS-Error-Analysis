// Builds an editable Word version of the fellowship profile (Arabic, right-to-left).
// Usage: node build_profile_docx.js <out.docx>
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType,
  ShadingType, BorderStyle, AlignmentType, LevelFormat, PageBreak, ImageRun,
  HeadingLevel, VerticalAlign,
} = require('docx');

const FONT = 'Arial';
const NAVY = '152B68', MUT = '5B6478', SOFT = 'F3F5FA', LINE = 'D5DAE6';
const W = 9638; // A4 text width at 2 cm margins (DXA)

// Split text into Arabic and Latin runs so each gets the right direction.
function runs(text, o = {}) {
  const parts = text.split(/([A-Za-z0-9@][A-Za-z0-9 .,'&’:/()²@+\-]*[A-Za-z0-9)²%]|[A-Za-z0-9])/g).filter(Boolean);
  return parts.map(t => {
    const latin = /[A-Za-z0-9]/.test(t) && !/[؀-ۿ]/.test(t);
    return new TextRun({
      text: t, font: FONT, size: o.size || 24, sizeComplexScript: o.size || 24,
      bold: o.bold, boldComplexScript: o.bold, color: o.color,
      rightToLeft: !latin,
    });
  });
}
const P = (text, o = {}) => new Paragraph({
  bidirectional: true, children: runs(text, o),
  spacing: { before: o.before ?? 0, after: o.after ?? 120, line: o.line ?? 320 },
  keepNext: o.keepNext,
});
const H1 = text => new Paragraph({
  heading: HeadingLevel.HEADING_1, bidirectional: true,
  children: runs(text, { size: 36, bold: true, color: NAVY }),
});
const H2 = text => new Paragraph({
  heading: HeadingLevel.HEADING_2, bidirectional: true,
  children: runs(text, { size: 28, bold: true, color: NAVY }),
});
const LI = (text, ref = 'bul', o = {}) => new Paragraph({
  bidirectional: true, numbering: { reference: ref, level: 0 },
  children: runs(text, o), spacing: { after: 80, line: 320 },
});
const BR = () => new Paragraph({ children: [new PageBreak()] });

const border = { style: BorderStyle.SINGLE, size: 4, color: LINE };
const borders = { top: border, bottom: border, left: border, right: border };
function table(widths, header, rows) {
  const cell = (content, w, head) => new TableCell({
    width: { size: w, type: WidthType.DXA }, borders,
    shading: { fill: head ? NAVY : SOFT, type: ShadingType.CLEAR, color: 'auto' },
    margins: { top: 90, bottom: 90, left: 120, right: 120 },
    verticalAlign: VerticalAlign.CENTER,
    children: (Array.isArray(content) ? content : [content]).map((t, i) =>
      P(t, { size: head ? 22 : (i ? 18 : 21), bold: head || (i === 0 && content.length > 1),
             color: head ? 'FFFFFF' : (i ? MUT : undefined), after: 0, line: 280 })),
  });
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: widths, visuallyRightToLeft: true,
    rows: [new TableRow({ tableHeader: true, children: header.map((h, i) => cell(h, widths[i], true)) }),
      ...rows.map(r => new TableRow({ cantSplit: true, children: r.map((c, i) => cell(c, widths[i], false)) }))],
  });
}

const photo = fs.readFileSync(path.join(__dirname, 'me.jpg'));
const img = size => new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: 'jpg', data: photo, transformation: { width: size, height: size } })] });

const bags = [
  ['الحقيبة 1 · أساليب جودة البيانات', 'نظّف: بيانات تعتمد عليها', 'تعرف المشكلة قبل أن تغيّر النتيجة',
    ['أنواع البيانات ومستويات القياس، وتعريف المتغيرات في SPSS', 'المكرر والمفقود (كود 999) والقيم المستحيلة', 'القيم المتطرفة: خطأ إدخال أم حالة حقيقية؟', "ثبات المقياس: Cronbach's Alpha", 'سجل التنظيف وقائمة الفحص قبل التحليل', 'Claude: يقترح خطة التنظيف، وأنت تراجعها']],
  ['الحقيبة 2 · أدوات استكشاف البيانات', 'استكشف: اسأل بياناتك', 'تعرف ما في بياناتك قبل أي حكم',
    ['من سؤال البحث إلى التحليل المناسب', 'الوصف: Frequencies و Descriptives', 'دمج الملفات، و Recode و Compute و Visual Binning', 'Select Cases و Split File', 'شكل التوزيع وانتشاره: Explore', 'العلاقات: Pearson أو Spearman']],
  ['الحقيبة 3 · تصوير البيانات', 'صوّر: رسم يشرح نفسه', 'تختار الرسم الصحيح وتتجنب الرسم المضلل',
    ['أي رسم يناسب متغيرك؟ Bar أم Histogram', 'Chart Builder في SPSS', 'قراءة Histogram و Boxplot و Scatterplot', 'الرسوم المضللة: المحور المقطوع وأربعة فخاخ أخرى', 'رسوم مقارنة المجموعات، وتنسيق الشكل بأسلوب APA', 'رسم واحد لصاحب القرار']],
  ['الحقيبة 4 · آليات صنع القرار', 'قرّر: من الرقم إلى القرار', 'تقرأ النتيجة بدقة، وتحوّلها إلى توصية',
    ['فرق حقيقي أم صدفة؟ وكم حجمه', 'مقارنة المجموعات: Compare Means و Crosstabs', 'التنبؤ بقيمة: الانحدار الخطي البسيط والمتعدد', 'التنبؤ بنعم أو لا: الانحدار اللوجستي', 'فصل النتائج وجداوله بأسلوب APA', 'موجز قرار في صفحة، ومطابقة نص Claude مع المخرجات']],
];

const body = [
  // cover
  P('مسودة للمراجعة', { size: 18, color: MUT, after: 600 }),
  P('الملف التعريفي', { size: 24, color: MUT, after: 120 }),
  new Paragraph({ heading: HeadingLevel.TITLE, bidirectional: true, children: runs('زمالة تحليل البيانات مع Claude', { size: 60, bold: true, color: NAVY }) }),
  P('Data Analysis Fellowship · SPSS & Claude', { size: 24, color: MUT, after: 200 }),
  P('نظّف · استكشف · صوّر · قرّر', { size: 32, bold: true, color: NAVY, after: 600 }),
  img(200),
  P('مريم البرعي', { size: 28, bold: true, before: 300, after: 40 }),
  P('Senior Data Analyst', { size: 22, color: MUT }),
  BR(),

  H1('التعريف بالزمالة'),
  P('زمالة تحليل البيانات مع Claude برنامج تطبيقي يأخذ المشارك من ملف البيانات الخام إلى نتائج مفسَّرة وتوصيات تدعم القرار، باستخدام SPSS في التحليل، و Claude كمساعد في التخطيط والشرح والكتابة.'),
  P('فكرة الزمالة الأساسية: الأداة تحسب، والباحث يراجع. لذلك لا يقف التدريب عند «كيف أشغّل التحليل»، بل يكمل إلى «كيف أتأكد أن ما حُسب صحيح» قبل أن يدخل الرسالة.'),
  P('يتعلم المشارك على ملفات عامة حقيقية، وينهي كل حقيبة بمشروع تطبيقي، ثم يختم الزمالة بمشروع تخرج يحلل فيه ملفاً كاملاً ويكتب نتائجه بأسلوب APA.'),

  H1('أهداف الزمالة'),
  ...['تمكين الباحث من تجهيز ملف بياناته في SPSS: تعريف المتغيرات، وتنظيفها، وإعادة بنائها.', 'اختيار طريقة التحليل المناسبة لسؤال البحث أو العمل ونوع البيانات.', 'التأكد من أن البيانات تناسب طريقة التحليل قبل تطبيقها، وقراءة النتيجة وحجم الفرق.', 'توثيق كل تعديل على البيانات في سجل تنظيف يمكن الرجوع إليه.', 'استخدام Claude في التخطيط والشرح والكتابة، مع مراجعة كل مخرج قبل اعتماده.', 'كتابة فقرات النتائج وجداولها بأسلوب APA جاهزة للرسالة والنشر.', 'تحويل النتائج إلى توصيات واضحة تدعم صاحب القرار.'].map(t => LI(t)),

  H1('مميزات الزمالة'),
  ...['منهجية تطبيقية تجمع بين الحقائب التدريبية، وورش العمل المباشرة، ومشروع التخرج.', 'أربع خطوات بنفس ترتيب عمل الباحث: نظّف، استكشف، صوّر، قرّر.', 'ملف بيانات واحد يرافق المشارك في كل الحقائب، فيرى أثر كل خطوة على النتيجة.', 'تمارين إضافية على ملفات عامة من Kaggle في نهاية كل حقيبة.', 'ورش متخصصة في تنظيف البيانات: القيم المفقودة، والمتطرفة، والأصفار المستحيلة، والمكررة.', 'جزء خاص بـ Claude: ماذا تطلب منه، وماذا تراجع بعده.', 'ملفات جاهزة للتحميل: البيانات، والعروض، والمشاريع، وقالب سجل التنظيف.'].map(t => LI(t)),
  BR(),

  H1('مخرجات الزمالة'),
  ...['شهادة إتمام زمالة تحليل البيانات مع Claude بعد استيفاء جميع المتطلبات.', 'مشاريع تطبيقية في كل حقيبة، يحتفظ بها المشارك كنماذج لعمله.', 'ملف SPSS جاهز للتحليل مع سجل تنظيف موثّق.', 'فصل نتائج مع جداول APA من مشروع التخرج.', 'رسوم جاهزة للرسالة والعرض، ونموذجا انحدار (خطي ولوجستي) مع موجز قرار من صفحة واحدة.', 'قائمة مراجعة يطبقها المشارك على أي نتيجة يكتبها بمساعدة Claude.'].map(t => LI(t)),

  H1('الفئات المستهدفة'),
  ...['طلاب الماجستير والدكتوراه في مرحلة تحليل بيانات الرسالة.', 'الباحثون في المجالات الصحية والتربوية والاجتماعية.', 'أعضاء هيئة التدريس والمشرفون الراغبون في مراجعة تحليلات طلابهم.', 'الموظفون الذين يحللون بيانات الاستبيانات في جهات عملهم.', 'من يستخدم Claude أو أدوات الذكاء الاصطناعي في التحليل ويريد طريقة منظمة لمراجعة مخرجاتها.'].map(t => LI(t)),

  H1('شروط القبول'),
  ...['الدراسة في مرحلة الدراسات العليا، أو العمل على بحث أو مشروع فيه بيانات.', 'جهاز عليه برنامج SPSS (أي إصدار حديث).', 'حساب في Claude لجزء الذكاء الاصطناعي.', 'تعبئة نموذج التسجيل وسداد الرسوم وفق آلية السداد المعتمدة.'].map((t, i) => P(`${i + 1}. ${t}`, { after: 80 })),
  BR(),

  H1('الخطة الدراسية'),
  H2('المرحلة الأولى: الدراسة النظرية والتطبيقية'),
  table([3000, 6638], ['الحقيبة', 'الاسم'], [['الحقيبة 1', 'نظّف: بيانات تعتمد عليها'], ['الحقيبة 2', 'استكشف: اسأل بياناتك'], ['الحقيبة 3', 'صوّر: رسم يشرح نفسه'], ['الحقيبة 4', 'قرّر: من الرقم إلى القرار']]),
  H2('المرحلة الثانية: ورش العمل ومشروع التخرج'),
  table([6638, 3000], ['النشاط', 'العدد'], [['ورش تنظيف البيانات', '4 ورش'], ['ورشة Claude: اسأل ثم راجع', '1 ورشة'], ['لقاء خبير', '1 لقاء'], ['مشروع التخرج', '1 مشروع']]),

  H1('المرحلة الأولى: الحقائب التدريبية'),
  P('4 حقائب · مخرج كل حقيبة هو مدخل الحقيبة التالية', { color: MUT }),
  table([1900, 3338, 2400, 2000], ['الحقيبة', 'ماذا يتعلم المشارك', 'المشروع التطبيقي', 'المخرج'], [
    [['نظّف', 'أساليب جودة البيانات'], 'تعريف البيانات في SPSS، وكشف المكرر والمفقود والمستحيل والمتطرف، وثبات المقياس', 'تنظيف ملف الاستبيان', 'ملف نظيف وسجل تنظيف'],
    [['استكشف', 'أدوات استكشاف البيانات'], 'الوصف، ودمج الملفات وإعادة بنائها، وشكل التوزيع، والعلاقات', 'ملف واحد من أربعة أجزاء', 'ملف مدمج ووصف للعينة'],
    [['صوّر', 'تصوير البيانات'], 'اختيار الرسم المناسب، وقراءته، وتجنب الرسم المضلل، وتنسيقه بأسلوب APA', 'الدخل والنوم والرفاه', 'ثلاثة رسوم جاهزة للرسالة والعرض'],
    [['قرّر', 'آليات صنع القرار'], 'مقارنة المجموعات وحجم الفرق، ونماذج التنبؤ، وتحويل النتيجة إلى توصية', 'من يستفيد ومن يتعثر؟ وتكاليف التأمين (خطي) والإصابة بالسكري (لوجستي)', 'نموذجا انحدار، وفصل نتائج APA وموجز قرار'],
  ]),
  BR(),

  H1('محتوى الحقائب'),
  ...bags.flatMap(([k, h, m, items], bi) => [
    P(k, { size: 20, color: MUT, before: bi ? 240 : 0, after: 40, keepNext: true }),
    H2(h),
    P(m, { color: MUT, after: 100, keepNext: true }),
    ...items.map((t, i) => P(`${i + 1}. ${t}`, { after: 80 })),
    ...(bi === 1 ? [BR()] : []),
  ]),
  BR(),

  H1('المرحلة الثانية: ورش العمل'),
  P('مباشرة عبر Zoom · تُسجَّل وتتاح للمشاركين', { color: MUT }),
  table([2700, 5138, 1800], ['الورشة', 'السؤال الذي تجيب عنه', 'المدة'], [
    ['القيم المفقودة', 'تحذف الناقص، أو تفهمه؟ ومتى يضلّلك التعويض بالمتوسط؟', '35 إلى 45 د'],
    ['القيم المتطرفة', 'نحذف القيمة أم نبقيها؟ وكيف نقرر؟', 'تُحدَّد'],
    ['الأصفار المستحيلة', 'متى يكون الصفر قيمة مفقودة مكتوبة كرقم؟', 'تُحدَّد'],
    ['القيم المكررة', 'كيف نكتشف الصف المكرر ونتأكد قبل حذفه؟', 'تُحدَّد'],
    ['Claude: اسأل ثم راجع', 'ماذا تطلب من Claude، وماذا تراجع بعده قبل أن تعتمد النتيجة؟', 'تُحدَّد'],
    ['لقاء خبير', 'أخطاء التحليل التي تتكرر في الرسائل، مع أسئلة وأجوبة', 'تُحدَّد'],
  ]),

  H1('مشروع التخرج'),
  P('مشروع التخرج هو التطبيق العملي لكل ما تعلمه المشارك: يأخذ ملف بيانات عام كاملاً، وينقله من الخام إلى فصل نتائج.'),
  ...['تنظيف الملف مع سجل تنظيف لكل تعديل', 'اختيار طريقة التحليل المناسبة للبيانات', 'فقرة Methods تصف ما تم بالضبط', 'فصل نتائج مع جداول APA وحجم الفرق', 'موجز قرار بالتوصيات وحدودها', 'مراجعة موثّقة لكل ما ساعد فيه Claude'].map(t => LI(t)),
  P('يُعرض المشروع في جلسة ختامية، ويُقيَّم وفق نظام التقييم.', { color: MUT, before: 120 }),
  BR(),

  H1('متطلبات اجتياز الزمالة'),
  P('يشترط لمنح شهادة إتمام الزمالة استيفاء المتطلبات الآتية:', { bold: true }),
  ...['إكمال الحقائب التدريبية الأربع وتسليم مشاريعها.', 'حضور ورش العمل المباشرة أو مشاهدة تسجيلها.', 'اجتياز التقييمات القصيرة المقررة خلال البرنامج.', 'تنفيذ مشروع التخرج وعرضه في الجلسة الختامية.', 'الالتزام بأخلاقيات البيانات: لا بيانات شخصية لمشاركين حقيقيين في التمارين أو المشروع.'].map(t => LI(t)),

  H1('نظام التقييم'),
  P('يُمنح المشارك شهادة الإتمام بعد استيفاء متطلبات التقييم وفق العناصر والأوزان الآتية:'),
  table([1000, 6138, 2500], ['م', 'عنصر التقييم', 'النسبة'], [
    ['1', 'مشاريع الحقائب الأربع', '30%'], ['2', 'ورش العمل والتطبيقات', '20%'], ['3', 'التقييمات القصيرة', '15%'], ['4', 'مشروع التخرج', '35%'],
  ]),
  BR(),

  H1('المدربة'),
  img(160),
  P('مريم البرعي', { size: 30, bold: true, color: NAVY, before: 200, after: 40 }),
  P('Maryam Alburai · Senior Data Analyst', { size: 22, color: MUT, after: 200 }),
  P('محللة بيانات أولى، تعمل مع طلاب الدراسات العليا على تحليل بيانات رسائلهم.'),
  P('قدّمت ورشة «Analyse Your Data with Confidence Using SPSS & Claude» مع كرسي الإيسيسكو لأخلاقيات الذكاء الاصطناعي في جامعة التقنية والعلوم التطبيقية (10 نوفمبر 2026).'),
  H2('للتواصل'),
  table([3000, 6638], ['', ''].map((_, i) => i ? 'الرابط' : 'القناة'), [['الكورس', 'spss-maryam.pages.dev'], ['المشاريع', 'github.com/mrymyosef'], ['حساباتي', '@mrym_data']]),
];

const numLevel = fmt => [{ level: 0, format: fmt, text: fmt === LevelFormat.BULLET ? '■' : '%1.', alignment: AlignmentType.START,
  style: { paragraph: { indent: { left: 0, right: 500, hanging: 360 } }, run: { color: NAVY, font: FONT } } }];
const doc = new Document({
  creator: 'مريم البرعي', title: 'زمالة تحليل البيانات مع Claude',
  styles: {
    default: { document: { run: { font: FONT, size: 24 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', next: 'Normal', run: { font: FONT, size: 60, bold: true, color: NAVY }, paragraph: { bidirectional: true, spacing: { before: 0, after: 160 }, keepNext: true } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: FONT, size: 36, bold: true, color: NAVY }, paragraph: { bidirectional: true, spacing: { before: 360, after: 160 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: FONT, size: 28, bold: true, color: NAVY }, paragraph: { bidirectional: true, spacing: { before: 200, after: 80 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: [
    { reference: 'bul', levels: numLevel(LevelFormat.BULLET) },
  ] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } },
    children: body,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok', b.length); });
