import {renderStill, selectComposition, openBrowser} from '@remotion/renderer';
const [out, ...fr] = process.argv.slice(2);const b=await openBrowser('chrome');const serveUrl='/dev/shm/build';const c=await selectComposition({serveUrl,id:'AsadoAR',puppeteerInstance:b});
for(const f of fr){try{await renderStill({composition:c,serveUrl,output:`${out}/f${String(f).padStart(6,'0')}.jpg`,frame:+f,imageFormat:'jpeg',jpegQuality:85,puppeteerInstance:b,scale:+(process.env.SCALE||.5)})}catch(e){console.log(f,String(e).slice(0,300))}}
await b.close({silent:true});
