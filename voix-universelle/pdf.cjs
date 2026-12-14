const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+__dirname+'/Clone-Voix-Polyvalent_FR.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:__dirname+'/Clone-Voix-Polyvalent_FR.pdf',format:'A4',printBackground:true});
await p.setViewportSize({width:794,height:1123});await p.screenshot({path:process.argv[2]||'/dev/null',fullPage:true});await b.close();})();
