#!/usr/bin/env python3
"""Render an @mrym_data DATA·CLEANING post from a JSON spec.

usage: render_post.py spec.json out.png [--mode combined|before_after|flaw] [--html-only]
See SKILL.md for the spec format. Needs node + playwright (chromium) for PNG output.
"""
import json, sys, os, re, subprocess, argparse, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
CSS=open(os.path.join(HERE,'..','assets','post.css')).read()

def badge(v): return re.sub(r'<n>(\d+)</n>',r'<span class="num">\1</span>',str(v))
def table(spec,cls):
    w=spec.get('widths')
    cg=''.join(f'<col style="width:{x}">' if x else '<col>' for x in w) if w else ''
    th=''.join(f'<th>{h}</th>' for h in spec['head'])
    body=''.join('<tr>'+''.join(f'<td class="{c}">{badge(v)}</td>' for v,c in row)+'</tr>' for row in spec['rows'])
    rh=f' style="--rh:{spec["row_height"]}px"' if spec.get('row_height') else ''
    return (f'<div class="tbl"><div class="band {cls}"><div>{spec["band"]}</div><span>{spec.get("right","")}</span></div>'
            f'<table{rh}><colgroup>{cg}</colgroup><tr>{th}</tr>{body}</table></div>')
def build(s,mode):
    notes=''.join(f'<div class="cn"><span class="num">{i+1}</span><div>{a}<small>{b}</small></div></div>' for i,(a,b) in enumerate(s.get('notes',[])))
    parts=[table(s['before'],'b0')]
    if mode in('combined','before_after'): parts+=['<div class="arrow">↓</div>',table(s['after'],'b1')]
    if mode in('combined','flaw') and notes: parts.append(f'<div class="cnotes">{notes}</div>')
    if mode=='before_after' and s.get('chips'):
        parts.append('<div class="chips">'+''.join(f'<div class="chip{" y" if y else ""}">{t}</div>' for t,y in s['chips'])+'</div>')
    title=s['title_html'] if mode!='flaw' else 'وين <span class="hl">الخلل</span>؟'
    verdict=f'<div class="verdict top">{s["verdict_html"]}</div>' if s.get('verdict_html') else ''
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="grid"></div><div class="glow1"></div><div class="glow2"></div><div class="wrap">
<div class="top"><div class="handle">{s.get("handle","@mrym_data")}</div><div class="tag">{s.get("tag","DATA · CLEANING")} · <b>{int(s.get("num",1)):02d}</b></div></div>
<div class="title">{title}</div>{verdict}<div class="content">{''.join(parts)}</div></div>
<div class="foot">{s.get("footer","Pima Indians Diabetes Database · بيانات عامة منشورة")}</div></body></html>'''

SHOT=r"""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1600,height:2000}});await p.goto('file://'+process.argv[2]);await p.waitForTimeout(400);
const s=await p.evaluate(()=>{const c=document.querySelector('.content');const LIM=1860;
 const fits=()=>c.getBoundingClientRect().bottom<=LIM;let s=1.3;
 for(;s>0.6;s-=0.01){c.style.zoom=s;c.style.width=(1392/s)+'px';if(fits())break;}return s.toFixed(2)});
await p.screenshot({path:process.argv[3]});console.log('zoom',s);await b.close();})();"""

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('spec'); ap.add_argument('out')
    ap.add_argument('--mode',default='combined',choices=['combined','before_after','flaw']); ap.add_argument('--html-only',action='store_true')
    a=ap.parse_args(); s=json.load(open(a.spec,encoding='utf-8'))
    html=os.path.abspath(re.sub(r'\.png$','',a.out)+'.html'); open(html,'w',encoding='utf-8').write(build(s,a.mode))
    if a.html_only: print(html); sys.exit()
    js=os.path.join(tempfile.mkdtemp(),'shot.js'); open(js,'w').write(SHOT)
    env=dict(os.environ); env.setdefault('NODE_PATH',subprocess.run(['npm','root','-g'],capture_output=True,text=True).stdout.strip())
    subprocess.run(['node',js,html,os.path.abspath(a.out)],check=True,env=env); print(a.out)
