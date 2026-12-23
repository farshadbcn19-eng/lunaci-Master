const {chromium}=require('playwright');
const F='file:///tmp/claude-0/s/727925382787/scratchpad/fonts/package/files/archivo-latin-wdth-normal.woff2';
const LOGO='file:///tmp/claude-0/s/727925382787/scratchpad/logo/logo_black.png';
const css=`@font-face{font-family:H;src:url('${F}') format('woff2');font-stretch:62% 125%;font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent;width:1080px;height:1920px}
section{position:absolute;inset:0}
.h{font-family:H;font-stretch:125%;font-weight:600;text-transform:uppercase;letter-spacing:.08em}
.b{font-family:'Liberation Sans',Helvetica,Arial,sans-serif}
.sub{position:absolute;text-align:center;text-wrap:balance;color:#F4F1EC;font-size:52px;line-height:1.22;font-weight:700;letter-spacing:.01em;
 text-shadow:0 0 28px rgba(0,0,0,.95),0 0 12px rgba(0,0,0,.9),0 3px 6px rgba(0,0,0,1),0 0 2px #000}`;
// [name, x(center), top y, max width, text]
const subs=[  // one shared height (1290); shot 1 sits higher to clear the hand-held box and the LB box on the table
 ['s01',540,1030,820,"The name doesn't fit|on one side."],
 ['s02',540,1290,860,"With this symbol,|one glance is enough."],
 ['s04',540,1290,860,"And is it remembered?"],
 ['s07',540,1290,860,"You have to turn it to read it."],
 ['s08',540,1290,860,"Whoever turns it, remembers it."],
 ['s10',540,1290,860,"In the shop, the other one|will be seen first."],
 ['s11',540,1290,860,"I know."],
 ['s12',540,1290,860,"I can't start without knowing|what goes inside."],
];
const pages=[];
for(const [n,x,y,w,t] of subs) pages.push([n,`<section><div class="sub b" style="left:${x-w/2}px;top:${y}px;width:${w}px">${t.replace(/'/g,'&rsquo;').replace('|','<br>')}</div></section>`]);
pages.push(['hook',`<section><div style="position:absolute;right:56px;top:250px;width:600px;text-align:right;color:#0B0B0B;
 text-shadow:0 0 18px rgba(255,255,255,.85),0 0 6px rgba(255,255,255,.7)">
 <div class="h" style="font-size:56px;line-height:1.12">Solo se<br>queda una</div>
 <div style="width:64px;height:3px;background:#D4AF37;margin:22px 0 20px auto"></div>
 <div class="b" style="font-size:36px;line-height:1.25">¿Elegirías la que<br>hay que girar?</div>
 <div class="b" style="font-size:30px;line-height:1.3;margin-top:14px;color:#1d1b19">Only 1 box stays. Would you choose<br>the one you have to turn?</div></div></section>`]);
pages.push(['card',`<section style="background:#0B0B0B;display:flex;flex-direction:column;align-items:center;justify-content:center">
 <img src="${LOGO}" style="width:600px;mix-blend-mode:lighten;margin-top:-80px">
 <div class="b" style="position:absolute;top:1480px;width:100%;text-align:center;font-size:36px;color:#E4DED3;letter-spacing:.03em;line-height:1.4">Película generada con IA<br>AI-generated film</div></section>`]);
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
 const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(const [n,h] of pages){require('fs').writeFileSync(__dirname+'/_t.html',`<html><head><meta charset=utf-8><style>${css}</style></head><body>${h}</body></html>`); await p.goto('file://'+__dirname+'/_t.html'); await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(300); await p.screenshot({path:n+'.png',omitBackground:n!=='card'});}
 await b.close();})();
