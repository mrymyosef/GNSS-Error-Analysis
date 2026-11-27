const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:2000}});
for(const f of process.argv.slice(2)){await p.goto('file://'+f);await p.waitForTimeout(300);
const r=await p.evaluate(()=>{const c=document.querySelector('.content');const top=c.getBoundingClientRect().top;const LIM=1850;
 const fits=()=>{if(c.getBoundingClientRect().bottom>LIM)return false;return [...c.querySelectorAll('.code,.out')].every(e=>e.scrollWidth<=e.clientWidth+1)};
 let s=1.5; for(;s>1.0;s-=0.02){c.style.zoom=s;c.style.width=(1392/s)+'px';if(fits())break;}
 if(s<=1.0){c.style.zoom=1;c.style.width='1392px';}
 return [Math.round(s*100)/100,Math.round(c.getBoundingClientRect().bottom)]});
console.log(f.split('/').pop(),r);await p.screenshot({path:f.replace('.html','.png')});}await b.close();})();
