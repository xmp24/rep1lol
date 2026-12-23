// El amanecer cruza Indonesia: 45° de longitud = 3 horas (cálculo de equinoccio)
import React from 'react';
import {useCurrentFrame} from 'remotion';
import S from './s29.json'; import D from './s29_dur.json'; import P from './s29_pal.json';
import {back, C, camara, camino, cl, Confeti, enMapa, Etq, FPS, letra, Marco, mez, miles, O, orden, ORO, Panel, Pide, Placa, pos, proy, rnd, ROJO, suave, suave5, Suelo, Svg, tiempos, Titulo, vis, MARES_ID} from './kit';
import {Ayam, Surya} from './util7';
import GEO from './s3_geo.json'; import HG from './s13_geo.json';
const T = tiempos('s29', S, D, P), {L, W} = T, a = (i: string) => L(i).t0, z = (i: string) => L(i).t1;
const M = {id: 'id', C: GEO.C, rect: GEO.rect, E: GEO.E}, G = pos(M), DD = camino((GEO as any).es), g = (lo: number, la: number) => {const p = G(lo, la); return [p.X, p.Y];}, CEN = [1431, 1172];
const KT: [number, number][] = [[0, 151], [a('l2'), 148], [a('l3') + 0.1, 140.4], [a('l5'), 137.5], [a('l6') + 0.05, 119.4], [a('l8'), 118.2], [W('l9', 0), 115.2], [W('l9', 1), 106.8], [W('l9', 2), 98.7], [W('l10', 1), 95.3], [a('l11'), 90], [a('l13'), 70], [T.FIN - 0.75, 66], [T.FIN - 0.1, 151], [99, 151]];
const sol = (t: number) => {let s = 0, n = 0; for (let j = -4; j <= 4; j++) {const x = cl(t + j * 0.03, 0, 90), w = Math.exp(-(j * j) / 8); let k = 0; while (x > KT[k + 1][0]) k++; s += w * mez(KT[k][1], KT[k + 1][1], (x - KT[k][0]) / (KT[k + 1][0] - KT[k][0])); n += w;} return s / n;};
const CIU: [string, number, number, number, number][] = [['MERAUKE', 140.4, -8.5, a('l3'), a('l5') + 0.1], ['MAKASSAR', 119.4, -5.15, a('l6'), a('l7') + 0.3], ['BALI', 115.2, -8.65, W('l9', 0), W('l9', 1) + 0.25], ['JAKARTA', 106.8, -6.2, W('l9', 1), W('l9', 2) + 0.25], ['MEDAN', 98.7, 3.6, W('l9', 2), a('l10') + 0.15], ['SABANG', 95.32, 5.89, a('l10') + 0.3, a('l11') + 0.2]];
const LUZ = HG.h.filter((_: number[], i: number) => i % 6 === 2).map((h: number[], i: number) => ({x: h[0], y: h[1], r: rnd(i)})), MER = g(140.4, -8.5), MAK = g(119.4, -5.15), SAB = g(95.32, 5.89);
const cam = camara((t) => C(CEN[0] + 90 + t * 5, CEN[1] - 40, 1.65, 38, 2), [{a: a('l3') - 0.5, d: 0.9, f: (d) => C(MER[0] - 25, MER[1] - 40, 2.3 + d * 0.04, 40, -3)}, {a: a('l5') - 0.05, d: 1.3, f: (d) => C(MAK[0] - 10, MAK[1] - 40, 2.4 + d * 0.05, 40, 3)}, {a: a('l8') - 0.3, d: 0.9, f: (d) => C(CEN[0], CEN[1] - 40, 1.45, 36, 0)}, {a: a('l9') - 0.15, d: 0.7, f: (d) => C(mez(g(115, -8)[0], g(99, 2)[0], suave(d / 2.6)), mez(g(115, -8)[1], g(99, 2)[1], suave(d / 2.6)) - 40, 2.1, 40, -2)}, {a: a('l10') - 0.05, d: 0.7, f: (d) => C(SAB[0] + 55, SAB[1] - 10, 2.5 + d * 0.04, 40, 2)}, {a: a('l11') - 0.15, d: 0.9, f: (d) => C(CEN[0], CEN[1] - 40, 1.38 + d * 0.01, 36, 0)}, {a: a('l12') - 0.1, d: 0.8, f: (d) => C(MER[0] - 30, MER[1] - 40, 2.1 + d * 0.04, 40, 3)}, {a: a('l13') - 0.35, d: 0.8, f: (d) => C(CEN[0] + 85, CEN[1] + 10, 1.6 + d * 0.02, 38, 0)}], T.FIN);
const Comp: React.FC = () => {
  const t = useCurrentFrame() / FPS, c = cam(t), pr = proy(c), lo = sol(t), min = Math.max(0, Math.min(181, ((140.4 - lo) / 15) * 60)), h = Math.floor(min / 60 + 0.001), mm = Math.floor(min % 60), sp = pr(...(g(lo + 3.2, 7.6) as [number, number]), 0), vel = vis(t, W('l8', 1), a('l9') - 0.05, 0.25, 0.2), reg = vis(t, a('l11') + 0.1, a('l12'), 0.3, 0.25), gA = vis(t, a('l6') + 0.1, a('l8'), 0.25, 0.25), cal = vis(t, a('l12'), a('l13') - 0.2, 0.3, 0.3);
  const noche = (d: number) => {const x = lo - d; if (x < 62) return ''; const n = Array.from({length: 13}, (_, k) => g(x, -60 + k * 10)); return 'M' + n.map((q) => q.map((v) => v.toFixed(0)).join(',')).join('L') + `L${n[12][0].toFixed(0)},-3500L-4500,-3500L-4500,4500L${n[0][0].toFixed(0)},4500Z`;};
  const my = t > a('l6') && t < a('l8') - 0.2 ? [MAK[0] + 92, MAK[1] - 34] : g(103.2, 3.8), osc = (x: number) => x < lo;
  const idp = t < a('l3') - 0.4 ? [CEN[0] + 75, CEN[1] - 20] : t < a('l5') + 0.3 ? [MER[0] - 26, MER[1] - 20] : t < a('l8') - 0.2 ? [MAK[0] - 18, MAK[1] - 6] : t < a('l9') - 0.1 ? [CEN[0] - 10, CEN[1] + 5] : t < a('l10') ? [g(110.5, -7)[0], g(110.5, -7)[1] - 20] : t < a('l11') - 0.1 ? [SAB[0] + 42, SAB[1] + 32] : t < a('l12') - 0.1 ? [CEN[0], CEN[1]] : t < a('l13') - 0.3 ? [MER[0] - 26, MER[1] - 20] : [CEN[0] + 75, CEN[1] - 20];
  const its = [enMapa(T, t, pr, c.z, 'id', idp[0], idp[1], c.z > 2 ? 30 : 42, cal > 0.5 ? 'nervioso' : 'feliz'), enMapa(T, t, pr, c.z, 'my', my[0], my[1], c.z > 2 ? 28 : 38, osc(103) && t < a('l5') ? 'pasota' : t > a('l11') - 0.1 ? 'miedo' : 'duda', {agua: t > a('l6') && t < a('l8') - 0.2}),
    t > a('l4') - 0.5 && t < a('l6') && enMapa(T, t, pr, c.z, 'pg', g(145.6, -6)[0], g(145.6, -6)[1], 32 * back((t - a('l4') + 0.5) / 0.35), 'feliz'), t > a('l13') - 0.6 && enMapa(T, t, pr, c.z, 'au', g(131, -16)[0], g(131, -16)[1], 58 * back((t - a('l13') + 0.6) / 0.4) * (1 - suave((t - T.FIN + 0.6) / 0.25)), 'pasota')];
  const ga = pr(MAK[0] + 24, MAK[1] + 12, 0);
  return <Marco T={T} t={t} encima={<>
    <Titulo T={T} t={t} hasta={a('l3') - 0.2} tam={92}>MATAHARI TERBIT<br /><ORO tam={104}>MERAUKE → SABANG</ORO></Titulo>
    <Panel v={vis(t, a('l3') + 0.1, T.FIN - 0.75, 0.3, 0.2)} h={160}><div style={{position: 'absolute', left: 30, top: 14, fontSize: 36, color: '#7a5a2a'}}>SEJAK MATAHARI TERBIT DI MERAUKE</div><div style={{position: 'absolute', left: 28, top: 58, fontSize: 84, lineHeight: 1, color: '#d62f2a', fontVariantNumeric: 'tabular-nums'}}>{h} <span style={{fontSize: 44, color: O}}>JAM</span> {String(mm).padStart(2, '0')} <span style={{fontSize: 44, color: O}}>MENIT</span></div></Panel>
    {vel > 0.02 && <div style={{position: 'absolute', left: 0, right: 0, top: 320, ...letra(140), transform: `rotate(-3deg) scale(${vel})`}}>±1.670<br /><span style={{fontSize: 84, color: '#fff'}}>km/JAM</span></div>}
    {reg > 0.02 && <div style={{position: 'absolute', left: 0, right: 0, top: 320, ...letra(170), transform: `rotate(-3deg) scale(${reg})`}}>3 JAM!</div>}
    <Confeti t={t} a={W('l10', 2)} /><Pide T={T} t={t} a={a('l13') + 0.15} top={320}>Jam berapa? 👇</Pide></>}>
    <Suelo m={M} c={c} t={t} mares={MARES_ID} barcos={[[91, -6], [130, 4]]} ballenas={[[136, 8.5], [98, -13]]}><Placa d={DD} />
      {Array.from({length: 20}, (_, k) => k * 0.24).map((d) => <path key={d} d={noche(d)} fill="#060d2e" opacity={0.065} />)}
      {lo > 64 && lo < 150 && [[16, 0.22], [7, 0.55]].map(([w, o]) => <path key={w} d={'M' + Array.from({length: 13}, (_, k) => g(lo, -60 + k * 10).map((v) => v.toFixed(0)).join(',')).join('L')} fill="none" stroke="#ffc861" strokeWidth={w} opacity={o} />)}
      {LUZ.map((q: any, i: number) => {const lx = 118 + (q.x - 1430) / 14.45, v = suave((lo - lx) / 2.5) * (0.65 + 0.35 * Math.sin(t * 4 + i)); return v > 0.03 && <g key={i} opacity={v}><circle cx={q.x} cy={q.y} r={5.5} fill="#ffc861" opacity={0.3} /><circle cx={q.x} cy={q.y} r={1.9} fill="#fff1c4" /></g>;})}</Suelo>
    <Svg>{lo > 84 && <Surya x={cl(sp.x, -300, 1400)} y={sp.y} e={0.95} t={t} />}{cal > 0.02 && <><Surya x={820} y={470} e={1.25 * cal} t={t} />{[0, 1, 2, 3].map((k) => <path key={k} d={`M${200 + k * 210},1330q${22 * Math.sin(t * 5 + k)},-40 0,-80t0,-80`} fill="none" stroke="#ff9a3c" strokeWidth={12} strokeLinecap="round" opacity={0.7 * cal} />)}</>}{gA > 0.02 && <Ayam x={ga.x + 70} y={ga.y} e={1.35 * gA} t={t} />}</Svg>
    {orden(its)}
    {CIU.map(([n, o, l, i, f]) => {const q = pr(...(g(o, l) as [number, number]), 0), v = vis(t, i, f, 0.22, 0.2); return v > 0.02 && <Etq key={n} x={cl(q.x, 200, 880)} y={q.y + 74} v={v} tam={58} fondo="#ffd84a">{n}</Etq>;})}
  </Marco>;
};
export const Short29 = {Comp, DUR: T.DUR};
