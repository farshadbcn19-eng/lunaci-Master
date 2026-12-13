// Renders LinkedIn banners (1200x1200) from banners.json. Usage: node render.js
// Optional per banner: photo (repo path), layout "top"|"left", bg, ink, muted (LDO005 palette).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const root = path.resolve(__dirname, '../../..');
const banners = require('./banners.json');
const b64 = (f) => fs.readFileSync(path.join(root, f)).toString('base64');
const TG = b64('TradeGothicLTStd-Extended.otf'), HV = b64('Helvetica.otf'), LOGO = b64('assets/luna-import/lunaci-schema-logo.png');
const html = (b) => {
  const bg = b.bg || '#0B0B0B', ink = b.ink || '#EFE9DF', muted = b.muted || '#8C857B';
  const left = b.layout === 'left';
  const photo = b.photo ? `<div class="p" style="background-image:url(data:image/jpeg;base64,${b64(b.photo)});background-position:${b.pos || 'center'}"></div>` : '';
  return `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:TG;src:url(data:font/otf;base64,${TG})}
@font-face{font-family:HV;src:url(data:font/otf;base64,${HV})}
html,body{margin:0;width:1200px;height:1200px;background:${bg}}
.w{display:flex;flex-direction:${left ? 'row' : 'column'};width:1200px;height:1200px}
.p{flex:0 0 ${b.photo ? (left ? '560px' : '640px') : '0'};background-size:cover}
.f{box-sizing:border-box;flex:1;padding:${b.photo ? (left ? '90px 70px' : '64px 90px 56px') : '120px 110px'};display:flex;flex-direction:column;justify-content:space-between;color:${ink}}
.k{font-family:HV;font-size:20px;letter-spacing:.32em;text-transform:uppercase;color:${muted}}
.h{font-family:TG;font-size:${b.size || 64}px;line-height:1.25;letter-spacing:.02em;text-transform:uppercase}
.s{font-family:HV;font-size:26px;line-height:1.5;color:${muted};margin-top:28px}
img{width:${b.photo ? 130 : 170}px;align-self:flex-start;margin-left:-22px;margin-bottom:-30px}
</style></head><body><div class="w">${photo}<div class="f"><div class="k">${b.kicker}</div>
<div><div class="h">${b.headline}</div>${b.sub ? `<div class="s">${b.sub}</div>` : ''}</div>
<img src="data:image/png;base64,${LOGO}"></div></div></body></html>`;
};
(async () => {
  const br = await chromium.launch();
  const p = await br.newPage({ viewport: { width: 1200, height: 1200 } });
  for (const b of banners) {
    if (b.photo && !fs.existsSync(path.join(root, b.photo))) { console.log('skip (no photo)', b.file); continue; }
    await p.setContent(html(b), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(__dirname, b.file) });
    console.log('rendered', b.file);
  }
  await br.close();
})();
