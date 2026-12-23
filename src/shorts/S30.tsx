// La línea de Wallace: fauna asiática al oeste, australiana al este; Bali y Lombok a ±35 km
import React from 'react';
import {useCurrentFrame} from 'remotion';
import S from './s30.json'; import D from './s30_dur.json'; import P from './s30_pal.json';
import {back, C, camara, camino, cl, enMapa, Etq, FPS, hexEn, letra, Marco, mez, O, orden, ORO, Panel, Pide, Placa, pos, proy, rnd, ROJO, suave, suave5, Suelo, Svg, tiempos, Titulo, vis, MARES_ID} from './kit';
import {Gajah} from './util6'; import {Harimau, Kakatua, Kanguru, Komodo, OrangUtan} from './util7';
import GEO from './s3_geo.json'; import SG from './s17_geo.json';
const T = tiempos('s30', S, D, P), {L, W} = T, a = (i: string) => L(i).t0, z = (i: string) => L(i).t1;
const M = {id: 'id', C: GEO.C, rect: GEO.rect, E: GEO.E}, G = pos(M), DD = camino((GEO as any).es), g = (lo: number, la: number) => {const p = G(lo, la); return [p.X, p.Y];}, CEN = [1431, 1172];
const LIN = [[115.6, -14], [115.72, -10.5], [115.78, -8.6], [116.3, -7], [117.6, -4.6], [118.4, -2], [119.3, 0.6], [120.8, 2.8], [124, 4.4], [128, 5.6], [133, 7.5]].map(([o, l]) => g(o, l)), LEN = LIN.slice(1).map((p, i) => Math.hypot(p[0] - LIN[i][0], p[1] - LIN[i][1])), TOT = LEN.reduce((s, v) => s + v, 0), LD = 'M' + LIN.map((p) => p.map((v) => v.toFixed(1)).join(',')).join('L');
const OESTE = LD + 'L1700,300L700,300L700,1500Z', ESTE = LD + 'L2200,700L2200,1600L1400,1600Z', LOM = g(115.8, -8.6), BAL = g(115.2, -8.45), LMB = g(116.32, -8.6), SUM = g(102, -1), PAP = g(138, -4.6), C0 = a('l3') + 0.1;
const HX = SG.h.map((h: number[], i: number) => ({d: hexEn(h[0], h[1], SG.s * 1.03), r: 0.06 + h[2] * 0.8 + rnd(i) * 0.06, c: ['#c9a765', '#bf9c5b', '#a9a356', '#d3b475'][Math.floor(rnd(i + 4) * 4)]}));
const cam = camara((t) => C(SUM[0] + 45, SUM[1] - 25, 2.3 + t * 0.04, 40, -2), [{a: W('l1', 4) - 0.35, d: 0.7, f: (d) => C(PAP[0] - 25, PAP[1] - 35, 2.3 + d * 0.03, 40, 2)}, {a: a('l3') - 0.2, d: 0.9, f: (d) => C(CEN[0], CEN[1] - 20, 1.5 + d * 0.01, 34, 0)}, {a: a('l5') - 0.15, d: 0.8, f: (d) => C(CEN[0] - 95, CEN[1] - 25, 1.85 + d * 0.02, 38, -2)}, {a: a('l6') - 0.1, d: 0.9, f: (d) => C(CEN[0] + 130, CEN[1] - 10, 1.8 + d * 0.02, 38, 3)}, {a: a('l7') - 0.1, d: 1, f: (d) => C(LOM[0], LOM[1] - 9, 7.5 + d * 0.12, 38, 0)}, {a: a('l11') - 0.1, d: 1, f: (d) => C(CEN[0] - 50, CEN[1] - 25, 1.7 + d * 0.02, 34, 0)}, {a: a('l13') - 0.4, d: 0.9, f: (d) => C(CEN[0] + 20, CEN[1] - 25, 1.45 + d * 0.02, 36, 1)}], T.FIN);
const Comp: React.FC = () => {
  const t = useCurrentFrame() / FPS, c = cam(t), pr = proy(c), f = suave((t - T.FIN + 0.75) / 0.35), u = suave5((t - C0) / 1.9) * (1 - f), tin = suave((t - a('l4')) / 0.5) * (1 - f), cerca = vis(t, a('l7') + 0.3, a('l11') + 0.1, 0.4, 0.3), hie = suave((t - a('l11') + 0.05) / 1.0) * (1 - suave((t - a('l12') - 1.2) / 1.0)), gr = cerca > 0.5 ? 0.35 : 1;
  const an = (Q: React.FC<any>, lo: number, la: number, e: number, i: number, q: number, k: string, o: any = {}) => {const p = pr(...(g(lo, la) as [number, number]), 0), v = back((t - i) / 0.35) * (1 - suave((t - q) / 0.25)); return t > i && v > 0.02 ? {o: p.y, n: <Svg key={k}><Q x={p.x} y={p.y - 46 * e} e={e * v} t={t} {...o} /></Svg>} : null;};
  const FI = a('l7') - 0.15, F2 = T.FIN - 0.75, its = [
    an(Harimau, 101.6, -1.4, 1.5, 0.1, W('l1', 5) + 0.1, 'h0'), an(Kanguru, 139, -5.2, 1.5, a('l2') + 0.1, a('l3') + 0.1, 'k0'),
    an(Harimau, 100.8, -0.2, 1.1, W('l5', 1) - 0.1, FI, 'h1'), an(Gajah, 104.6, -4.0, 1.1, W('l5', 2) - 0.1, FI, 'g1'), an(OrangUtan, 113.6, -1.2, 1.15, W('l5', 3) - 0.1, FI, 'o1'), an(Kakatua, 121.4, -3.2, 1.05, W('l6', 1) - 0.1, FI, 'c1'), an(Kanguru, 138.4, -5, 1.15, W('l6', 2) - 0.1, FI, 'k1'), an(Komodo, 121, -9.6, 1.0, W('l6', 4) - 0.1, FI, 'm1'),
    an(Harimau, 101.4, -0.8, 0.95, a('l11') + 0.2, F2, 'h2'), an(OrangUtan, 113.6, -1.2, 0.95, a('l11') + 0.3, F2, 'o2'), an(Kakatua, 121.4, -3.2, 0.9, a('l11') + 0.4, F2, 'c2'), an(Kanguru, 138.4, -5, 0.95, a('l11') + 0.5, F2, 'k2'),
    enMapa(T, t, pr, c.z, 'id', ...(cerca > 0.5 || (t > a('l7') && t < a('l11')) ? [BAL[0] - 9, BAL[1] + 9] : t < a('l3') - 0.2 ? [SUM[0] + 48, SUM[1] + 25] : g(110.5, -7.2)) as [number, number], cerca > 0.3 ? 7 : 27, t < a('l3') ? 'duda' : t > a('l10') && t < a('l11') ? 'nervioso' : 'feliz', {agua: cerca > 0.3}),
    enMapa(T, t, pr, c.z, 'my', ...(cerca > 0.5 || (t > a('l7') && t < a('l11')) ? [BAL[0] - 7, BAL[1] - 12] : t > W('l1', 5) - 0.4 && t < a('l3') ? [PAP[0] - 45, PAP[1] + 8] : g(103.6, 4)) as [number, number], cerca > 0.3 ? 6.4 : 27, t > a('l7') - 0.1 && t < a('l8') ? 'miedo' : 'duda', {agua: cerca > 0.3}),
    t > a('l6') - 0.5 && t < a('l7') + 0.2 && enMapa(T, t, pr, c.z, 'au', ...(g(131, -13.5) as [number, number]), 40 * back((t - a('l6') + 0.5) / 0.35), 'chulo'), t > a('l12') - 0.5 && f < 0.9 && enMapa(T, t, pr, c.z, 'gb', ...(g(109.5, 5.5) as [number, number]), 42 * back((t - a('l12') + 0.5) / 0.35) * (1 - f), 'chulo', {agua: true}), t > a('l13') - 0.6 && enMapa(T, t, pr, c.z, 'pg', ...(g(144.5, -6) as [number, number]), 38 * back((t - a('l13') + 0.6) / 0.4) * (1 - suave((t - T.FIN + 0.6) / 0.25)), 'feliz')];
  const pb = pr(BAL[0] + 4.6, BAL[1] + 1, 0), pl = pr(LMB[0] - 4.2, LMB[1] - 0.5, 0), rot = (x: string, i: number, q: number, s: number, col = '#ffd84a') => {const v = vis(t, i, q, 0.25, 0.2); return v > 0.02 && <div key={x} style={{position: 'absolute', left: 0, right: 0, top: 170, ...letra(s, col), transform: `rotate(-3deg) scale(${v})`}}>{x}</div>;};
  return <Marco T={T} t={t} golpes={[[a('l4') + 0.1, 9]]} encima={<>
    <Titulo T={T} t={t} hasta={a('l3') + 0.1} tam={92}>GARIS RAHASIA<br /><ORO tam={124}>DI INDONESIA</ORO></Titulo>
    {rot('GARIS WALLACE', W('l4', 1) - 0.05, a('l5') + 0.1, 142)}{rot('BARAT: ASIA', a('l5') + 0.15, a('l6'), 128, '#ffb060')}{rot('TIMUR: AUSTRALIA', a('l6') + 0.1, a('l7'), 116, '#9df07a')}{rot('±35 km', W('l8', 1), a('l9') + 0.1, 170)}{rot('−120 m, TETAP LAUT!', a('l11') + 0.2, a('l12') - 0.05, 98, '#8fe0ff')}{rot('1859', W('l12', 3), a('l13') - 0.1, 190)}
    <Pide T={T} t={t} a={a('l13') + 0.15} top={250}>Barat atau timur? 👇</Pide></>}>
    <Suelo m={M} c={c} t={t} mares={MARES_ID}>
      {hie > 0.01 && HX.map((h: any, k: number) => hie > h.r && <path key={k} d={h.d} fill={h.c} />)}<Placa d={DD} />
      {tin > 0.01 && <><path d={OESTE} fill="#ff9a3c" opacity={0.2 * tin * gr} /><path d={ESTE} fill="#7be05a" opacity={0.2 * tin * gr} /></>}
      {u > 0.01 && <g fill="none" strokeLinecap="round" strokeLinejoin="round" strokeDasharray={`${TOT * u} ${TOT * 2}`} opacity={1 - f}><path d={LD} stroke={O} strokeWidth={cerca > 0.4 ? 3.6 : 17} /><path d={LD} stroke="#ff3d5a" strokeWidth={cerca > 0.4 ? 2.1 : 9} /></g>}
      {cerca > 0.05 && t > a('l10') - 0.2 && Array.from({length: 9}, (_, k) => {const q = (t * 0.9 + k / 9) % 1; return <path key={k} d={`M${LOM[0] - 3.4 + (k % 3) * 3.2},${LOM[1] - 16 + q * 34}v4m-1.4,-1.6l1.4,1.8l1.4,-1.8`} fill="none" stroke="#dff4ff" strokeWidth={0.9} strokeLinecap="round" opacity={Math.sin(Math.PI * q)} />;})}</Suelo>
    <Svg>{cerca > 0.05 && t > a('l7') + 0.8 && t < a('l10') && (() => {const v = vis(t, a('l7') + 0.8, a('l10') - 0.1, 0.3, 0.25), x1 = mez(pb.x, pl.x, v); return <g strokeLinecap="round" fill="none" opacity={v}>{[[O, 22], ['#ffd84a', 11]].map(([k, w]) => <path key={k as string} d={`M${pb.x},${pb.y}L${x1},${mez(pb.y, pl.y, v)}M${pb.x},${pb.y - 26}v52M${x1},${pl.y - 26}v52`} stroke={k as string} strokeWidth={w as number} />)}</g>;})()}</Svg>
    {orden(its)}
    {([['BALI', BAL[0] - 3, BAL[1] - 6], ['LOMBOK', LMB[0] + 2, LMB[1] - 6]] as [string, number, number][]).map(([n, x, y]) => {const q = pr(x, y, 0); return <Etq key={n} x={cl(q.x, 170, 900)} y={q.y - 60} v={cerca} tam={60} fondo="#ffd84a">{n}</Etq>;})}
  </Marco>;
};
export const Short30 = {Comp, DUR: T.DUR};
