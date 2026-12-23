// piezas comunes de S2 y S3 (paramétricas por país)
import React from 'react';
import {Img, staticFile} from 'remotion';
import {Ball, Cara} from '../Ball';
import {O, cl, rnd} from './kit';
export const num = (n: number) => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',');
export const bandera = (iso: string) => (R: number) => <foreignObject x={-R} y={-R} width={2 * R} height={2 * R}><Img src={staticFile(`shorts/flags/${iso}.svg`)} style={{width: 2 * R, height: 2 * R, display: 'block'}} /></foreignObject>;
// bola grande con cara, manos y pies
export const Heroe: React.FC<{t: number; x: number; y: number; R: number; iso?: string; relleno?: (R: number) => React.ReactNode; cara: Cara; rot?: number; manos?: number; sem?: number; mirar?: number; habla?: boolean; sudor?: number; op?: number; pies?: boolean; delante?: React.ReactNode}> = ({t, x, y, R, iso, relleno, cara, rot = 0, manos = 0.6, sem = 3, mirar, habla, sudor = 0, op = 1, pies = true, delante}) => {
  if (R < 3 || op < 0.01 || y < -R * 3 || y > 1920 + R * 3 || x < -R * 3 || x > 1080 + R * 3) return null; const c = (t + sem * 0.37) % 3.1, p = c < 0.12 ? Math.sin((c / 0.12) * Math.PI) : 0, m = R * 2;
  return <svg style={{position: 'absolute', left: x - m, top: y - m, overflow: 'visible', opacity: op}} width={2 * m} height={2 * m} viewBox={`${-m} ${-m} ${2 * m} ${2 * m}`}><g transform={`rotate(${rot})`}>
    {pies && [-1, 1].map((l) => <ellipse key={l} cx={l * R * 0.4} cy={R * (0.98 + 0.06 * Math.sin(t * 9 + l * 1.5))} rx={R * 0.26} ry={R * 0.15} fill="#fff" stroke={O} strokeWidth={R * 0.06} />)}
    <Ball p={'es'} R={R} cara={cara} mirar={mirar ?? Math.sin(t * 1.3 + sem) * 0.5} hablando={!!habla} boca={cl(0.45 + 0.4 * Math.sin(t * 23))} parpadeo={p} sudor={sudor} t={t} semilla={sem} relleno={relleno ?? bandera(iso!)} />
    {[-1, 1].map((l) => <circle key={l} cx={l * R * (1.08 + manos * 0.1)} cy={R * (0.45 - manos * 1.05) + Math.sin(t * 11 + l * 1.7 + sem) * R * 0.1} r={R * 0.18} fill="#fff" stroke={O} strokeWidth={R * 0.055} />)}{delante}</g></svg>;
};
// bocadillo de cómic
export const Globito: React.FC<{x: number; y: number; v: number; tam?: number; lado?: number; children: React.ReactNode}> = ({x, y, v, tam = 46, lado = 1, children}) => v > 0.02 ? <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-100%) scale(${v}) rotate(${-2 * lado}deg)`, transformOrigin: '50% 100%', background: '#fff', border: `6px solid ${O}`, borderRadius: 34, padding: '12px 28px 8px', fontFamily: 'Luckiest Guy', fontSize: tam, lineHeight: 1.05, color: O, whiteSpace: 'nowrap', boxShadow: '0 8px 16px rgba(0,0,0,.3)'}}>{children}<svg style={{position: 'absolute', left: '50%', bottom: -30, marginLeft: lado * -30 - 20}} width={40} height={32}><path d={lado > 0 ? 'M4,0 L36,0 L2,28 Z' : 'M4,0 L36,0 L38,28 Z'} fill="#fff" stroke={O} strokeWidth={6} strokeLinejoin="round" /><rect x={7} y={-6} width={26} height={8} fill="#fff" /></svg></div> : null;
// muñequito tipo judía con ojos: brazos arriba sujetando al de encima (sin rasgos humanos)
export const Judia: React.FC<{x: number; y: number; h: number; k: number; t: number; col: string[]; rot?: number}> = ({x, y, h, k, t, col, rot = 0}) => {
  const w = h * 0.62, c = col[((k % col.length) + col.length) % col.length], a = Math.sin(t * 8 + k * 1.9), fino = h < 16;
  return <g transform={`translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${rot + a * 2.5})`}>
    {!fino && [-1, 1].map((l) => <path key={l} d={`M${l * w * 0.42},${h * 0.5} Q${l * w * (0.95 + 0.08 * a)},${h * 0.3} ${l * w * 0.5},${-h * 0.03}`} fill="none" stroke={O} strokeWidth={h * 0.17} strokeLinecap="round" />)}{!fino && [-1, 1].map((l) => <path key={l} d={`M${l * w * 0.42},${h * 0.5} Q${l * w * (0.95 + 0.08 * a)},${h * 0.3} ${l * w * 0.5},${-h * 0.03}`} fill="none" stroke={c} strokeWidth={h * 0.09} strokeLinecap="round" />)}
    <rect x={-w / 2} y={h * 0.02} width={w} height={h * 0.96} rx={w * 0.48} fill={c} stroke={O} strokeWidth={Math.max(1.5, h * 0.045)} />{!fino && <><rect x={-w * 0.36} y={h * 0.62} width={w * 0.72} height={h * 0.3} rx={w * 0.3} fill="#000" opacity={0.1} />
      {[-1, 1].map((l) => <g key={l}><ellipse cx={l * w * 0.2} cy={h * 0.3} rx={w * 0.16} ry={h * 0.13} fill="#fff" stroke={O} strokeWidth={h * 0.025} /><circle cx={l * w * 0.2 + Math.sin(t * 2 + k) * w * 0.05} cy={h * 0.31} r={w * 0.07} fill={O} /></g>)}
      {rnd(k) > 0.45 ? <ellipse cx={0} cy={h * 0.52} rx={w * 0.1} ry={h * (0.045 + 0.03 * Math.abs(a))} fill="#5a1010" stroke={O} strokeWidth={h * 0.02} /> : <path d={`M${-w * 0.14},${h * 0.49} Q0,${h * 0.58} ${w * 0.14},${h * 0.49}`} fill="none" stroke={O} strokeWidth={h * 0.035} strokeLinecap="round" />}</>}</g>;
};
// globo ortográfico ligero
const Q = Math.PI / 180;
export const orto = (lo0: number, la0: number, R: number, cx: number, cy: number) => {const sf = Math.sin(la0 * Q), cf = Math.cos(la0 * Q); return (lo: number, la: number) => {const l = (lo - lo0) * Q, a = Math.sin(la * Q), b = Math.cos(la * Q); return {x: cx + R * b * Math.sin(l), y: cy - R * (cf * a - sf * b * Math.cos(l)), z: sf * a + cf * b * Math.cos(l)};};};
export const anillo = (p: ReturnType<typeof orto>, q: number[][], cx: number, cy: number, R: number) => {let v = false, d = ''; for (let i = 0; i < q.length; i++) {const s = p(q[i][0], q[i][1]); let X = s.x, Y = s.y; if (s.z > 0) v = true; else {const dx = X - cx, dy = Y - cy, m = Math.hypot(dx, dy) || 1; X = cx + (dx / m) * R; Y = cy + (dy / m) * R;} d += (i ? 'L' : 'M') + X.toFixed(1) + ',' + Y.toFixed(1);} return v ? d + 'Z' : '';};
