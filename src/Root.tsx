import React from 'react';
import {AbsoluteFill, Composition, Sequence} from 'remotion';
import datos from './datos/tiempos.json';
import clips from './datos/clips.json';
import {Escena} from './nucleo/Escena';
import type {Clave} from './nucleo/camara';
import {Vineta} from './componentes/Ambiente';
import {FuentePantalla} from './componentes/Texto';
import {Clip, ClipDef, Rotulo} from './piezas';
import {C1, C2, C3, C4, C5, Cam, Esc} from './escenas1';
import {C6, C7, C8, C9, C10, C11, C12} from './escenas2';
export const CAPS: Esc[][] = [C1, C2, C3, C4, C5, C6, C7, C8, C9, C10, C11, C12];
type Seg = {cap: number; ini: number; fin: number; txt: string; pal?: [number, number][]};
const segs = datos.segs as unknown as Seg[];
const TOTAL = datos.total;
const CL = clips as unknown as Record<string, ClipDef & {en?: number; seg: number}>;
/** Fotograma en que se dicen unas palabras: tiempos reales si los hay; si no, proporcional al texto */
const reloj = (s: Seg, base: number) => (q: string) => {
  const i = s.txt.indexOf(q);
  if (i < 0) throw new Error(`No está "${q}" en: ${s.txt}`);
  const x = s.pal?.find((p) => p[0] >= i);
  return Math.round((x ? x[1] : (s.ini - 0) + ((s.fin - s.ini) * i) / s.txt.length) - base) - 5;
};
const Capitulo: React.FC<{n: number}> = ({n}) => {
  const mios = segs.map((s, i) => ({s, i})).filter((x) => x.s.cap === n), base = mios[0].s.ini - (n ? datos.pausaCap : 0);
  const finCap = segs.find((s) => s.cap === n + 1)?.ini ?? TOTAL + datos.pausaCap;
  const largo = finCap - datos.pausaCap - base;
  const claves: Clave[] = []; let ult: Cam | null = null;
  const sale = mios.map(({s, i}, j) => {
    const t = j ? s.ini - base - 4 : 0, sig = mios[j + 1]?.s.ini, d = (sig ? sig - base - 4 : largo) - t;
    const r = CAPS[n][j]({t, d, k: reloj(s, base)});
    if (r.cam) {
      const [lon, lat, zoom, incl = 0, giro = 0] = r.cam, c = {lon, lat, zoom, incl, giro};
      if (!ult) claves.push({f: -90, ...c, zoom: zoom * 0.72}, {f: 70, ...c});
      else { const [a, b, z, inc = 0, g = 0] = ult; claves.push({f: t - 6, lon: a, lat: b, zoom: z * 1.05, incl: inc, giro: g}, {f: t + Math.min(110, Math.round(d * 0.7)), ...c}); }
      ult = r.cam;
    }
    return {...r, t, d, i};
  });
  if (ult) { const [a, b, z, inc = 0, g = 0] = ult as Cam; claves.push({f: largo + 60, lon: a, lat: b, zoom: z * 1.08, incl: inc, giro: g}); }
  return <AbsoluteFill><Escena camara={claves} suelo={sale.map((x) => <React.Fragment key={x.i}>{x.suelo}</React.Fragment>)}>
    <Vineta fuerza={0.45} />
    {sale.map((x) => <React.Fragment key={x.i}>{x.hud}{x.src && <FuentePantalla texto={x.src} inicio={x.t + 14} dura={x.d - 14} />}</React.Fragment>)}
    {n > 0 && <Rotulo n={n} t={datos.caps[n]} inicio={6} dura={170} />}
    {Object.values(CL).filter((c) => segs[c.seg].cap === n).map((c, j) => { const s = segs[c.seg]; const a = Math.round((c.en ?? 0) * (s.fin - s.ini)) + s.ini - base; return <Clip key={'c' + j} c={c} inicio={a} dura={Math.min((c as unknown as {dura: number}).dura, largo - a)} />; })}
  </Escena></AbsoluteFill>;
};
const Video: React.FC = () => <AbsoluteFill style={{background: '#020B22'}}>{CAPS.map((_, n) => { const a = segs.find((s) => s.cap === n)!.ini - (n ? datos.pausaCap : 0); const b = segs.find((s) => s.cap === n + 1)?.ini; return <Sequence key={n} from={a} durationInFrames={(b ? b - datos.pausaCap : TOTAL) - a}><Capitulo n={n} /></Sequence>; })}</AbsoluteFill>;
export const Root: React.FC = () => <Composition id="Brexit" component={Video} width={2560} height={1440} fps={60} durationInFrames={TOTAL} />;
