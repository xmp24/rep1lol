// Objetos (Fluent Emoji Flat, MIT) con contorno de cómic, y banderas redondas (circle-flags, MIT) para las que faltaban
import React from 'react';
import {O} from './kit';
import IC from './iconos.json';
const B = IC as unknown as {i: Record<string, string>; f: Record<string, string>};
export const Ico: React.FC<{n: string; x: number; y: number; s: number; rot?: number; op?: number; flip?: boolean; gris?: boolean; clip?: string}> = ({n, x, y, s, rot = 0, op = 1, flip, gris, clip}) => {const h = B.i[n]; if (!h || op < 0.02 || s < 1) return null; const e = s / 32; return <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${flip ? -e : e} ${e}) translate(-16 -16)`} opacity={op} style={gris ? {filter: 'grayscale(1) brightness(.75)'} : undefined} clipPath={clip}><g stroke={O} strokeWidth={2.6} strokeLinejoin="round" strokeLinecap="round" dangerouslySetInnerHTML={{__html: h}} /><g dangerouslySetInnerHTML={{__html: h}} /></g>;};
export const BANDERAS = Object.fromEntries(Object.entries(B.f).map(([k, h]) => [k, (R: number) => <g transform={`scale(${R / 256}) translate(-256 -256)`} dangerouslySetInnerHTML={{__html: h.replace(/id="[^"]*"/g, '').replace(/mask="[^"]*"/g, '')}} />]));
