const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});await p.goto('file://'+process.argv[2]);await p.waitForTimeout(1500);
for(let i=1;i<=5;i++){const e=await p.$('#s'+i);await e.screenshot({path:process.argv[3]+'/slajd'+i+'.jpg',type:'jpeg',quality:92});}await b.close();})();
