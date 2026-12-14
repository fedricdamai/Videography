const { chromium } = require('playwright');
(async () => {
  const fs = require('fs');
  const svg = fs.readFileSync(process.argv[2], 'utf8');
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1356, height: 462 } });
  await p.setContent(`<html><body style="margin:0;background:transparent">${svg.replace('width="678" height="231"', 'width="1356" height="462"')}</body></html>`);
  await p.screenshot({ path: process.argv[3], omitBackground: true, clip: { x: 0, y: 0, width: 300, height: 462 } });
  await b.close();
})();
