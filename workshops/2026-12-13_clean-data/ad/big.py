from bs4 import BeautifulSoup
import subprocess
CSS = """<style>
.r2{position:absolute;right:0;top:0;width:500px;height:710px;background:linear-gradient(180deg,#1E3B8B 0%,#1E3B8B 55%,#14162E 100%)}
.ar .r2{right:auto;left:0}
.r2 .ph{position:absolute;left:90px;top:44px;width:320px;height:320px;border-radius:50%;object-fit:cover;border:7px solid #F6DA7A;box-shadow:0 18px 44px rgba(0,0,0,.4)}
.r2 .nm{position:absolute;left:0;right:0;top:388px;text-align:center;color:#fff;direction:ltr}
.r2 .nm b{display:block;font-size:34px;font-weight:700}.r2 .nm i{font-style:normal;font-size:20px;color:#C9D3F2}
.r2 .st{position:absolute;left:34px;right:34px;top:500px;display:flex;gap:14px}
.r2 .st div{flex:1;background:#fff;border-radius:14px;padding:18px 20px;height:150px}
.r2 .st div.c{background:#FBF1C7}
.r2 .st b{display:block;font-size:44px;font-weight:700;color:#14162E;line-height:1.05;direction:ltr}
.r2 .st span{display:block;margin-top:10px;font-size:16px;color:#4A4F63;line-height:1.35}
.ar .r2 .st div{text-align:right}
</style></head>"""
DATA = {
 "ad": [("79.8","mean insulin, zeros counted","متوسط الإنسولين مع الأصفار"),("155.5","zeros set as missing","بعد تعريف الأصفار كمفقودة")],
 "ad_missing": [("768","women in the file","امرأة في الملف"),("392","with no missing value","بدون أي قيمة ناقصة")],
 "ad_outliers": [("24","insulin values above 360.6","قيمة إنسولين فوق 360.6"),("0.56","r without them (was 0.58)","الارتباط بدونها، وكان 0.58")],
 "ad_zeros": [("652","impossible zeros in 5 columns","صفر مستحيل في 5 أعمدة"),("155.5","mean insulin (was 79.8)","متوسط الإنسولين، وكان 79.8")],
 "ad_dups": [("779","rows in the training copy","صف في النسخة التدريبية"),("768","after removing 11 duplicates","بعد حذف 11 صف مكرر")],
}
for name, st in DATA.items():
    soup = BeautifulSoup(open(name + ".html").read(), "html.parser")
    for ad in soup.select("div.ad"):
        ar = "ar" in ad.get("class", [])
        old = ad.find("div", class_="r", recursive=False); old.decompose()
        cards = "".join(f'<div class="{"c" if i else ""}"><b>{n}</b><span>{(a if ar else e)}</span></div>' for i, (n, e, a) in enumerate(st))
        ad.append(BeautifulSoup(f'<div class="r2"><img class="ph" src="me_big.jpg"><div class="nm"><b>Maryam Alburai</b><i>Senior Data Analyst</i></div><div class="st">{cards}</div></div>', "html.parser"))
    html = str(soup).replace("</head>", CSS, 1)
    open("big_" + name + ".html", "w").write(html)
    js = open("shot.js").read().replace("ad.html", "big_" + name + ".html").replace("ad_${id}", "big_" + name + "_${id}")
    open("s2.js", "w").write(js); subprocess.run(["node", "s2.js"], check=True)
