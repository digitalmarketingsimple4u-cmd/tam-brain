const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const m=JSON.parse(fs.readFileSync(path.join(__dirname,'_manifest.json')));
const b=await chromium.launch();
for(const p of m){const pg=await b.newPage({viewport:{width:p.w,height:p.h},deviceScaleFactor:1});
await pg.goto('file://'+p.html);await pg.waitForTimeout(150);await pg.screenshot({path:p.png});await pg.close();}
await b.close();console.log('render ok',m.length);})();
