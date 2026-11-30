const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2600,height:1800},deviceScaleFactor:1});
const f=process.argv[2]||'print.html';
await p.goto('file://'+path.join(__dirname,f),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const ids=await p.$$eval('.tex',els=>els.map(e=>e.id));
for(const id of ids){await p.locator('#'+id).screenshot({path:path.join(__dirname,'../../assets/tex/'+id+'.png'),omitBackground:true});}
console.log(ids.join(' '));await b.close();})();
