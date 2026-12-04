import sys,re
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
if 'acad-track' in s: print('already'); sys.exit()
m=re.search(r'<div class="acad" aria-label="اعتماد أكاديمي">.*?\n</div>\n',s,re.S); assert m
blk=m.group(0)
kau=re.search(r'<img class="kau"[^>]*>',blk).group(0); utas=re.search(r'<img class="utas"[^>]*>',blk).group(0)
def card(img,hide): 
    img2=img.replace('alt="','alt="" data-a="') if hide else img
    ah=' aria-hidden="true"' if hide else ''
    return '<li'+ah+'>'+img2+'</li>'
items=lambda hide:''.join(card(kau,hide)+card(utas,hide) for _ in range(3))
new=f'''<div class="acad" aria-label="اعتماد أكاديمي">
 <div class="wrap acad-head"><p>دورة معتمدة أكاديميًا من</p></div>
 <div class="acad-mq"><ul class="acad-track">{items(False).replace(kau,kau,1)}{items(True)}</ul></div>
</div>
'''
# only first pair readable to screen readers
first=card(kau,False)+card(utas,False)
new=new.replace(items(False),first+''.join(card(kau,True)+card(utas,True) for _ in range(2)),1)
s=s.replace(blk,new,1)
css='''
/* شريط الاعتماد المتحرك */
.acad{padding-block:20px 22px;overflow:hidden}
.acad .acad-head{display:block;text-align:center;margin-bottom:14px}
.acad-mq{overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.acad-track{display:flex;width:max-content;gap:18px;margin:0;padding:4px 0 12px;list-style:none;animation:acadmq 26s linear infinite}
.acad-mq:hover .acad-track{animation-play-state:paused}
.acad-track li{flex:none;display:flex;align-items:center;justify-content:center;width:200px;height:104px;background:#fff;border:1px solid var(--line);border-radius:16px;box-shadow:0 6px 16px rgba(17,19,34,.06)}
.acad-track .kau{height:84px;width:auto}
.acad-track .utas{height:54px;width:auto}
@keyframes acadmq{to{transform:translateX(50%)}}
@media (max-width:760px){.acad-track li{width:160px;height:90px}.acad-track .kau{height:72px}.acad-track .utas{height:46px}}
@media (prefers-reduced-motion:reduce){.acad-track{animation:none;flex-wrap:wrap;justify-content:center;width:auto}.acad-track li[aria-hidden]{display:none}}
'''
i=s.rfind('</style>'); s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s); print('ok')
