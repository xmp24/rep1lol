import {continueRender, delayRender, staticFile, cancelRender} from 'remotion';
const FICHEROS: [string, string, FontFaceDescriptors][] = [
  ['Archivo Doc', 'archivo-latin-standard-normal.woff2', {weight: '100 900', stretch: '62% 125%'}],
  ['Archivo Doc', 'archivo-latin-ext-standard-normal.woff2', {weight: '100 900', stretch: '62% 125%', unicodeRange: 'U+0100-02BA,U+1E00-1E9F,U+1EF2-1EFF,U+20A0-20AB,U+20AD-20C0'}],
  ['Source Serif Doc', 'source-serif-4-latin-standard-normal.woff2', {weight: '200 900'}],
  ['Source Serif Doc', 'source-serif-4-latin-standard-italic.woff2', {weight: '200 900', style: 'italic'}],
];
let hecho = false;
export const cargarFuentes = () => {
  if (hecho || typeof document === 'undefined') return;
  hecho = true;
  const h = delayRender('Cargando fuentes');
  Promise.all(FICHEROS.map(([f, u, d]) => new FontFace(f, `url(${staticFile('fuentes/' + u)}) format("woff2")`, d).load().then((x) => (document.fonts as unknown as {add: (f: FontFace) => void}).add(x))))
    .then(() => continueRender(h)).catch((e) => cancelRender(e));
};
