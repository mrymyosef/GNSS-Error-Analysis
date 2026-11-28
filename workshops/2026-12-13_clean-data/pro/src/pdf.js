const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(800);
await p.pdf({path:process.argv[3],width:'1440px',height:'810px',printBackground:true,preferCSSPageSize:true});await b.close();console.log('pdf ok')})();
