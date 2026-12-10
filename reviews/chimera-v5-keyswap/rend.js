const { chromium } = require('playwright');
(async () => {
  const [,, outDir, n0, n1, fps] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport:{width:1920,height:1080}, deviceScaleFactor:1 });
  await p.goto('file://'+__dirname+'/seg.html', {waitUntil:'load'});
  await p.evaluate(async()=>{ await document.fonts.ready; setup(); });
  const f0=+n0, f1=+n1, r=+fps;
  for (let i=f0;i<=f1;i++){
    const t=(i-f0)/r;
    await p.evaluate(t=>render(t), t);
    await p.screenshot({ path: `${outDir}/s${String(i).padStart(3,'0')}.png` });
  }
  const fam = await p.evaluate(()=>getComputedStyle(document.getElementById('l1')).fontFamily);
  console.log('done', f1-f0+1, 'frames; font', fam);
  await b.close();
})();
