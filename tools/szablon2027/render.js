const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(1500);const T=await p.evaluate(()=>window.TOTAL);const fps=30,n=Math.ceil(T*fps);
for(let i=0;i<n;i++){await p.evaluate(t=>setT(t),i/fps);await p.screenshot({path:process.argv[3]+'/f'+String(i).padStart(4,'0')+'.jpg',type:'jpeg',quality:92});}
console.log('frames',n,T);await b.close();})();
