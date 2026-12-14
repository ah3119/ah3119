const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const l of ['FR','EN','AR']){const f='Clone-Voix-Polyvalent_'+l;const p=await b.newPage({viewport:{width:794,height:1123}});
await p.goto('file://'+__dirname+'/'+f+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:__dirname+'/'+f+'.pdf',format:'A4',printBackground:true});
if(process.argv[2]) await p.screenshot({path:process.argv[2]+'-'+l+'.png',fullPage:true});}
await b.close();})();
