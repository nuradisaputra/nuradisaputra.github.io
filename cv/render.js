// Renders the three CV HTML files in cv/build to PDFs in assets/cv (served by GitHub Pages).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const here = __dirname;
  const out = path.join(here, '..', 'assets', 'cv');
  fs.mkdirSync(out, { recursive: true });
  const jobs = [
    [path.join(here, 'build', 'cv_formal.html'), path.join(out, 'CV_Nur_Adi_Saputra_Formal.pdf')],
    [path.join(here, 'build', 'cv_modern.html'), path.join(out, 'CV_Nur_Adi_Saputra_Modern.pdf')],
    [path.join(here, 'build', 'brin.html'), path.join(out, 'CV_Nur_Adi_Saputra_BRIN.pdf')],
  ];
  const launchOpts = process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {};
  const browser = await chromium.launch(launchOpts);
  try {
    for (const [src, dst] of jobs) {
      const page = await browser.newPage();
      await page.goto('file://' + src, { waitUntil: 'load' });
      await page.pdf({ path: dst, format: 'A4', printBackground: true, preferCSSPageSize: true });
      await page.close();
      console.log('wrote', path.relative(path.join(here, '..'), dst));
    }
  } finally {
    await browser.close();
  }
})().catch(e => { console.error(e); process.exit(1); });
