const { chromium } = require('playwright');
(async () => {
  const [,, outDir, n0, n1, fps] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport:{width:1920,height:1080}, deviceScaleFactor:1 });
  await p.goto('file://'+__dirname+'/seg.html', {waitUntil:'load'});
  await p.evaluate(async()=>{ await document.fonts.ready; setup(); alphaPass(); });
  for (let i=+n0;i<=+n1;i++){
    await p.evaluate(t=>render(t), (i-(+n0))/(+fps));
    await p.screenshot({ path: `${outDir}/a${String(i).padStart(3,'0')}.png`, omitBackground:true });
  }
  console.log('alpha done'); await b.close();
})();
