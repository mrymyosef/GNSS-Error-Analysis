import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
if 'phfloat' in s: print('already'); sys.exit()
css='''
/* حركة الصورة */
.me .ph{position:relative;overflow:visible;animation:phfloat 5s ease-in-out infinite}
.me .ph img{border-radius:50%}
.me .ph:after{content:"";position:absolute;inset:-16px;border-radius:50%;border:2px dashed var(--sec);opacity:.75;animation:phspin 22s linear infinite;pointer-events:none}
@keyframes phfloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes phspin{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.me .ph,.me .ph:after{animation:none}}
'''
i=s.rfind('</style>'); s=s[:i]+css+s[i:]
open(p,'w',encoding='utf-8').write(s); print('ok')
