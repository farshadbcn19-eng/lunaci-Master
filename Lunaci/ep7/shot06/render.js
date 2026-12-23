const {chromium}=require('playwright');
(async()=>{
 const [mode,n]=[process.argv[2],+process.argv[3]];
 const b=await chromium.launch({args:['--allow-file-access-from-files']}); const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+__dirname+'/scene.html'); await p.waitForTimeout(500);
 const ts = mode==='test'?[0,0.25,0.5,0.75,1]:[...Array(n).keys()].map(i=>i/(n-1));
 require('fs').mkdirSync('frames',{recursive:true});
 for(let i=0;i<ts.length;i++){ await p.evaluate(t=>setT(t),ts[i]);
   await p.screenshot({path:(mode==='test'?`test_${i}.png`:`frames/f${String(i).padStart(4,'0')}.png`)}); }
 await b.close();})();
