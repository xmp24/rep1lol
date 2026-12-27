import React from 'react';
import {staticFile} from 'remotion';
import {Flag, FlagDot, Eyes, Acc, Shade, RATIO, INK, Expr} from './HospChars';
import TL from './tl.json';
export {INK, Flag, FlagDot, TL};
export type Line = {i: string; w: string; x: string; t: number; d: number; e: any; s: string; v?: number[]; a?: string; dato?: number};
export const LINES = TL.lines as unknown as Line[];
const AA = TL.A as Record<string, {t: number; d: number}>;
export const A = (n: string) => { if (!AA[n]) throw new Error('falta acto ' + n); return AA[n].t; };
export const AE = (n: string) => A(n) + AA[n].d;
export const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const io = (u: number) => { u = cl(u); return u * u * (3 - 2 * u); };
export const eo = (u: number) => 1 - Math.pow(1 - cl(u), 3);
export const ei = (u: number) => Math.pow(cl(u), 2.4);
export const back = (u: number) => { u = cl(u); const c = 1.9; return 1 + (c + 1) * Math.pow(u - 1, 3) + c * Math.pow(u - 1, 2); };
export const pr = (t: number, a: number, d = 1) => cl((t - a) / d);
export const lerp = (a: number, b: number, u: number) => a + (b - a) * u;
export const sin = Math.sin, cos = Math.cos, PI = Math.PI, abs = Math.abs;
export const rnd = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
// fotogramas clave: [t0, dur, ...valores] -> desde t0 viaja a esos valores en dur
export const KF = (t: number, ks: number[][], ease: (u: number) => number = io): number[] => {
  let v = ks[0].slice(2);
  for (let i = 1; i < ks.length; i++) { const k = ks[i]; if (t <= k[0]) break; const u = ease(cl((t - k[0]) / Math.max(.001, k[1]))); v = v.map((a, j) => lerp(a, k[2 + j], u)); }
  return v;
};
export const img = (n: string) => staticFile('bg/' + n + '.webp');

// ------------------------------------------------ personajes
const HAT: Record<string, string[]> = {ES: ['carnation'], FR: ['beret'], UK: ['tophat'], SE: ['beanie'], NL: ['tulip'], CH: ['cap'], DE: ['tirol'], IT: ['gafas'], PT: ['bigote'], GR: ['laurel'], MA: ['fez'], VA: ['halo'], MX: ['sombrero'], US: ['cap'], CA: ['toque'], JP: ['headband'], AR: ['scarfar'], EG: ['nemes'], RB: ['antena'], KR: [], AD: ['snowcap'], RU: ['earmuffs'], CN: ['bowtie'], BR: ['headband'], IN: [], PA: ['panama'], ID: ['songkok'], PH: ['strawhat'], UY: ['beret'], AU: ['akubra'], NZ: ['beanie'], MC: ['monocle'], LU: ['bowred'], IS: ['helmet'], DK: ['scarf'], SN: ['songkok'], GH: ['bowtie'], AT: ['tirol'], TV: ['flower'], JD: ['peluca'], PK: ['cap']};
const Extra: React.FC<{a: string; r: number; t: number}> = ({a, r, t}) => {
  const sw = r * .05;
  if (a === 'tirol') return <g transform={`translate(${.02 * r},${-.8 * r}) rotate(-7)`}><ellipse cy={.08 * r} rx={.72 * r} ry={.13 * r} fill="#3f6b3a" stroke={INK} strokeWidth={sw} /><path d={`M${-.44 * r},${.04 * r} Q${-.4 * r},${-.4 * r} ${-.08 * r},${-.44 * r} Q0,${-.32 * r} ${.1 * r},${-.44 * r} Q${.42 * r},${-.4 * r} ${.44 * r},${.04 * r} Z`} fill="#4f8248" stroke={INK} strokeWidth={sw} /><path d={`M${-.44 * r},${-.02 * r} Q0,${.06 * r} ${.44 * r},${-.02 * r}`} stroke="#d9b44a" strokeWidth={sw * 2} fill="none" /><path d={`M${.34 * r},${-.04 * r} q${.1 * r},${-.34 * r} ${.34 * r + sin(t * .06) * .04 * r},${-.5 * r} q${-.02 * r},${.34 * r} ${-.24 * r},${.52 * r} Z`} fill="#d7263d" stroke={INK} strokeWidth={sw * .8} /></g>;
  if (a === 'gafas') return <g transform={`translate(0,${-.66 * r}) rotate(-5)`}><path d={`M${-.72 * r},${.04 * r} Q0,${-.2 * r} ${.72 * r},${.04 * r}`} stroke={INK} strokeWidth={sw * 1.4} fill="none" />{[-.3, .3].map((x) => <rect key={x} x={(x - .25) * r} y={-.2 * r} width={.48 * r} height={.27 * r} rx={.1 * r} fill="#2a2440" stroke={INK} strokeWidth={sw} />)}<path d={`M${-.46 * r},${-.12 * r} l${.12 * r},0 M${.14 * r},${-.12 * r} l${.12 * r},0`} stroke="#fff" strokeWidth={sw} opacity={.7} /></g>;
  if (a === 'bigote') return <path d={`M0,${.16 * r} Q${-.14 * r},${.08 * r} ${-.3 * r},${.18 * r} Q${-.42 * r},${.26 * r} ${-.54 * r},${.12 * r} Q${-.46 * r},${.38 * r} ${-.24 * r},${.33 * r} Q${-.08 * r},${.32 * r} 0,${.2 * r} Q${.08 * r},${.32 * r} ${.24 * r},${.33 * r} Q${.46 * r},${.38 * r} ${.54 * r},${.12 * r} Q${.42 * r},${.26 * r} ${.3 * r},${.18 * r} Q${.14 * r},${.08 * r} 0,${.16 * r} Z`} fill="#4a2c1a" stroke={INK} strokeWidth={sw * .7} transform={`translate(${-.03 * r},${-.05 * r})`} />;
  if (a === 'laurel') return <g>{[-1, 1].map((d) => <g key={d}>{[0, 1, 2, 3, 4].map((i) => { const an = -PI / 2 + d * (.18 + i * .24); return <ellipse key={i} transform={`translate(${cos(an) * r * .98},${sin(an) * r * .98}) rotate(${an * 57.3 + 90 + d * 38})`} rx={.17 * r} ry={.07 * r} fill={i % 2 ? '#6fae45' : '#4f8a34'} stroke={INK} strokeWidth={sw * .6} />; })}</g>)}</g>;
  if (a === 'fez') return <g transform={`translate(${.02 * r},${-.82 * r}) rotate(5)`}><path d={`M${-.42 * r},${.1 * r} L${-.32 * r},${-.42 * r} H${.32 * r} L${.42 * r},${.1 * r} Q0,${.2 * r} ${-.42 * r},${.1 * r} Z`} fill="#a3172c" stroke={INK} strokeWidth={sw} /><path d={`M0,${-.42 * r} Q${.4 * r},${-.5 * r} ${.44 * r + sin(t * .09) * .05 * r},${-.08 * r}`} stroke="#e6b422" strokeWidth={sw} fill="none" /><path d={`M${.44 * r + sin(t * .09) * .05 * r},${-.1 * r} l${-.05 * r},${.18 * r} h${.1 * r} Z`} fill="#e6b422" /></g>;
  if (a === 'halo') return <g transform={`translate(0,${-1.24 * r + sin(t * .07) * .05 * r}) rotate(${sin(t * .05) * 5})`}><ellipse rx={.52 * r} ry={.15 * r} fill="none" stroke={INK} strokeWidth={.17 * r} /><ellipse rx={.52 * r} ry={.15 * r} fill="none" stroke="#ffd84d" strokeWidth={.1 * r} /></g>;
  if (a === 'barba') return <path d={`M${-.8 * r},${.12 * r} Q${-.62 * r},${.34 * r} ${-.34 * r},${.2 * r} Q0,${.12 * r} ${.3 * r},${.2 * r} Q${.6 * r},${.34 * r} ${.78 * r},${.12 * r} Q${.96 * r},${.9 * r} ${.5 * r},${1.3 * r} Q${.34 * r},${1.12 * r} ${.24 * r},${1.52 * r + sin(t * .05) * .05 * r} Q${.02 * r},${1.26 * r} ${-.2 * r},${1.6 * r + sin(t * .05 + 1) * .05 * r} Q${-.3 * r},${1.2 * r} ${-.56 * r},${1.28 * r} Q${-1 * r},${.86 * r} ${-.8 * r},${.12 * r} Z M${-.22 * r},${.36 * r} Q${-.03 * r},${.56 * r} ${.18 * r},${.36 * r} Q${-.03 * r},${.27 * r} ${-.22 * r},${.36 * r} Z`} fill="#f4f1ea" fillRule="evenodd" stroke={INK} strokeWidth={sw} strokeLinejoin="round" />;
  if (a === 'peluca') return <g>{[-1, 1].map((d) => [0, 1, 2].map((i) => <ellipse key={d + '' + i} cx={d * (.86 + i * .06) * r} cy={(-.34 + i * .36) * r} rx={.22 * r} ry={.19 * r} fill="#fff" stroke={INK} strokeWidth={sw} />))}{[-.5, -.17, .17, .5].map((q) => <circle key={q} cx={q * r} cy={(-.92 + abs(q) * .3) * r} r={.25 * r} fill="#fff" stroke={INK} strokeWidth={sw} />)}</g>;
  if (a === 'venda') return <g><path d={`M${-1.0 * r},${-.34 * r} Q0,${-.5 * r} ${1.0 * r},${-.34 * r} L${1.0 * r},${.12 * r} Q0,${.02 * r} ${-1.0 * r},${.12 * r} Z`} fill="#d7263d" stroke={INK} strokeWidth={sw} /><path d={`M${.96 * r},${-.12 * r} q${.3 * r},${-.2 * r + sin(t * .08) * .05 * r} ${.5 * r},${-.02 * r} l${-.12 * r},${.12 * r} Z M${.96 * r},${-.08 * r} q${.24 * r},${.1 * r} ${.4 * r},${.36 * r + sin(t * .07) * .05 * r} l${-.18 * r},${.02 * r} Z`} fill="#b01f35" stroke={INK} strokeWidth={sw * .8} /></g>;
  if (a === 'antena') return <g><path d={`M0,${-.96 * r} V${-1.36 * r}`} stroke={INK} strokeWidth={sw * 1.6} /><circle cy={-1.44 * r} r={.12 * r} fill={sin(t * .12) > 0 ? '#ff5a4e' : '#ffb3ac'} stroke={INK} strokeWidth={sw} />{[-1, 1].map((d) => <rect key={d} x={d * .98 * r - .09 * r} y={-.26 * r} width={.18 * r} height={.4 * r} rx={.05 * r} fill="#8fa6c4" stroke={INK} strokeWidth={sw} />)}</g>;
  if (a === 'nemes') return <g><path d={`M${-.98 * r},${.3 * r} Q${-1.18 * r},${-.5 * r} ${-.52 * r},${-.9 * r} Q0,${-1.2 * r} ${.52 * r},${-.9 * r} Q${1.18 * r},${-.5 * r} ${.98 * r},${.3 * r} L${.8 * r},${-.1 * r} Q${.62 * r},${-.52 * r} 0,${-.55 * r} Q${-.62 * r},${-.52 * r} ${-.8 * r},${-.1 * r} Z`} fill="#f2c230" stroke={INK} strokeWidth={sw} strokeLinejoin="round" />{[-.7, -.42, -.14, .14, .42, .7].map((q) => <path key={q} d={`M${q * r},${(-.95 + abs(q) * .35) * r} L${q * 1.05 * r},${(-.6 + abs(q) * .28) * r}`} stroke="#1f5fb0" strokeWidth={sw * 1.7} />)}<path d={`M0,${-.62 * r} q${-.12 * r},${-.2 * r} 0,${-.4 * r} q${.14 * r},${.2 * r} 0,${.4 * r}`} fill="#1f9a6a" stroke={INK} strokeWidth={sw * .7} /></g>;
  if (a === 'apron') return <g><path d={`M${-.62 * r},${.34 * r} Q0,${.5 * r} ${.6 * r},${.34 * r} L${.66 * r},${.82 * r} Q0,${1.16 * r} ${-.68 * r},${.82 * r} Z`} fill="#ff9ab8" stroke={INK} strokeWidth={sw} /><rect x={-.2 * r} y={.58 * r} width={.36 * r} height={.24 * r} rx={.05 * r} fill="#fff" stroke={INK} strokeWidth={sw * .7} /></g>;
  if (a === 'silbato') return <g><path d={`M${-.6 * r},${.42 * r} Q0,${.82 * r} ${.34 * r},${.52 * r}`} stroke="#d7263d" strokeWidth={sw} fill="none" /><g transform={`translate(${.32 * r},${.36 * r})`}><rect x={-.05 * r} y={-.1 * r} width={.4 * r} height={.16 * r} rx={.04 * r} fill="#ffd34d" stroke={INK} strokeWidth={sw * .8} /><circle cx={.02 * r} cy={.02 * r} r={.15 * r} fill="#ffd34d" stroke={INK} strokeWidth={sw * .8} /></g></g>;
  if (a === 'buceo') return <g transform={`translate(${-.03 * r},${-.12 * r})`}><path d={`M${-.98 * r},${-.06 * r} H${.98 * r}`} stroke="#22314f" strokeWidth={.14 * r} /><rect x={-.62 * r} y={-.34 * r} width={1.2 * r} height={.62 * r} rx={.24 * r} fill="#9fe0f5" opacity={.42} /><rect x={-.62 * r} y={-.34 * r} width={1.2 * r} height={.62 * r} rx={.24 * r} fill="none" stroke="#ff8c2e" strokeWidth={.1 * r} /><path d={`M${-.46 * r},${-.2 * r} l${.2 * r},0`} stroke="#fff" strokeWidth={sw} opacity={.8} /></g>;
  if (a === 'manta') return <path d={`M${-1.02 * r},${.1 * r} Q0,${-.12 * r} ${1.02 * r},${.1 * r} L${1.1 * r},${1.02 * r} H${-1.1 * r} Z`} fill="#4a78b5" stroke={INK} strokeWidth={sw} />;
  return <Acc a={a} r={r} t={t} />;
};
export const SH: Record<string, [string, string, string]> = {DE: ['#ffce2e', '#1b1430', 'A'], FR: ['#2b5fd9', '#ffffff', 'F'], ES: ['#d7263d', '#ffd34d', 'E']};
const Mouth: React.FC<{r: number; e: string; o: number; sleep?: boolean}> = ({r, e, o, sleep}) => {
  const y = .3 * r, w = (e === 'shock' ? .13 : .2) * r, x = -.03 * r, sw = r * .055;
  if (sleep) return <ellipse cx={x} cy={y} rx={.07 * r} ry={.09 * r} fill="#6b1626" stroke={INK} strokeWidth={sw * .8} />;
  if (o > .12 || e === 'laugh' || e === 'shock' && o >= 0) {
    const h = r * (e === 'laugh' ? .2 + .12 * o : e === 'shock' ? .1 + .16 * o : .05 + .24 * o), sad = e === 'sad' || e === 'cry';
    const d = e === 'laugh' || e === 'happy' || e === 'proud' ? `M${x - w * 1.25},${y - h * .4} H${x + w * 1.25} Q${x + w},${y + h * 1.3} ${x},${y + h * 1.3} Q${x - w},${y + h * 1.3} ${x - w * 1.25},${y - h * .4} Z` : `M${x - w},${y} Q${x - w},${y - h} ${x},${y - h * (sad ? 1.1 : .9)} Q${x + w},${y - h} ${x + w},${y} Q${x + w},${y + h} ${x},${y + h * (sad ? .7 : 1)} Q${x - w},${y + h} ${x - w},${y} Z`;
    return <g><path d={d} fill="#5a1020" stroke={INK} strokeWidth={sw} strokeLinejoin="round" /><ellipse cx={x} cy={y + h * .62} rx={w * .62} ry={h * .34} fill="#ff6b7d" /></g>;
  }
  const k: Record<string, string> = {normal: `M${x - w * .7},${y} Q${x},${y + .06 * r} ${x + w * .7},${y}`, happy: `M${x - w},${y - .04 * r} Q${x},${y + .17 * r} ${x + w},${y - .04 * r}`, proud: `M${x - w},${y - .02 * r} Q${x + .04 * r},${y + .14 * r} ${x + w},${y - .07 * r}`, smug: `M${x - w * .8},${y + .02 * r} Q${x + .1 * r},${y + .1 * r} ${x + w},${y - .08 * r}`, sad: `M${x - w * .8},${y + .08 * r} Q${x},${y - .08 * r} ${x + w * .8},${y + .08 * r}`, cry: `M${x - w},${y + .08 * r} q${w * .5},${-.12 * r} ${w},0 t${w},0`, angry: `M${x - w},${y + .06 * r} Q${x},${y - .06 * r} ${x + w},${y + .06 * r}`, scared: `M${x - w},${y} q${w * .33},${-.08 * r} ${w * .66},0 t${w * .66},0 t${w * .66},0`, dead: `M${x - w * .8},${y} H${x + w * .8}`, calm: `M${x - w * .7},${y} Q${x},${y + .06 * r} ${x + w * .7},${y}`};
  return <path d={k[e] || (e === 'furious' ? k.angry : k.normal)} stroke={INK} strokeWidth={sw * 1.3} fill="none" strokeLinecap="round" />;
};
export type BP = {c: string; r: number; e?: string; f: number; look?: number; lookY?: number; sx?: number; sy?: number; rot?: number; acc?: string[]; hat?: boolean; shirt?: string; o?: number; burn?: number; tom?: number; sleep?: boolean; sil?: string; dirt?: number};
export const Ball: React.FC<BP> = ({c, r, e = 'normal', f, look = 0, lookY = 0, sx = 1, sy = 1, rot = 0, acc = [], hat = true, shirt, o = 0, burn = 0, tom = 0, sleep, sil, dirt = 0}) => {
  const id = `${c}${Math.round(r)}`, seed = c.charCodeAt(0) * 7 + c.charCodeAt(1), per = 170 + seed % 90, bl = (f + seed * 13) % per < 7 ? 1 : 0;
  const pad = r * 2.4, ra = RATIO[c] || 1.5, fw = 2 * r * ra * .95, fh = 2 * r;
  const A_ = [...(hat ? HAT[c] || [] : []), ...acc];
  const ex = (sleep ? 'calm' : e === 'calm' ? (c === 'SE' ? 'smug' : c === 'ES' ? 'happy' : 'normal') : e) as Expr;
  if (sil) return <svg width={pad * 2} height={pad * 2} viewBox={`${-pad} ${-pad} ${pad * 2} ${pad * 2}`} style={{overflow: 'visible', position: 'absolute', left: -pad, top: -pad}}><g transform={`rotate(${rot}) scale(${sx},${sy})`}><circle r={r} fill={sil} /><path d={`M${-.56 * r},${-.3 * r} L${-.12 * r},${-.1 * r} Q${-.3 * r},${.12 * r} ${-.56 * r},${-.3 * r} Z M${.5 * r},${-.3 * r} L${.06 * r},${-.1 * r} Q${.24 * r},${.12 * r} ${.5 * r},${-.3 * r} Z`} fill="#fff" /></g></svg>;
  return <svg width={pad * 2} height={pad * 2} viewBox={`${-pad} ${-pad} ${pad * 2} ${pad * 2}`} style={{overflow: 'visible', position: 'absolute', left: -pad, top: -pad}}>
    <g transform={`rotate(${rot}) scale(${sx},${sy})`}>
      <clipPath id={`c${id}`}><circle r={r} /></clipPath>
      <g clipPath={`url(#c${id})`}>
        <g transform={`translate(${-fw / 2},${-fh / 2})`}><Flag c={c} w={fw} h={fh} /></g>
        {burn > 0 && <rect x={-r} y={-r} width={2 * r} height={2 * r} fill="#ff2a2a" opacity={burn} />}
        {shirt && SH[shirt] && <g><path d={`M${-r},${.42 * r} Q${-.4 * r},${.62 * r} 0,${.6 * r} Q${.4 * r},${.62 * r} ${r},${.42 * r} V${r * 1.05} H${-r} Z`} fill={SH[shirt][0]} stroke={INK} strokeWidth={r * .05} /><path d={`M${-r},${.5 * r} Q${-.4 * r},${.7 * r} 0,${.68 * r} Q${.4 * r},${.7 * r} ${r},${.5 * r}`} stroke={SH[shirt][1]} strokeWidth={r * .07} fill="none" /><text x={-.38 * r} y={.93 * r} fontFamily="Lil" fontSize={.27 * r} fill={SH[shirt][1]}>{SH[shirt][2]}</text></g>}
        <Shade r={r} id={id} />
        {tom > 0 && Array.from({length: 11}, (_, i) => i / 11 < tom ? <g key={i} transform={`translate(${(rnd(seed + i) - .5) * 1.7 * r},${(rnd(seed + i * 3.3) - .5) * 1.7 * r}) rotate(${i * 50})`}><path d={splat(r * (.16 + rnd(i + seed) * .14), i)} fill="#d8261c" /><circle r={r * .05} cx={r * .04} fill="#ffb199" /></g> : null)}
        {dirt > 0 && Array.from({length: 12}, (_, i) => <circle key={i} cx={(rnd(seed + i * 2) - .5) * 1.8 * r} cy={(rnd(seed + i * 5) - .2) * 1.3 * r} r={r * .05 * (1 + rnd(i))} fill="#caa05a" opacity={dirt} />)}
      </g>
      <circle r={r} fill="none" stroke={INK} strokeWidth={r * .065} />
      <Eyes r={r} e={ex} look={cl(look, -1.4, 1.4)} lookY={lookY} blink={bl} t={f} />
      <Mouth r={r} e={sleep ? 'calm' : e} o={o} sleep={sleep} />
      {A_.map((a) => <Extra key={a} a={a} r={r} t={f} />)}
    </g>
  </svg>;
};
export const splat = (r: number, s = 0) => { // mancha redondeada con brazos y gotas
  const n = 9, P: number[][] = []; for (let i = 0; i < n * 2; i++) { const a = i / (n * 2) * 2 * PI + rnd(s * 3 + i) * .16, q = r * (i % 2 ? .5 + rnd(s * 9 + i) * .14 : .72 + Math.pow(rnd(s * 7 + i), 2) * .5); P.push([cos(a) * q, sin(a) * q, a, i % 2]); }
  const F = (v: number) => v.toFixed(1), m = (a: number[], b: number[]) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; const L = P.length, m0 = m(P[L - 1], P[0]); let d = `M${F(m0[0])},${F(m0[1])}`; P.forEach((p, i) => { const q = m(p, P[(i + 1) % L]), k = p[3] ? 1 : 1.22; d += ` Q${F(p[0] * k)},${F(p[1] * k)} ${F(q[0])},${F(q[1])}`; }); d += ' Z';
  for (let i = 0; i < 6; i++) { const a = rnd(s * 5 + i * 2) * 2 * PI, q = r * (1.02 + rnd(s + i * 4) * .32), k = r * (.045 + rnd(s * 2 + i) * .075), x = cos(a) * q, y = sin(a) * q; d += ` M${F(x - k)},${F(y)} a${F(k)},${F(k)} 0 1 0 ${F(2 * k)},0 a${F(k)},${F(k)} 0 1 0 ${F(-2 * k)},0 Z`; }
  return d; };

// ------------------------------------------------ actores
export type Act = {c: string; id?: string; x: number; y: number; s?: number; up?: number; e?: string; look?: number; lookY?: number; rot?: number; sx?: number; sy?: number; acc?: string[]; hat?: boolean; shirt?: string; z?: number; burn?: number; tom?: number; sleep?: boolean; roll?: boolean; still?: boolean; under?: React.ReactNode; over?: React.ReactNode; op?: number; sil?: string; dirt?: number; nosh?: boolean; mute?: boolean; bub?: 'L' | 'R'};
export type Prop = {y: number; el: React.ReactNode};
export const dep = (y: number) => lerp(.6, 1.12, (y - 640) / 340);
export const SIZE: Record<string, number> = {VA: .56, NL: 1.12, CH: .96, PT: .94, SE: 1.03, DE: 1.05};
const G: Record<string, [number, number, number, number]> = {ES: [130, 46, 9, 1], FR: [96, 14, 15, 1], DE: [84, 22, 0, .35], IT: [120, 28, -11, 1], UK: [62, 12, 3, 1], SE: [210, 7, 2, 1], PT: [110, 20, 13, 1], GR: [140, 24, 6, 1], MA: [150, 62, 7, 1.2], NL: [170, 32, 6, 1], VA: [56, 40, 5, 1], CH: [74, 10, 2, .5]};
export const spk = (t: number): Line | undefined => LINES.find((l) => l.w !== 'N' && t >= l.t - .05 && t < l.t + l.d + .12);
export const envAt = (l: Line | undefined, t: number) => { if (!l || !l.v) return 0; const u = (t - l.t) * 15, i = Math.floor(u); if (u < 0 || i >= l.v.length) return 0; return lerp(l.v[i], l.v[Math.min(i + 1, l.v.length - 1)], u - i); };
export const R0 = 93;
export const Actor: React.FC<{a: Act; v: [number, number]; t: number; sp?: Line; spx?: number}> = ({a, v, t, sp, spx}) => {
  const f = t * 60, g = G[a.c] || G.ES, seed = a.c.charCodeAt(1) * 1.7 + a.c.charCodeAt(0), sc = (a.s ?? 1) * dep(a.y) * (SIZE[a.c] || 1), r = R0 * sc;
  const me = sp && sp.w === a.c && !a.mute, o = me ? envAt(sp, t) : 0;
  const speed = Math.hypot(v[0], v[1] * 2), w = a.still ? 0 : cl(speed / 170), ph = (a.x + a.y * 1.6) / g[0] * PI;
  const st = Math.pow(abs(sin(ph)), g[3]);
  let up = (a.up || 0) + st * g[1] * w * sc, rot = (a.rot || 0) + (a.still ? 0 : sin(ph) * g[2] * w * (g[2] < 0 ? .4 : 1) + (g[2] < 0 ? g[2] * -Math.sign(v[0] || 1) * w : 0)), sx = a.sx ?? 1, sy = a.sy ?? 1;
  if (a.roll) rot += a.x / r * 57.3;
  const q = (1 - st) * w * .1; sx *= 1 + q; sy *= 1 - q;
  // reposo: cada uno a su manera
  if (!a.still && !a.sleep) { const k = 1 - w, b = sin(t * (1.6 + (seed % 7) * .16) + seed); sy *= 1 + .018 * b * k; sx *= 1 - .012 * b * k; if (a.c === 'FR') rot += sin(t * 1.5) * 4 * k; if (a.c === 'MA') up += abs(sin(t * 3.4)) * 7 * k; if (a.c === 'VA') up += Math.pow(abs(sin(t * 4.2)), 1.5) * 12 * k; if (a.c === 'IT') rot += (sin(t * 1.1) * 5 + 3) * k; if (a.c === 'ES') up += Math.max(0, sin(t * 2.3 + 1)) * 7 * k; if (a.c === 'PT') rot += sin(t * 1.9) * 3 * k; }
  if (a.sleep) { sy *= 1 + .05 * sin(t * 1.9 + seed); rot += sin(t * .95 + seed) * 4; }
  up += o * 9 * sc; sy *= 1 + o * .06; sx *= 1 - o * .03;
  const recent = [...LINES].filter((l) => l.w === a.c && t >= l.t && t < l.t + l.d + 1.1).pop();
  const e = a.e && !(me && !a.e?.startsWith('!')) ? a.e.replace('!', '') : me ? sp!.e || 'normal' : recent ? recent.e : (a.e || '').replace('!', '') || 'normal';
  const look = a.look ?? (speed > 60 ? Math.sign(v[0]) : sp && !me && spx !== undefined ? cl((spx - a.x) / 200, -1, 1) : cl((960 - a.x) / 500, -.8, .8));
  return <div style={{position: 'absolute', left: a.x, top: a.y, opacity: a.op ?? 1}}>
    {!a.nosh && <svg width={10} height={10} style={{position: 'absolute', overflow: 'visible', left: 0, top: 0}}><ellipse cx={0} cy={0} rx={r * .92 * (1 - cl(up / 500, 0, .6))} ry={r * .2 * (1 - cl(up / 500, 0, .6))} fill="#1b0f33" opacity={.34 * (1 - cl(up / 420, 0, .7))} /></svg>}
    <div style={{position: 'absolute', left: 0, top: -r * sy - up}}>
      {a.under && <div style={{position: 'absolute', transform: `scale(${sc}) rotate(${rot * .3}deg)`}}>{a.under}</div>}
      <Ball c={a.c} r={r} e={e} f={f} look={look} lookY={a.lookY ?? 0} sx={sx} sy={sy} rot={rot} acc={a.acc} hat={a.hat ?? true} shirt={a.shirt} o={o} burn={a.burn} tom={a.tom} sleep={a.sleep && !me} sil={a.sil} dirt={a.dirt} />
      {a.over && <div style={{position: 'absolute', transform: `scale(${sc}) rotate(${rot * .3}deg)`}}>{a.over}</div>}
      {a.sleep && <Zzz t={t + seed} s={sc} />}
    </div>
  </div>;
};
const Zzz: React.FC<{t: number; s: number}> = ({t, s}) => <>{[0, 1, 2].map((i) => { const u = (t * .5 + i / 3) % 1; return <div key={i} style={{position: 'absolute', left: (50 + u * 60 + sin(u * 7) * 12) * s, top: (-70 - u * 120) * s, fontFamily: 'Lil', fontSize: (26 + u * 30) * s, color: '#fff', WebkitTextStroke: `${7 * s}px ${INK}`, paintOrder: 'stroke fill', opacity: sin(u * PI)}}>Z</div>; })}</>;
export const S_: React.FC<{x?: number; y?: number; s?: number; r?: number; o?: number; ch?: React.ReactNode; children?: React.ReactNode; sx?: number}> = ({x = 0, y = 0, s = 1, r = 0, o = 1, sx = 1, children}) => <svg width={10} height={10} style={{position: 'absolute', left: x, top: y, overflow: 'visible', opacity: o}}><g transform={`rotate(${r}) scale(${s * sx},${s})`}>{children}</g></svg>;
export type Cam = [number, number, number];
export const Lay: React.FC<{n: string; cam: Cam; p?: number; o?: number; dx?: number; blend?: any; fil?: string}> = ({n, cam, p = 1, o = 1, dx = 0, blend, fil}) => { const z = 1 + (cam[2] - 1) * p, cx = 960 + (cam[0] - 960) * p, cy = 540 + (cam[1] - 540) * p; return o <= 0 ? null : <img src={img(n)} style={{position: 'absolute', left: 0, top: 0, width: 2400, height: 1350, transformOrigin: '0 0', transform: `translate(${(-240 + dx - cx) * z + 960}px,${(-135 - cy) * z + 540}px) scale(${z})`, opacity: o, mixBlendMode: blend, filter: fil}} />; };
export const World: React.FC<{cam: Cam; p?: number; children?: React.ReactNode; st?: any}> = ({cam, p = 1, children, st}) => { const z = 1 + (cam[2] - 1) * p, cx = 960 + (cam[0] - 960) * p, cy = 540 + (cam[1] - 540) * p; return <div style={{position: 'absolute', left: 0, top: 0, width: 0, height: 0, transformOrigin: '0 0', transform: `translate(${-cx * z + 960}px,${-cy * z + 540}px) scale(${z})`, ...st}}>{children}</div>; };
