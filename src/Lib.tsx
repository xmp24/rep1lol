import React from 'react';
import {Ball, INK, starPath, Expr, RectFlag} from './HospChars';
export {INK, starPath, RectFlag}; export type {Expr};
export const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const ease = (t: number) => { t = cl(t); return t * t * (3 - 2 * t); };
export const out = (t: number) => 1 - Math.pow(1 - cl(t), 3);
export const back = (t: number) => { t = cl(t); const c = 1.9; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); };
export const mix = (a: number, b: number, t: number) => a + (b - a) * t;
export const rnd = (i: number, k = 0) => { const x = Math.sin(i * 127.1 + k * 311.7 + 13.7) * 43758.5453; return x - Math.floor(x); };
export const NAME: Record<string, string> = {MX: 'México', FR: 'Francia', DE: 'Alemania', US: 'Estados Unidos', NL: 'Holanda', CO: 'Colombia', AR: 'Argentina', ES: 'España', GT: 'Guatemala'};
export const COL: Record<string, string> = {MX: '#0a8a55', FR: '#2f63d6', DE: '#f2b705', US: '#c2263a', NL: '#ef7d22', CO: '#ffd21f', AR: '#62b5ee', ES: '#e0232e', GT: '#4997D0'};
export const BGC: Record<string, [string, string]> = {FR: ['#3a5fb0', '#1c2f66'], DE: ['#4a4a4a', '#1c1c1c'], US: ['#a03a4c', '#4a1524'], NL: ['#e07a2c', '#8a3d10'], CO: ['#d2a41f', '#7a5a0c'], AR: ['#5aa9dd', '#235a8a'], ES: ['#a8372f', '#5a1414'], GT: ['#6db3df', '#2a5f88'], MX: ['#1f8a5c', '#0c4630']};
const Scarf: React.FC<{r: number; f: number; a: string; b: string; d?: string}> = ({r, f, a, b, d}) => { const sw = r * 0.05; return <g>
  <path d={`M${-0.78 * r},${0.5 * r} Q0,${0.82 * r} ${0.78 * r},${0.5 * r} L${0.74 * r},${0.68 * r} Q0,${1.0 * r} ${-0.74 * r},${0.68 * r} Z`} fill={a} stroke={INK} strokeWidth={sw} strokeLinejoin="round" />
  {[-0.5, -0.23, 0.04, 0.31].map((x, i) => <path key={x} d={`M${x * r},${(0.62 + 0.03 * (1 - Math.abs(x))) * r} v${0.2 * r}`} stroke={d && i % 2 ? d : b} strokeWidth={sw * 2.2} />)}
  <path d={`M${0.42 * r},${0.68 * r} q${0.12 * r},${0.32 * r} ${(0.02 + Math.sin(f * 0.07) * 0.05) * r},${0.62 * r} l${0.2 * r},${-0.04 * r} q${-0.02 * r},${-0.32 * r} ${-0.04 * r},${-0.62 * r} Z`} fill={a} stroke={INK} strokeWidth={sw} strokeLinejoin="round" />
  <path d={`M${0.46 * r},${1.14 * r} l${0.19 * r},${-0.04 * r}`} stroke={b} strokeWidth={sw * 1.9} /></g>; };
const Vuel: React.FC<{r: number; f: number}> = ({r, f}) => { const sw = r * 0.05; return <g transform={`translate(0,${-0.78 * r}) rotate(${-7 + Math.sin(f * 0.04) * 2})`}>
  <ellipse rx={1.08 * r} ry={0.24 * r} cy={0.05 * r} fill="#fbf1d9" stroke={INK} strokeWidth={sw} /><ellipse rx={0.9 * r} ry={0.17 * r} cy={0.05 * r} fill="none" stroke={INK} strokeWidth={sw * 1.3} strokeDasharray={`${0.14 * r} ${0.08 * r}`} />
  <path d={`M${-0.47 * r},${0.04 * r} Q${-0.44 * r},${-0.5 * r} 0,${-0.52 * r} Q${0.44 * r},${-0.5 * r} ${0.47 * r},${0.04 * r} Q0,${0.16 * r} ${-0.47 * r},${0.04 * r} Z`} fill="#fbf1d9" stroke={INK} strokeWidth={sw} />
  {[-0.05, -0.2, -0.35].map((y, i) => <path key={y} d={`M${(-0.45 + i * 0.05) * r},${y * r} Q0,${(y + 0.1) * r} ${(0.45 - i * 0.05) * r},${y * r}`} stroke={INK} strokeWidth={sw * (i === 0 ? 1.6 : 0.9)} strokeDasharray={`${0.06 * r} ${0.05 * r}`} fill="none" />)}</g>; };
const Sam: React.FC<{r: number; f: number}> = ({r, f}) => { const sw = r * 0.05; return <g transform={`translate(${-0.04 * r},${-0.8 * r}) rotate(${-7 + Math.sin(f * 0.04) * 2})`}>
  <path d={`M${-0.42 * r},0 L${-0.46 * r},${-0.62 * r} Q0,${-0.72 * r} ${0.46 * r},${-0.62 * r} L${0.42 * r},0 Z`} fill="#fff" stroke={INK} strokeWidth={sw} strokeLinejoin="round" />
  {[-0.3, -0.06, 0.18].map((x) => <path key={x} d={`M${x * r},${-0.2 * r} L${x * 1.08 * r},${-0.64 * r} h${0.12 * r} L${(x + 0.12) * r},${-0.2 * r} Z`} fill="#c2263a" />)}
  <path d={`M${-0.43 * r},${-0.02 * r} L${-0.445 * r},${-0.24 * r} Q0,${-0.18 * r} ${0.445 * r},${-0.24 * r} L${0.43 * r},${-0.02 * r} Z`} fill="#2f3c7e" />{[-0.26, 0, 0.26].map((x) => <path key={x} d={starPath(x * r, -0.1 * r, 0.075 * r)} fill="#fff" />)}
  <ellipse rx={0.72 * r} ry={0.13 * r} cy={0.03 * r} fill="#2f3c7e" stroke={INK} strokeWidth={sw} /></g>; };
export const Trophy: React.FC<{h: number; f: number; rot?: number; glow?: number}> = ({h, f, rot = 0, glow = 0}) => { const s = h / 200; const tw = Math.abs(Math.sin(f * 0.045)); return <g transform={`rotate(${rot}) scale(${s})`}>
  <defs><linearGradient id="tg" x1="0" x2="1"><stop offset="0" stopColor="#a86f0c" /><stop offset=".25" stopColor="#ffd75a" /><stop offset=".45" stopColor="#fff0a8" /><stop offset=".62" stopColor="#eeb02b" /><stop offset="1" stopColor="#9a6209" /></linearGradient><radialGradient id="tglow"><stop offset="0" stopColor="#ffe27a" stopOpacity=".75" /><stop offset="1" stopColor="#ffe27a" stopOpacity="0" /></radialGradient></defs>
  {glow > 0 && <circle r={190} cy={-20} fill="url(#tglow)" opacity={glow} />}
  <path d="M-46,-72 C-92,-84 -88,-8 -34,-2 M46,-72 C92,-84 88,-8 34,-2" fill="none" stroke="#5d3b06" strokeWidth={17} strokeLinecap="round" /><path d="M-46,-72 C-92,-84 -88,-8 -34,-2 M46,-72 C92,-84 88,-8 34,-2" fill="none" stroke="#e2a321" strokeWidth={10} strokeLinecap="round" />
  <path d="M-52,-92 Q0,-80 52,-92 C52,-20 30,14 0,18 C-30,14 -52,-20 -52,-92 Z" fill="url(#tg)" stroke="#5d3b06" strokeWidth={4} /><ellipse cy={-92} rx={52} ry={9} fill="#b97f12" stroke="#5d3b06" strokeWidth={3} />
  <path d="M-9,16 h18 l5,34 h-28 Z" fill="url(#tg)" stroke="#5d3b06" strokeWidth={3} /><ellipse cy={50} rx={26} ry={7} fill="url(#tg)" stroke="#5d3b06" strokeWidth={3} />
  <path d="M-32,54 h64 l6,40 h-76 Z" fill="#4a2c12" stroke="#2a1705" strokeWidth={4} strokeLinejoin="round" /><path d="M-33,68 h66 l1,9 h-68 Z" fill="#e2a321" />
  <path d={starPath(0, -40, 21)} fill="#fff8df" /><path d="M-36,-78 q3,48 18,72" stroke="#fff" strokeWidth={7} opacity={0.5} fill="none" strokeLinecap="round" />
  <path d={`M30,${-64 - 16 * tw} L${34},-64 L${30 + 16 * tw},-60 L34,-56 L30,${-56 + 16 * tw} L26,-56 L${30 - 16 * tw},-60 L26,-64 Z`} fill="#fff" opacity={tw} /></g>; };
// ---------------- bola completa: cuerpo + boca + gorro + sombra. (x,y)=centro
export type BP = {c: string; x: number; y: number; r: number; e?: Expr | string; f: number; amp?: number; look?: number; lookY?: number; trophy?: 'L' | 'R'; wet?: number; hop?: number; rot?: number; noShadow?: boolean; seed?: number; bare?: boolean; gray?: number; tg?: number};
const ACC: Record<string, string[]> = {MX: ['sombrero'], FR: ['beret'], NL: ['tulip'], AR: ['scarfar']};
export const Bola: React.FC<BP> = ({c, x, y, r, e = 'normal', f, amp = 0, look = 0, lookY = 0, trophy, wet = 0, hop = 0, rot = 0, noShadow, seed, bare, gray = 0, tg = 0}) => {
  const sd = seed ?? c.charCodeAt(0) % 7; const br = Math.sin(f * 0.05 + sd * 1.7) * 0.012; const hs = Math.abs(hop);
  const sy = 1 + br + amp * 0.035 - (hs > 0 && hs < 0.12 ? 0.05 : 0), sx = 2 - sy; const sway = Math.sin(f * 0.027 + sd) * 1.6 + rot; const pad = r * 2.2; const lift = hs * r * 0.42;
  const E = e as Expr; const mo = amp > 0.12; const mh = r * (0.05 + 0.13 * amp), mw = r * (0.13 + 0.03 * amp); const smile = ['happy', 'laugh', 'proud'].includes(E);
  return <g transform={`translate(${x},${y})`}>
    {!noShadow && <ellipse cy={r * 1.02} rx={r * (0.82 - 0.2 * hs)} ry={r * 0.11} fill="#000" opacity={0.26 - 0.1 * hs} />}
    <g transform={`translate(0,${-lift}) translate(0,${r}) scale(${sx},${sy}) translate(0,${-r}) rotate(${sway})`}>
      <g transform={`translate(${-pad},${-pad})`}><Ball c={c} r={r} e={E} t={f * 0.5} look={look} lookY={lookY} blinkSeed={sd % 5} wet={wet} gray={gray} acc={bare ? [] : (ACC[c] || [])} /></g>
      <g transform={`translate(${-0.03 * r},${0.36 * r})`}>
        {mo ? <g><ellipse rx={mw} ry={mh} fill="#3a0f1c" stroke={INK} strokeWidth={r * 0.045} /><ellipse cy={mh * 0.45} rx={mw * 0.6} ry={mh * 0.42} fill="#ff7d92" /></g>
          : smile ? <path d={`M${-0.15 * r},${-0.03 * r} Q0,${0.03 * r} ${0.15 * r},${-0.03 * r} Q${0.1 * r},${0.17 * r} 0,${0.17 * r} Q${-0.1 * r},${0.17 * r} ${-0.15 * r},${-0.03 * r} Z`} fill="#3a0f1c" stroke={INK} strokeWidth={r * 0.045} strokeLinejoin="round" />
          : E === 'shock' ? <ellipse rx={r * 0.07} ry={r * 0.1} fill="#3a0f1c" stroke={INK} strokeWidth={r * 0.035} />
          : (E === 'sad' || E === 'cry') ? <path d={`M${-0.12 * r},${0.06 * r} Q0,${-0.06 * r} ${0.12 * r},${0.06 * r}`} fill="none" stroke={INK} strokeWidth={r * 0.055} strokeLinecap="round" /> : null}
      </g>
      {!bare && c === 'MX' && <Scarf r={r} f={f} a="#0b6b45" b="#ffffff" d="#e0313f" />}{!bare && c === 'GT' && <Scarf r={r} f={f} a="#c0306f" b="#ffd34d" d="#57d0c0" />}{!bare && c === 'ES' && <Scarf r={r} f={f} a="#b3121d" b="#ffc800" />}
      {!bare && c === 'CO' && <Vuel r={r} f={f} />}{!bare && c === 'US' && <Sam r={r} f={f} />}
      {trophy && <g transform={`translate(${(trophy === 'R' ? 0.93 : -0.93) * r},${(0.08 + Math.sin(f * 0.05) * 0.02) * r})`}><Trophy h={r * 1.02} f={f} rot={(trophy === 'R' ? 5 : -5) + Math.sin(f * 0.04) * 2} glow={tg} /></g>}
    </g></g>;
};
export const Oscuro: React.FC<{x: number; y: number; r: number; f: number; run?: number; ruana?: number; bag?: number; sink?: number}> = ({x, y, r, f, run = 0, ruana = 0, bag = 0}) => { const bob = run ? Math.abs(Math.sin(f * 0.16)) * r * 0.16 : Math.sin(f * 0.05) * r * 0.015; return <g transform={`translate(${x},${y - bob}) rotate(${run ? 7 + Math.sin(f * 0.16) * 4 : 0})`}>
  <ellipse cy={r * 1.02 + bob} rx={r * 0.8} ry={r * 0.1} fill="#000" opacity={0.3} />
  <g transform={`translate(${-0.92 * r},${0.28 * r}) rotate(${-8 + Math.sin(f * 0.16) * 6 * run})`}><ellipse rx={0.36 * r} ry={0.42 * r} fill="#8a6234" stroke={INK} strokeWidth={r * 0.05} /><path d={`M${-0.12 * r},${-0.4 * r} q${0.12 * r},${-0.2 * r} ${0.24 * r},0`} fill="none" stroke={INK} strokeWidth={r * 0.06} /></g>
  <circle r={r} fill="#0b0912" stroke={INK} strokeWidth={r * 0.06} /><path d={`M${-1.02 * r},${0.02 * r} Q${-0.95 * r},${-1.08 * r} 0,${-1.08 * r} Q${0.95 * r},${-1.08 * r} ${1.02 * r},${0.02 * r} Q0,${-0.72 * r} ${-1.02 * r},${0.02 * r} Z`} fill="#3a3646" stroke={INK} strokeWidth={r * 0.05} strokeLinejoin="round" />
  {(f % 210) > 6 && [-0.2, 0.2].map((q) => <ellipse key={q} cx={(q + 0.08 * (run ? 1 : 0)) * r} cy={0.05 * r} rx={0.1 * r} ry={0.14 * r} fill="#fff" />)}
  {ruana > 0 && <g opacity={ruana} transform={`translate(0,${(1 - ruana) * -r})`}><path d={`M${-0.98 * r},${0.24 * r} Q0,${0.42 * r} ${0.98 * r},${0.24 * r} L${0.8 * r},${0.98 * r} L${0.4 * r},${1.06 * r} L0,${1.0 * r} L${-0.4 * r},${1.06 * r} L${-0.8 * r},${0.98 * r} Z`} fill="#b8342b" stroke={INK} strokeWidth={r * 0.05} strokeLinejoin="round" />{[-0.55, -0.18, 0.18, 0.55].map((q) => <path key={q} d={`M${q * 1.05 * r},${0.34 * r} L${q * 0.95 * r},${1.02 * r}`} stroke="#f3dcb8" strokeWidth={r * 0.045} />)}<path d={`M${-0.9 * r},${0.62 * r} Q0,${0.8 * r} ${0.9 * r},${0.62 * r}`} stroke="#f3dcb8" strokeWidth={r * 0.05} fill="none" /></g>}
  {bag > 0 && <g transform={`translate(${-0.92 * r},${-0.12 * r})`} opacity={bag}><circle r={0.7 * r} fill="#ffe9a0" opacity={0.28} /><path transform={`rotate(${f * 0.7}) scale(${1 + 0.15 * Math.sin(f * 0.12)})`} d={`M0,${-0.42 * r} L${0.09 * r},${-0.09 * r} L${0.42 * r},0 L${0.09 * r},${0.09 * r} L0,${0.42 * r} L${-0.09 * r},${0.09 * r} L${-0.42 * r},0 L${-0.09 * r},${-0.09 * r} Z`} fill="#fff6d2" /></g>}
</g>; };
export const Confeti: React.FC<{f: number; n?: number; seed?: number; cols?: string[]; o?: number}> = ({f, n = 70, seed = 1, cols = ['#0a8a55', '#ffffff', '#e0313f', '#ffd34d'], o = 1}) => <g opacity={o}>{Array.from({length: n}, (_, i) => { const sp = 1.6 + rnd(i, seed) * 2.2; const y = ((rnd(i, seed + 2) * 1200 + f * sp) % 1200) - 60; const x = rnd(i, seed + 1) * 1920 + Math.sin(f * 0.03 + i) * 26; return <rect key={i} x={-6} y={-4} width={12} height={8} fill={cols[i % cols.length]} transform={`translate(${x},${y}) rotate(${f * (2 + rnd(i) * 4) + i * 40}) scale(1,${Math.cos(f * 0.09 + i)})`} />; })}</g>;
export const Lluvia: React.FC<{f: number; n?: number; o?: number; h?: number}> = ({f, n = 90, o = 0.55, h = 1080}) => <g opacity={o} stroke="#b9c6e6" strokeWidth={2.4} strokeLinecap="round">{Array.from({length: n}, (_, i) => { const sp = 17 + rnd(i, 3) * 12; const y = ((rnd(i, 5) * (h + 160) + f * sp) % (h + 160)) - 80; const x = ((rnd(i, 7) * 2100 - f * sp * 0.24) % 2100 + 2100) % 2100 - 60; return <line key={i} x1={x} y1={y} x2={x - 9} y2={y + 36} opacity={0.35 + rnd(i, 9) * 0.65} />; })}</g>;
export const Estrellas: React.FC<{f: number; n?: number; h?: number}> = ({f, n = 90, h = 560}) => <g fill="#fff">{Array.from({length: n}, (_, i) => <circle key={i} cx={rnd(i, 21) * 2060 - 70} cy={rnd(i, 22) * h} r={1.1 + rnd(i, 23) * 1.9} opacity={0.35 + 0.5 * Math.abs(Math.sin(f * 0.02 + i))} />)}</g>;
export const FH = 'Lilita', FB = 'Baloo', FS = 'Caveat';
