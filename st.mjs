import {selectComposition,renderStill,openBrowser} from '@remotion/renderer';
const [,,id,out,...f]=process.argv; const b=await openBrowser('chrome',{browserExecutable:process.env.CH}); const o={serveUrl:''+(process.env.BAG||"build")+'',id,puppeteerInstance:b};
const c=await selectComposition(o); console.log(id,c.durationInFrames,c.durationInFrames/60);
for(const x of f){await renderStill({composition:c,serveUrl:''+(process.env.BAG||"build")+'',output:`${out}_${x}.jpg`,frame:Math.round(+x*60),imageFormat:'jpeg',scale:+(process.env.SC||.4),puppeteerInstance:b})} await b.close({silent:true});
