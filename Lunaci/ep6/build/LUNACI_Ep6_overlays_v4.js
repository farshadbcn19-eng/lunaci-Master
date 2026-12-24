const {chromium}=require('playwright');
const F='file:///tmp/claude-0/s/727925382787/scratchpad/fonts/package/files/archivo-latin-wdth-normal.woff2';
const LOGO='file:///tmp/claude-0/s/727925382787/scratchpad/logo/logo_black.png';
const css=`@font-face{font-family:H;src:url('${F}') format('woff2');font-stretch:62% 125%;font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent;width:1080px;height:1920px}
section{position:absolute;inset:0}.h{font-family:H;font-stretch:125%;font-weight:500;text-transform:uppercase;letter-spacing:.1em}
.b{font-family:'Liberation Sans',Helvetica,Arial,sans-serif}
.sub{position:absolute;left:90px;width:900px;top:1290px;text-align:center;color:#F4F1EC;font-size:52px;line-height:1.22;font-weight:700;letter-spacing:.01em;
 text-shadow:0 0 28px rgba(0,0,0,.95),0 0 12px rgba(0,0,0,.9),0 3px 6px rgba(0,0,0,1),0 0 2px #000}`;
// same style as Ep7 v5; '|' = line break at a natural phrase boundary
const subs={s0:"Luna!",s1:"How are you?|I'm so glad you're back.",s2:"I'm well.|I was so happy you called.",
 s4:"Tell me everything.|What's new?",s5:"I came back|to start LUNACI again.",s6:"I want it to be|something different.",
 s7:"That's great!|How long are you staying|in Barcelona?",s8:"But I just got here!",s9:"Just like at school.|Always in a hurry.",
 s10:"And you still|burn the churros.",s11a:"To your return.",s11b:"To us."};
const pages=Object.entries(subs).map(([n,t])=>[n,`<section><div class="sub b">${t.replace(/'/g,'&rsquo;').split('|').join('<br>')}</div></section>`]);
pages.push(['card',`<section style="background:#0B0B0B;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 110px;color:#EDE8DF">
 <div class="h" style="font-size:64px;letter-spacing:.14em;margin-bottom:90px">Feliz Navidad</div>
 <img src="${LOGO}" style="width:400px;mix-blend-mode:lighten"><div style="width:64px;height:2px;background:#D4AF37;margin:22px auto"></div>
 <div class="b" style="font-size:36px;margin-top:60px;color:#E4DED3;letter-spacing:.03em;line-height:1.4;text-align:center">Película generada con IA<br>AI-generated film</div></section>`]);
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(const [n,h] of pages){require('fs').writeFileSync(__dirname+'/_t.html',`<html><head><meta charset=utf-8><style>${css}</style></head><body>${h}</body></html>`);
  await p.goto('file://'+__dirname+'/_t.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(150);
  await p.screenshot({path:n+'.png',omitBackground:n!=='card'});}
 await b.close();})();
