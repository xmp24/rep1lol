// Banderas que faltaban en el banco (pk, bt…) + nombres en inglés. RBN[k](R) dibuja cualquier bandera, también las de serie.
import React from 'react';
import {Flag} from '../flags';
import {RB} from './kit';
import BAN from './banderas_cabe.json';
import {INF, NPF, BDF, LKF} from './extrasIN';
const est = (x: number, y: number, r: number, g = 0) => 'M' + Array.from({length: 10}, (_, k) => {const a = ((-90 + g + k * 36) * Math.PI) / 180, q = k % 2 ? r * 0.39 : r; return `${(x + Math.cos(a) * q).toFixed(1)},${(y + Math.sin(a) * q).toFixed(1)}`;}).join('L') + 'Z';
const PK = (R: number) => <g><rect x={-R} y={-R} width={2 * R} height={2 * R} fill="#01411c" /><rect x={-R} y={-R} width={R * 0.5} height={2 * R} fill="#fff" /><path d={`M${R * 0.62},${-R * 0.42}A${R * 0.52},${R * 0.52} 0 1 0 ${R * 0.72},${R * 0.3}A${R * 0.44},${R * 0.44} 0 1 1 ${R * 0.62},${-R * 0.42}Z`} fill="#fff" /><path d={est(R * 0.55, -R * 0.12, R * 0.17, 20)} fill="#fff" /></g>;
const BT = (R: number) => <g><rect x={-R} y={-R} width={2 * R} height={2 * R} fill="#ff4e12" /><path d={`M${-R},${-R}H${R}L${-R},${R}Z`} fill="#ffd520" /><path d={`M${-R * 0.72},${R * 0.62}Q${-R * 0.62},${R * 0.1} ${-R * 0.2},${R * 0.22}Q${R * 0.2},${R * 0.3} ${R * 0.12},${-R * 0.12}Q${R * 0.08},${-R * 0.5} ${R * 0.6},${-R * 0.62}`} fill="none" stroke="#fff" strokeWidth={R * 0.2} strokeLinecap="round" /><path d={`M${-R * 0.35},${R * 0.2}l${-R * 0.12},${-R * 0.26}M${R * 0.02},${R * 0.2}l${R * 0.26},${R * 0.18}M${R * 0.12},${-R * 0.2}l${-R * 0.26},${-R * 0.1}M${R * 0.6},${-R * 0.62}l${R * 0.16},${R * 0.2}`} stroke="#fff" strokeWidth={R * 0.09} strokeLinecap="round" /></g>;
const MIO: Record<string, (R: number) => React.ReactNode> = {pk: PK, bt: BT, in: INF, np: NPF, bd: BDF, lk: LKF};
Object.assign(RB, MIO);
const SERIE = ['mx', 'es', 'ar', 'co', 'br', 'pe', 'cl', 'uy', 'ec', 'us', 'ca', 'fr', 'it', 'de', 'jp'];
export const RBN = (k: string) => (R: number): React.ReactNode => SERIE.includes(k) ? <Flag p={k as any} R={R} /> : RB[k](R);
export const hayBandera = (k: string) => SERIE.includes(k) || !!(RB as any)[k] || !!(BAN as any)[k];
