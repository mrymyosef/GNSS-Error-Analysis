import sys
p,css=sys.argv[1],sys.argv[2]
s=open(p,encoding='utf-8').read()
if 'هوية موحّدة v2' in s: print('already v2'); sys.exit()
assert 'هوية موحّدة مع صفحة الهبوط' in s and s.count('</style>')>=1
font='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">'
i=s.rfind('</style>'); s=s[:i]+open(css,encoding='utf-8').read()+'\n'+s[i:]
s=s.replace('</head>',font+'\n</head>',1)
s=s.replace('"c": "#1E3B8B"','"c": "#152B68"')
open(p,'w',encoding='utf-8').write(s); print('ok v2')
