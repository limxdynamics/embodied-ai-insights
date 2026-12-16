const { chromium } = require('playwright');
(async () => { const [,,inp,out,hdr]=process.argv; const b = await chromium.launch(); const p = await b.newPage();
await p.goto('file://'+inp,{waitUntil:'networkidle'});
await p.pdf({ path: out, format: 'A4', printBackground: true, displayHeaderFooter: true,
 headerTemplate: '<div></div>',
 footerTemplate: `<div style="width:100%;font-size:8px;color:#8A8F97;padding:0 16mm;display:flex;justify-content:space-between;font-family:'Noto Sans CJK SC',sans-serif"><span>${hdr}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`,
 margin: { top: '18mm', bottom: '18mm', left: '16mm', right: '16mm' } });
await b.close(); })();
