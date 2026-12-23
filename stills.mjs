import {selectComposition, renderStill, openBrowser} from '@remotion/renderer';
const [b, comp, out, scale, ...fr] = process.argv.slice(2);
const br = await openBrowser('chrome'); const c = await selectComposition({serveUrl: b, id: comp, puppeteerInstance: br, logLevel: 'error'});
for (const f of fr) { const t = Date.now(); await renderStill({composition: c, serveUrl: b, output: `${out}/${String(f).padStart(6, '0')}.jpg`, frame: +f, scale: +scale, imageFormat: 'jpeg', jpegQuality: 88, puppeteerInstance: br, overwrite: true, logLevel: 'error', onBrowserLog: (l) => { if (l.type === 'error') console.log(f, l.text.slice(0, 200)); }}); if (process.env.T) console.log(f, Date.now() - t); }
await br.close({silent: true}); process.exit(0);
