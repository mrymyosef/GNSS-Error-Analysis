"""يضيف طبقة التصميم الموحّد لكتاب المشاريع: python3 apply_book_theme.py <index.html> <theme_book.css>"""
import sys
p,c=sys.argv[1],sys.argv[2]
s=open(p,encoding='utf-8').read()
if 'هوية موحّدة مع صفحة الهبوط' in s: sys.exit('already themed')
assert s.count('</style>')==1
s=s.replace('</style>',open(c,encoding='utf-8').read()+'</style>',1)
for h in ['3056C8','0EA5A0','D9692A','7C4DDB','D6336C','2E9E57']:
    s=s.replace("style='--ac:#%s'"%h,"style='--ac:#1E3B8B'").replace('"#%s"'%h,'"#1E3B8B"')
open(p,'w',encoding='utf-8').write(s); print('ok')
