// Renders LinkedIn banners (1200x1200) from banners.json. Usage: node render.js
const { chromium } = require('playwright');
const path = require('path');
const root = path.resolve(__dirname, '../../..');
const banners = require('./banners.json');
const fs = require('fs');
const b64 = (f) => fs.readFileSync(path.join(root, f)).toString('base64');
const TG = b64('TradeGothicLTStd-Extended.otf'), HV = b64('Helvetica.otf'), LOGO = b64('assets/luna-import/lunaci-schema-logo.png');
const html = (b) => `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:TG;src:url(data:font/otf;base64,${TG})}
@font-face{font-family:HV;src:url(data:font/otf;base64,${HV})}
html,body{margin:0;width:1200px;height:1200px;background:#0B0B0B}
.f{box-sizing:border-box;width:1200px;height:1200px;padding:120px 110px;display:flex;flex-direction:column;justify-content:space-between;color:#EFE9DF}
.k{font-family:HV;font-size:22px;letter-spacing:.32em;text-transform:uppercase;color:#8C857B}
.h{font-family:TG;font-size:${b.size||64}px;line-height:1.28;letter-spacing:.02em;text-transform:uppercase;max-width:900px}
.s{font-family:HV;font-size:28px;line-height:1.5;color:#B9B2A7;margin-top:44px;max-width:820px}
img{width:170px;align-self:flex-start;margin-left:-28px;margin-bottom:-40px}
</style></head><body><div class="f"><div class="k">${b.kicker}</div>
<div><div class="h">${b.headline}</div>${b.sub?`<div class="s">${b.sub}</div>`:''}</div>
<img src="data:image/png;base64,${LOGO}"></div></body></html>`;
(async () => {
  const br = await chromium.launch();
  const p = await br.newPage({ viewport: { width: 1200, height: 1200 } });
  for (const b of banners) {
    await p.setContent(html(b), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(__dirname, b.file) });
    console.log('rendered', b.file);
  }
  await br.close();
})();
