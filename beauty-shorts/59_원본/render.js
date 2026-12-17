const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const f of process.argv.slice(2)){await p.goto('file://'+f);await p.waitForTimeout(400);await p.pdf({path:f.replace(/\.html$/,'.pdf'),format:'A4',landscape:true,printBackground:true,margin:{top:'10mm',bottom:'10mm',left:'10mm',right:'10mm'}});console.log('ok',f)}
await b.close()})();
