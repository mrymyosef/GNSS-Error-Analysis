# Polish pass following unslop rules by Damir Sokolovsky (@heydamir), CC BY 4.0
import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
if 'unslop polish' in s: print('already'); sys.exit()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
rep('<small>من الصفر للاحتراف</small>','<small>من ملف خام إلى فصل النتائج</small>')
rep('<span class="eyebrow rv-in">مخرجات الدورة</span>\n','')
rep('<span class="eyebrow rv-in">التسجيل</span>\n','')
s,k1=re.subn(r'<span class="n">0([1-9])</span>',r'<span class="n">\1</span>',s)
s,k2=re.subn(r'<span class="no">0([1-9])</span>',r'<span class="no">\1</span>',s)
assert k1==4 and k2==6,(k1,k2)
css='''
/* unslop polish · rules by @heydamir, CC BY 4.0 */
h1,h2,h3{font-weight:600}
.hero h1{letter-spacing:0}
.eyebrow{font-weight:500;color:var(--mut);letter-spacing:0}
.kicker{background:none;padding:0;border-radius:0;color:var(--mut);font-weight:500}
.kicker:before{display:none}
.me .ph{box-shadow:0 12px 28px rgba(17,19,34,.10)}
.rv-in:not(.hero .rv-in){opacity:1;transform:none;transition:none}
'''
i=s.rfind('</style>'); s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s); print('ok')
