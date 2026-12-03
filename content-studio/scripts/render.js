// Render every .slide in an HTML file to an exact-size PNG and run layout QA.
// Usage: node render.js <file.html> <outdir> <prefix> [scale=1]
// Writes <prefix>-NN.png and prints a JSON QA report to stdout.
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [html, outdir, prefix, scaleArg] = process.argv.slice(2);
  const scale = Number(scaleArg || 1);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 2000 }, deviceScaleFactor: scale });
  await page.goto('file://' + path.resolve(html));
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => Promise.all(['80px Bebas', '400 40px Satoshi', '500 40px Satoshi', '700 40px Satoshi', '24px "JetBrains Mono"'].map(f => document.fonts.load(f))));
  const fonts = await page.evaluate(() => ({
    bebas: document.fonts.check('80px Bebas'), satoshi: document.fonts.check('700 40px Satoshi'),
    mono: document.fonts.check('24px "JetBrains Mono"') }));
  const slides = await page.$$('section.slide');
  const report = { html, fonts, slides: [] };
  for (const [i, el] of slides.entries()) {
    const qa = await el.evaluate((s) => {
      const R = s.getBoundingClientRect(), issues = [];
      const story = s.classList.contains('story');
      const foot = s.querySelector('.foot').getBoundingClientRect();
      if (foot.bottom > R.bottom + 1) issues.push(`overflow: content pushes footer ${Math.round(foot.bottom - R.bottom)}px past slide bottom`);
      const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
      let minCore = 999, minMeta = 999;
      const heroes = [...s.querySelectorAll(':scope > .hero:not(.decor)')].map(h => { const b = h.getBoundingClientRect(), ix = b.width*.08, iy = b.height*.08; return {l:b.left+ix, r:b.right-ix, t:b.top+iy, b:b.bottom-iy}; });
      const sz = s.dataset.sz ? s.dataset.sz.split(',').map(Number) : null;
      while (walker.nextNode()) {
        const t = walker.currentNode; if (!t.textContent.trim()) continue;
        const e = t.parentElement; if (e.closest('.guides')) continue;
        const cs = getComputedStyle(e); if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        const fs = parseFloat(cs.fontSize);
        const meta = !!e.closest('.top,.foot,.src,.badge,.ui,.legend,table,.kicker,.bar,.tagx,.ruler,.chip,.split h4');
        if (meta) minMeta = Math.min(minMeta, fs); else minCore = Math.min(minCore, fs);
        const range = document.createRange(); range.selectNodeContents(t);
        for (const r of range.getClientRects()) {
          if (r.right > R.right - 40 + 1 || r.left < R.left + 40 - 1) issues.push(`text outside side margin: "${t.textContent.trim().slice(0, 40)}"`);
          if (sz && r.right > R.left + sz[0] && r.left < R.left + sz[0] + sz[2] && r.bottom > R.top + sz[1] && r.top < R.top + sz[1] + sz[3]) issues.push(`text collides with sticker zone: "${t.textContent.trim().slice(0, 40)}"`);
          for (const h of heroes) if (r.right > h.l && r.left < h.r && r.bottom > h.t && r.top < h.b) issues.push(`text overlaps hero image: "${t.textContent.trim().slice(0, 40)}"`);
          if (story && !e.closest('.foot') && (r.top < R.top + 250 || r.bottom > R.bottom - 340)) issues.push(`story text in IG UI zone: "${t.textContent.trim().slice(0, 40)}"`);
        }
      }
      // block-level overflow (clipped text inside fixed boxes)
      s.querySelectorAll('.clip,.fill,.chip,.card,pre,.step').forEach(b => {
        if (b.scrollWidth > b.clientWidth + 2 && !b.classList.contains('clip')) issues.push(`box overflow: ${b.className} "${b.textContent.trim().slice(0, 30)}"`);
      });
      if (minCore < 30) issues.push(`core text too small for mobile: ${minCore}px (< 30)`);
      if (minMeta < 20) issues.push(`meta text too small: ${minMeta}px (< 20)`);
      const main = s.querySelector('.main'); const mr = main.getBoundingClientRect();
      const kids = [...main.children]; const used = kids.length ? kids[kids.length-1].getBoundingClientRect().bottom - kids[0].getBoundingClientRect().top : 0;
      const fill = used / mr.height;
      if (fill < 0.5 && !story) issues.push(`under-filled: content uses ${Math.round(fill*100)}% of the content area (< 50%)`);
      if (main.scrollHeight > main.clientHeight + 2) issues.push(`overflow: content taller than content area by ${main.scrollHeight - main.clientHeight}px`);
      return { w: Math.round(R.width), h: Math.round(R.height), minCore, minMeta, fill: Math.round(fill*100), issues: [...new Set(issues)] };
    });
    const file = path.join(outdir, `${prefix}-${String(i + 1).padStart(2, '0')}.png`);
    await el.screenshot({ path: file });
    report.slides.push({ file, ...qa });
  }
  await browser.close();
  console.log(JSON.stringify(report));
})();
