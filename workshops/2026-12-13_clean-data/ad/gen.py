import subprocess
head = open('ad_missing.html').read().split('<body>')[0]
def panel(title, rows, mx, cards, fmt):
    r = "".join(f'<div class="row"><div class="n">{n}</div><div class="b"><i class="{"h" if h else ""}" style="width:{max(v/mx*100,3):.0f}%"></i></div><div class="v {"h" if h else ""}">{fmt(v)}</div></div>' for n,v,h in rows)
    c = "".join(f'<div class="{cl}"><b>{a}</b><span>{b}</span></div>' for a,b,cl in cards)
    return f'<div class="panel"><h4>{title}</h4>{r}<div class="big">{c}</div></div>'
def page(name, en, ar, pnl, tag_en, tag_ar, hsize=60):
    def side(cls, kick, h1, p, d1, d2, tag, idd, hs):
        return f'''<div class="ad {cls}" id="{idd}"><div class="l"><div class="kick">{kick}</div><h1 style="font-size:{hs}px">{h1}</h1><div class="tl"><b>Best AI Tools for Data Analysis</b><br><span>SPSS and Claude: which one is accurate?</span></div><p>{p}</p>
<div class="pills"><div class="pill">{d1}</div><div class="pill hot">{d2}</div></div><div class="logo"><b>@</b>mrym_data<span></span></div></div>
<div class="r">{pnl}<div class="shade"></div><div class="tag">{tag}</div><div class="who"><div class="nm"><b>Maryam Alburai</b><i>Senior Data Analyst</i></div><img class="me" src="me.jpg"></div></div></div>'''
    html = head + "<body>" + side("", "FREE LIVE WORKSHOP · ONLINE", en[0], en[1], "Sun 13 Dec · 8:00 PM KSA", "Free · 60 min", tag_en, "en", hsize) + '<div style="height:40px"></div>' \
         + side("ar", "ورشة مجانية مباشرة · أونلاين", ar[0], ar[1], "الأحد 13 ديسمبر · 8:00 م بتوقيت الرياض", "مجانية · 60 دقيقة", tag_ar, "ar", 66) + "</body></html>"
    open(f'ad_{name}.html','w').write(html)
    js = open('shot.js').read().replace('ad.html', f'ad_{name}.html').replace('ad_${id}', f'ad_{name}_${{id}}')
    open('s.js','w').write(js); subprocess.run(['node','s.js'], check=True)

page("outliers",
 ("Delete the extremes,<br><em>or check them first?</em>", "For MSc &amp; PhD researchers: flag outliers in SPSS with a boxplot, z-scores and Mahalanobis, decide case by case, then use Claude to check and report it."),
 ("تحذف المتطرف،<br><em>أو تفحصه أول؟</em>", "لطلاب الماجستير والدكتوراه: اكتشف القيم المتطرفة في SPSS بالرسم والأرقام، وقرّر حالة حالة، ثم استخدم Claude ليراجعها معك ويكتبها."),
 panel("HIGHEST INSULIN VALUES · μU/mL", [("Highest",846,1),("2nd",744,1),("3rd",680,1),("4th",600,1),("Median",125,0)], 846,
       [("24","values above the fence 360.6",""),("0.56","r without them (was 0.58)","c")], str),
 "Insulin: 24 values beyond the fence", "الإنسولين: 24 قيمة فوق الحد", 56)
page("zeros",
 ("Is zero a value,<br><em>or a blank?</em>", "For MSc &amp; PhD researchers: find impossible zeros in SPSS, set them as missing, see how every mean changes, then use Claude to check and report it."),
 ("الصفر قيمة،<br><em>أو خانة فاضية؟</em>", "لطلاب الماجستير والدكتوراه: اكتشف الأصفار المستحيلة في SPSS، وعرّفها كقيم مفقودة، وشوف كيف يتغير كل متوسط، ثم استخدم Claude ليراجعها معك ويكتبها."),
 panel("ZEROS PER COLUMN · OF 768", [("Insulin",374,1),("SkinThickness",227,1),("BloodPressure",35,0),("BMI",11,0),("Glucose",5,0)], 374,
       [("79.8","mean insulin with zeros",""),("155.5","zeros set as missing","c")], str),
 "652 impossible zeros", "652 صفر مستحيل", 64)
page("dups",
 ("Same patient,<br><em>counted twice?</em>", "For MSc &amp; PhD researchers: find duplicate cases in SPSS by ID and by values, compare copies that disagree, then use Claude to check and report it."),
 ("نفس المريضة،<br><em>محسوبة مرتين؟</em>", "لطلاب الماجستير والدكتوراه: اكتشف الحالات المكررة في SPSS بالرقم وبالقيم، وقارن النسخ المختلفة، ثم استخدم Claude ليراجعها معك ويكتبها."),
 panel("EXTRA ROWS · TRAINING COPY OF THE FILE", [("Exact copy",6,1),("Conflicting",3,1),("New ID",2,0)], 6,
       [("779","rows in the practice file",""),("768","after removing 11","c")], str),
 "11 duplicate rows to find", "11 صف مكرر تكتشفه", 64)
