# Calm pass for join + workshops pages, following unslop rules by @heydamir (CC BY 4.0)
import sys
kind,p=sys.argv[1],sys.argv[2]; s=open(p,encoding='utf-8').read()
if 'calm pass' in s: print('already'); sys.exit()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
if kind=='join':
    rep('<h2>🔑 عندي كود</h2>','<h2>عندي كود</h2>')
    rep('<h2>📝 ما اشتركت بعد؟</h2>','<h2>ما اشتركت بعد؟</h2>')
    css='''
/* calm pass · unslop rules by @heydamir, CC BY 4.0 */
h1,h2{font-weight:600}
.card{box-shadow:0 1px 2px rgba(17,19,34,.04)}
.btn{font-weight:600}
.btn,.btn.wa{transition:background-color .2s ease}
'''
else:
    rep('<h1>📅 الورش والفعاليات</h1>','<h1>الورش والفعاليات</h1>')
    rep('<b>▶ تسجيلات الورش على يوتيوب</b>','<b>تسجيلات الورش على يوتيوب</b>')
    rep('<h2>🎓 من شهادات المشاركين</h2>','<h2>من شهادات المشاركين</h2>')
    rep('rel="noopener">▶ التسجيل</a>','rel="noopener">شاهد التسجيل</a>')
    rep('<div class="tz">🌐 المواعيد بتوقيت مسقط (GMT+4)</div>','<div class="tz">المواعيد بتوقيت مسقط <bdi dir="ltr">(GMT+4)</bdi></div>')
    rep('ترقّب الموعد الجاي قريبًا 🌱','ترقّب الموعد الجاي قريبًا')
    css='''
/* calm pass · unslop rules by @heydamir, CC BY 4.0 */
h1,h2,h3{font-weight:600}
.btn{font-weight:600}
.grid .dc.today .dn{font-weight:600}
.grid .dc.has{background:#FAFBFD}
.chip{background:var(--pri-50);color:var(--pri-d)}
.evc .db{background:var(--pri-50);color:var(--pri-d)}
.yt{background:#fff;color:var(--ink);border:1px solid var(--line)}
.yt b{font-weight:600}
.yt span{color:var(--mut)}
.yt a{background:var(--pri);color:#fff;font-weight:600;transition:background-color .2s ease}
.yt a:hover{background:var(--pri-d);filter:none}
.gal h2{font-weight:600}
.cg a{box-shadow:0 1px 2px rgba(17,19,34,.04);transition:border-color .2s ease}
.cg a:hover{transform:none;border-color:#C9CEDC}
'''
i=s.rfind('</style>'); s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s); print('ok',kind)
