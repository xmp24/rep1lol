// varios Shorts con un solo empaquetado: node fotos2.mjs <salida> N:t1,t2 M:t1 ...
import {bundle} from '@remotion/bundler';import {openBrowser, renderStill, selectComposition} from '@remotion/renderer';import fs from 'node:fs';import path from 'node:path';
const [out, ...sp] = process.argv.slice(2);fs.mkdirSync(out, {recursive: true});
const serveUrl = await bundle({entryPoint: path.resolve('src/shorts/index.ts'), publicDir: path.resolve('public')});
try {const b = await openBrowser('chrome', {browserExecutable: process.env.REMOTION_BROWSER_EXECUTABLE || undefined});
  for (const s of sp) {const [n, ts] = s.split(':');const composition = await selectComposition({serveUrl, id: (n === 'L' ? 'Largo' : 'Short' + n), puppeteerInstance: b});
    for (const x of ts.split(',')) {const o = `${out}/${n}_${String(Math.round(x * 100)).padStart(5, '0')}.jpeg`;await renderStill({composition, serveUrl, puppeteerInstance: b, frame: Math.min(composition.durationInFrames - 1, Math.round(parseFloat(x) * 60)), output: o, imageFormat: 'jpeg', scale: n === 'L' ? 0.25 : 0.4});}console.log(n, composition.durationInFrames);}
  await b.close({silent: true});} finally {if (path.basename(serveUrl).startsWith('remotion-webpack-bundle-')) fs.rmSync(serveUrl, {recursive: true, force: true});}
