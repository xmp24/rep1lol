// base: tiempos, camara, mapa y rotulos (del kit de los largos de Peta Animasi)
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
export const O = '#1d1410';
export type Cara = 'neutral' | 'feliz' | 'duda' | 'chulo' | 'miedo' | 'nervioso' | 'grito' | 'decidido' | 'enfado' | 'triste' | 'pasota' | 'risa' | 'dormido';
export const FPS = 60;
export const cl = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const suave = (v: number) => {const x = cl(v); return x * x * (3 - 2 * x);};
export const suave5 = (v: number) => {const x = cl(v); return x * x * x * (x * (6 * x - 15) + 10);};
export const ease = (v: number) => 1 - Math.pow(1 - cl(v), 3);
export const back = (v: number) => {const x = cl(v), c = 1.9; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2);};
export const mez = (a: number, b: number, u: number) => a + (b - a) * u;
export const pulso = (t: number, t0: number, d = 0.35) => (t >= t0 && t < t0 + d ? Math.sin(((t - t0) / d) * Math.PI) : 0);
export const rnd = (s: number) => {const x = Math.sin(s * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x);};
export const miles = (n: number) => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
export const vis = (t: number, a: number, b: number, e = 0.3, s = 0.25) => suave((t - a) / e) * (1 - suave((t - b) / s));

// ---------- tiempos ----------
export type T = {id: string; quien: string; cara: Cara; texto: string; t0: number; t1: number};
export type Tiempos = {TS: T[]; L: (id: string) => T; W: (id: string, n: number) => number; FIN: number; DUR: number; PAL: Record<string, number[]>; hab: (t: number) => T | undefined; habla: (id: string, t: number) => T | null; boca: (t: number) => number; SN: string};
export const tiemposL = (J: any): Tiempos => {const TS: T[] = J.msgs.map((m: any) => ({id: m.id, quien: m.quien, cara: m.cara, texto: m.texto, t0: m.t0, t1: m.t0 + m.d})), PAL = Object.fromEntries(J.msgs.map((m: any) => [m.id, m.w])), L = (id: string) => {const x = TS.find((m) => m.id === id); if (!x) throw new Error('sin frase ' + id); return x;}, hab = (t: number) => TS.find((m) => t >= m.t0 && t <= m.t1); return {TS, L, W: (id, n) => L(id).t0 + (PAL[id][n] ?? 0), FIN: J.fin, DUR: Math.ceil(J.fin * FPS), PAL, hab, habla: (id, t) => {const h = hab(t); return h?.quien === id ? h : null;}, boca: (t) => cl(0.4 + 0.35 * Math.sin(t * 23) + 0.25 * Math.sin(t * 37 + 1), 0.06), SN: 'largo'};};
export const tiempos = (SN: string, S: any, D: any, P: any, cola = 0.5): Tiempos => {
  let t = 0; const TS: T[] = S.msgs.map((m: any) => {t += m.antes; const r = {id: m.id, quien: m.quien, cara: m.cara, texto: m.texto, t0: t, t1: t + D[m.id]}; t += D[m.id] + 0.06; return r;});
  const L = (id: string) => TS.find((m) => m.id === id)!, FIN = TS[TS.length - 1].t1 + cola, hab = (t: number) => TS.find((m) => t >= m.t0 && t <= m.t1);
  return {TS, L, W: (id, n) => L(id).t0 + (P[id][n] ?? 0), FIN, DUR: Math.ceil(FIN * FPS), PAL: P, hab, habla: (id, t) => {const h = hab(t); return h?.quien === id ? h : null;}, boca: (t) => cl(0.4 + 0.35 * Math.sin(t * 23) + 0.25 * Math.sin(t * 37 + 1), 0.06), SN};
};

// ---------- cámara ----------
export type Cam = {x: number; y: number; z: number; inc: number; rot: number; sy: number};
export const PERSP = 1700;
export const C = (x: number, y: number, z: number, inc = 38, rot = 0, sy = 560): Cam => ({x, y, z, inc, rot, sy});
const entre = (a: Cam, b: Cam, u: number, dip = 0): Cam => ({x: mez(a.x, b.x, u), y: mez(a.y, b.y, u), z: a.z * Math.pow(b.z / a.z, u) * (1 - dip * Math.sin(Math.PI * u)), inc: mez(a.inc, b.inc, u), rot: mez(a.rot, b.rot, u), sy: mez(a.sy, b.sy, u)});
export type Seg = {a: number; d: number; dip?: number; f: (d: number) => Cam};
// un solo vuelo continuo: cada plano empieza en a y se funde en d segundos; media gaussiana para que no haya tirones
export const camara = (ini: (t: number) => Cam, segs: Seg[], fin: number) => {
  const S = [...segs].sort((a, b) => a.a - b.a);
  const cruda = (t: number) => {let c = ini(t); for (const s of S) if (t > s.a) c = entre(c, s.f(Math.min(t - s.a, 16)), suave5((t - s.a) / s.d), s.dip ?? 0); return c;};
  return (t: number): Cam => {const r = {x: 0, y: 0, z: 0, inc: 0, rot: 0, sy: 0}; let n = 0; for (let k = -6; k <= 6; k++) {const c = cruda(Math.min(fin, Math.max(0, t + k * 0.03))), w = Math.exp(-(k * k) / 14); n += w; r.x += c.x * w; r.y += c.y * w; r.z += Math.log(c.z) * w; r.inc += c.inc * w; r.rot += c.rot * w; r.sy += c.sy * w;} return {x: r.x / n, y: r.y / n, z: Math.exp(r.z / n), inc: r.inc / n, rot: r.rot / n + Math.sin(t * 0.8) * 0.4, sy: r.sy / n};};
};
export type Pt = {x: number; y: number; e: number};
export type Pr = (X: number, Y: number, h?: number) => Pt;
export const proy = (c: Cam): Pr => {const r = (c.rot * Math.PI) / 180, i = (c.inc * Math.PI) / 180, cr = Math.cos(r), sr = Math.sin(r), ci = Math.cos(i), si = Math.sin(i);
  return (X, Y, h = 0) => {const dx = (X - c.x) * c.z, dy = (Y - c.y) * c.z, x = dx * cr - dy * sr, y = dx * sr + dy * cr, hh = h * c.z, f = PERSP / Math.max(240, PERSP - (y * si + hh * ci)); return {x: 960 + x * f, y: c.sy + (y * ci - hh * si) * f, e: f * c.z};};};
export const escZ = (z: number) => cl(Math.pow(0.95 / z, 0.75), 1, 2.4);

// ---------- mapas ----------
export type Mapa = {id: string; C: number[]; rect: number[]; E: number};
export const pos = (m: Mapa) => (lo: number, la: number) => {const q = Math.PI / 180, l = (lo - m.C[0]) * q, f = la * q, f0 = m.C[1] * q, k = Math.sqrt(2 / Math.max(0.02, 1 + Math.sin(f0) * Math.sin(f) + Math.cos(f0) * Math.cos(f) * Math.cos(l))) * 6371;
  return {X: (k * Math.cos(f) * Math.sin(l) - m.rect[0]) * m.E, Y: (-k * (Math.cos(f0) * Math.sin(f) - Math.sin(f0) * Math.cos(f) * Math.cos(l)) - m.rect[2]) * m.E};};
const SS = 3.5; // el mapa se dibuja a mas resolucion para que no salga borroso al acercarse
export const Plano: React.FC<{c: Cam; children: React.ReactNode}> = ({c, children}) => <div style={{position: 'absolute', inset: 0, perspective: PERSP, perspectiveOrigin: `960px ${c.sy}px`}}><div style={{position: 'absolute', left: 960, top: c.sy, width: 0, height: 0, transformOrigin: '0 0', transform: `rotateX(${c.inc}deg) rotateZ(${c.rot}deg) scale(${c.z / SS}) translate(${-c.x * SS}px, ${-c.y * SS}px)`}}><div style={{position: 'absolute', left: 0, top: 0, width: 0, height: 0, zoom: SS}}>{children}</div></div></div>;
export const Suelo: React.FC<{m: Mapa; c: Cam; t: number; mares?: number[][]; barcos?: number[][]; ballenas?: number[][]; children?: React.ReactNode}> = ({m, c, t, mares = [], barcos = [], ballenas = [], children}) => {
  const W = (m.rect[1] - m.rect[0]) * m.E, H = (m.rect[3] - m.rect[2]) * m.E, G = pos(m);
  return <Plano c={c}><Img src={staticFile(`shorts/${m.id}/fondo.jpg`)} style={{position: 'absolute', left: -6000 * m.E, top: -6000 * m.E, width: W + 12000 * m.E, height: H + 12000 * m.E, maxWidth: 'none'}} /><Img src={staticFile(`shorts/${m.id}/region.jpg`)} style={{position: 'absolute', left: 0, top: 0, width: W, height: H, maxWidth: 'none'}} />
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}>
      {mares.length > 0 && Array.from({length: 90}, (_, k) => {const Z = mares[k % mares.length], g = G(Z[0] + rnd(k) * (Z[1] - Z[0]), Z[2] + rnd(k + 200) * (Z[3] - Z[2])), s = 0.5 + rnd(k + 400) * 0.6, d = Math.sin(t * 2.2 + k) * 12; return <path key={k} d={`M${g.X + d - 34 * s},${g.Y} q${17 * s},${-15 * s} ${34 * s},0 t${34 * s},0`} fill="none" stroke="#bfe6ff" strokeOpacity={0.3 + 0.2 * Math.sin(t * 3 + k * 2)} strokeWidth={5} strokeLinecap="round" />;})}
      {ballenas.map(([lo, la], k) => {const g = G(lo, la); return <Ballena key={'w' + k} t={t + k * 2} x={g.X + Math.sin(t * 0.6 + k) * 40} y={g.Y} />;})}{barcos.map(([lo, la], k) => {const g = G(lo, la); return <Barco key={'b' + k} t={t + k} x={g.X + (k % 2 ? -3 : 3) * t} y={g.Y} />;})}
      {children}</svg></Plano>;
};
export const MARES_ID = [[84.9, 96.6, -11.4, -0.6], [129, 141.2, 13.6, 24.6], [148.8, 160.8, -9.9, 0.7], [107.5, 121.6, -44.7, -33.2], [74.5, 91.7, -30, -15], [106, 122, -18, -11]];
export const Barco: React.FC<{t: number; x: number; y: number; s?: number}> = ({t, x, y, s = 0.85}) => <g transform={`translate(${x} ${y + Math.sin(t * 2) * 6}) rotate(${Math.sin(t * 1.8) * 5}) scale(${s})`} stroke={O} strokeWidth={5} strokeLinejoin="round"><path d="M-58,0 L58,0 L38,34 L-40,34 Z" fill="#a9653a" /><line x1={0} x2={0} y1={0} y2={-96} /><path d="M6,-92 Q62,-50 6,-12 Z" fill="#fff6df" /><path d="M-6,-80 Q-46,-44 -6,-12 Z" fill="#e4573d" /></g>;
export const Ballena: React.FC<{t: number; x: number; y: number}> = ({t, x, y}) => <g transform={`translate(${x} ${y + Math.sin(t * 1.6) * 9}) rotate(${Math.sin(t * 1.2) * 4})`} stroke={O} strokeWidth={6} strokeLinejoin="round">{Array.from({length: 7}, (_, k) => {const f = (t * 0.9 + k / 7) % 1; return <circle key={k} cx={-30 + (k - 3) * 13 * f} cy={-62 - Math.sin(f * Math.PI) * 66} r={8 * (1 - f * 0.5)} fill="#e8f8ff" stroke="none" />;})}<path d="M-110,0 Q-100,-64 -20,-62 Q60,-58 92,-8 L128,-46 L134,-6 L164,10 L104,22 Q60,48 -20,46 Q-100,44 -110,0 Z" fill="#4d7fb5" /><path d="M-106,10 Q-60,30 10,26 Q-20,46 -50,44 Q-96,36 -106,10 Z" fill="#dcebf7" strokeWidth={3} /><circle cx={-66} cy={-10} r={7} fill={O} stroke="none" /></g>;
export const camino = (r: number[][][]) => r.map((q) => 'M' + q.map((p) => p.join(',')).join('L') + 'Z').join('');
// Indonesia en relieve de cartón, como en los otros Shorts
export const Placa: React.FC<{d: string; fondo?: string; borde?: string; children?: React.ReactNode; id?: string}> = ({d, fondo = '#f7ecd0', borde = '#d42a2a', children, id = 'plc'}) => <g strokeLinejoin="round"><path d={d} fill="#1a1208" opacity={0.35} transform="translate(18 26)" /><path d={d} fill="#8f1414" stroke={O} strokeWidth={12} transform="translate(5 12)" /><path d={d} fill={fondo} stroke={borde} strokeWidth={9} /><clipPath id={id}><path d={d} /></clipPath><g clipPath={`url(#${id})`}>{children}</g><path d={d} fill="none" stroke="#fff" strokeWidth={4} /></g>;
const s3 = Math.sqrt(3) / 2; export const HEX = [[0, -1], [s3, -0.5], [s3, 0.5], [0, 1], [-s3, 0.5], [-s3, -0.5]];
export const hexEn = (X: number, Y: number, r: number) => 'M' + HEX.map(([a, b]) => `${(X + a * r).toFixed(1)},${(Y + b * r).toFixed(1)}`).join('L') + 'Z';

// ---------- rótulos ----------
export const letra = (tam: number, color = '#ffd84a', borde = 22): React.CSSProperties => ({fontFamily: 'Luckiest Guy', fontSize: tam, lineHeight: 1.06, color, WebkitTextStroke: `${borde}px ${O}`, paintOrder: 'stroke fill', textShadow: '0 12px 22px rgba(0,0,0,.35)', textAlign: 'center'});
export const Etq: React.FC<{x: number; y: number; v?: number; tam?: number; col?: string; rot?: number; fondo?: string; children: React.ReactNode}> = ({x, y, v = 1, tam = 44, col = O, rot = 0, fondo = '#fff6df', children}) => v > 0.02 ? <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) rotate(${rot}deg) scale(${v})`, background: fondo, border: `6px solid ${O}`, borderRadius: 18, padding: '8px 22px 6px', fontFamily: 'Rubik', fontWeight: 900, fontSize: tam, lineHeight: 1.08, color: col, whiteSpace: 'nowrap', textAlign: 'center', boxShadow: '0 10px 18px rgba(0,0,0,.35)'}}>{children}</div> : null;
export const Panel: React.FC<{v: number; h: number; top?: number; left?: number; w?: number; children: React.ReactNode}> = ({v, h, top = 104, left = 40, w = 1000, children}) => v > 0.01 ? <div style={{position: 'absolute', left, top, width: w, height: h, opacity: cl(v), transform: `translateY(${(1 - v) * -60}px)`, background: 'rgba(255,247,226,.96)', border: `6px solid ${O}`, borderRadius: 28, boxShadow: '0 12px 24px rgba(0,0,0,.35)', fontFamily: 'Rubik', fontWeight: 900, color: O}}>{children}</div> : null;
export const Titulo: React.FC<{T: Tiempos; t: number; hasta: number; children: React.ReactNode; tam?: number; top?: number}> = ({T, t, hasta, children, tam = 84, top = 92}) => {const v = t < hasta + 0.1 ? 1 - suave((t - hasta + 0.3) / 0.25) : t > T.FIN - 0.4 ? suave((t - T.FIN + 0.4) / 0.3) : 0; return v > 0 ? <div style={{position: 'absolute', left: 0, right: 0, top, opacity: v, ...letra(tam, '#fff', 20)}}>{children}</div> : null;};
export const ROJO: React.FC<{children: React.ReactNode; tam?: number}> = ({children, tam}) => <span style={{color: '#e4233b', fontSize: tam}}>{children}</span>;
export const ORO: React.FC<{children: React.ReactNode; tam?: number}> = ({children, tam}) => <span style={{color: '#ffd84a', fontSize: tam}}>{children}</span>;
export const Pide: React.FC<{T: Tiempos; t: number; a: number; top?: number; children: React.ReactNode}> = ({T, t, a, top = 410, children}) => t > a && t < T.FIN - 0.3 ? <div style={{position: 'absolute', left: 0, right: 0, top, textAlign: 'center', transform: `scale(${back((t - a) / 0.3) * (1 - suave((t - T.FIN + 0.55) / 0.2))})`}}><span style={{display: 'inline-block', background: '#ffd84a', border: `6px solid ${O}`, borderRadius: 26, padding: '14px 34px', fontFamily: 'Rubik', fontWeight: 900, fontSize: 58, lineHeight: 1.1, color: O, boxShadow: '0 10px 18px rgba(0,0,0,.35)'}}>{children}</span></div> : null;
export const Golpe: React.FC<{t: number; a: number; x: number; y: number; txt: string; tam?: number; ty?: number}> = ({t, a, x, y, txt, tam = 150, ty}) => {const d = t - a; if (d < 0 || d > 0.8) return null; return <><svg style={{position: 'absolute', left: 0, top: 0}} width={1920} height={1080}>{Array.from({length: 16}, (_, k) => {const q = (k / 16) * Math.PI * 2 + rnd(k) * 0.3, e = ease(d / 0.5), R = 110 + e * 400; return <g key={k} opacity={1 - cl(d / 0.62)}><circle cx={x + Math.cos(q) * R} cy={y + Math.sin(q) * R * 0.55} r={42 * (1 - e * 0.5) * (0.6 + rnd(k + 3) * 0.7)} fill="#f4ead0" stroke={O} strokeOpacity={0.35} strokeWidth={4} /><line x1={x + Math.cos(q) * (R + 60)} y1={y + Math.sin(q) * (R + 60)} x2={x + Math.cos(q) * (R + 180)} y2={y + Math.sin(q) * (R + 180)} stroke="#fff" strokeWidth={9} strokeLinecap="round" /></g>;})}</svg>
  {txt && <div style={{position: 'absolute', left: 0, right: 0, top: ty ?? 1130, ...letra(tam, '#ffd84a', 24), transform: `rotate(-7deg) scale(${back(d / 0.18) * (1 - suave((d - 0.52) / 0.22))})`}}>{txt}</div>}</>;};
export const Confeti: React.FC<{t: number; a: number; y?: number}> = ({t, a, y = 560}) => {const q = t - a; if (q < 0 || q > 2.6) return null; return <svg style={{position: 'absolute', left: 0, top: 0}} width={1920} height={1080}>{Array.from({length: 46}, (_, k) => {const v = 500 + rnd(k) * 900, r = -Math.PI / 2 + (rnd(k + 60) - 0.5) * 1.7; return <rect key={k} x={-9} y={-6} width={18} height={12} fill={['#ffd84a', '#1fae6a', '#e4233b', '#fff', '#3f8df0'][k % 5]} transform={`translate(${960 + Math.cos(r) * v * q} ${y + Math.sin(r) * v * q + 620 * q * q}) rotate(${q * 500 * (rnd(k + 9) - 0.5)})`} opacity={cl(2.6 - q)} />;})}</svg>;};
export const temblor = (t: number, L: [number, number][]) => L.reduce((a, [q, f]) => a + (t > q ? Math.exp(-(t - q) * 8.5) * Math.sin((t - q) * 52) * f : 0), 0);
export const Destello: React.FC<{t: number; L: number[]; v?: number}> = ({t, L, v = 0.7}) => {const o = L.reduce((a, q) => a + (t >= q ? v * (1 - cl((t - q) / 0.17)) : 0), 0); return o > 0.01 ? <AbsoluteFill style={{background: '#fff', opacity: o}} /> : null;};

const Subs: React.FC<{T: Tiempos; t: number; top: number}> = ({T, t, top}) => {
  const m = T.TS.find((q) => t >= q.t0 - 0.03 && t < q.t1 + 0.12); if (!m || m.quien !== 'nar') return null;
  const ws = m.texto.split(' '), r: number[][] = [[]]; ws.forEach((w, i) => {const u = r[r.length - 1], n = u.reduce((a, k) => a + ws[k].length + 1, 0); if (u.length && (n + w.length > 34 || /[.?!…]$/.test(ws[i - 1]))) r.push([i]); else u.push(i);});
  const pal = T.PAL[m.id]; let g = r[0]; for (const q of r) if (t >= m.t0 + (pal[q[0]] ?? 0) - 0.04) g = q;
  const e = back((t - m.t0 - (pal[g[0]] ?? 0) + 0.06) / 0.18);
  return <div style={{position: 'absolute', left: 160, right: 160, top, textAlign: 'center', transform: `scale(${0.82 + 0.18 * e})`, fontFamily: 'Rubik', fontWeight: 900, fontSize: 62, lineHeight: 1.05, color: '#fff', WebkitTextStroke: `14px ${O}`, paintOrder: 'stroke fill', textShadow: '0 8px 18px rgba(0,0,0,.35)'}}>{g.map((i) => {const tw = m.t0 + (pal[i] ?? 0), act = t >= tw - 0.04 && t < m.t0 + (pal[i + 1] ?? m.t1 - m.t0 + 0.1); return <span key={i} style={{display: 'inline-block', margin: '0 .13em', color: act ? '#ffd84a' : '#fff', transform: `translateY(${-pulso(t, tw, 0.2) * 9}px)`}}>{ws[i]}</span>;})}</div>;
};
// marco de todos: temblor, viñeta, subtítulos y voces
export const Marco: React.FC<{T: Tiempos; t: number; golpes?: [number, number][]; destellos?: number[]; encima?: React.ReactNode; fondo?: string; subs?: number; vig?: number; children: React.ReactNode}> = ({T, t, golpes = [], destellos = [], encima, fondo = '#2c6892', subs = 905, vig = 0.42, children}) => {const g = temblor(t, golpes); return <AbsoluteFill style={{background: fondo, overflow: 'hidden'}}>
  <AbsoluteFill style={{transform: `translate(${g * 0.4}px,${g}px) scale(${1 + Math.abs(g) * 0.0012})`}}>{children}</AbsoluteFill><Destello t={t} L={destellos} />
  <AbsoluteFill style={{background: `radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 55%, rgba(20,10,0,${vig}) 100%)`}} />{encima}<Subs T={T} t={t} top={subs} />
</AbsoluteFill>;};
export const Svg: React.FC<{children: React.ReactNode; op?: number}> = ({children, op}) => <svg style={{position: 'absolute', left: 0, top: 0, opacity: op}} width={1920} height={1080}>{children}</svg>;
