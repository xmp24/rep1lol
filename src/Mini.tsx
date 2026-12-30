import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {Ball, INK} from './HospChars';
import {Paisaje, Pj, Tacos} from './Tren';
const T: React.FC<{y: number; t: string; z: number; c: string}> = ({y, t, z, c}) => <text x={960} y={y} textAnchor="middle" fontFamily="Lilita" fontSize={z} fill={c} stroke={INK} strokeWidth={z * .2} strokeLinejoin="round" paintOrder="stroke">{t}</text>;
export const Mini: React.FC = () => { const f = 30; return <AbsoluteFill style={{overflow: 'hidden'}}>
  <Paisaje f={400} hr={18.6} v={0} y={-170} />
  <div style={{position: 'absolute', left: 0, top: 0, transform: 'translate(-690px,-255px) scale(1.42)', transformOrigin: '0 0'}}><Img src={staticFile('f/anden.png')} style={{position: 'absolute', left: -160, top: -90, width: 2240, height: 1260}} /></div>
  <svg width={1920} height={1080} style={{position: 'absolute'}}>{Array.from({length: 9}, (_, i) => <path key={i} d={`M${-20 + (i * 53) % 260},${520 + i * 52} h${150 + (i * 71) % 170}`} stroke="#fff" strokeWidth={12} strokeLinecap="round" opacity={.75} />)}</svg>
  <Pj f={f} a={{c: 'CO', x: 1205, y: 640, r: 160, e: 'shock', look: -1, rot: -14, noSh: true, still: true, gorro: true}} />
  <Pj f={f} a={{c: 'MX', x: 560, y: 760, r: 235, e: 'shock', look: 1, rot: 14, still: true, noSh: true}} />
  <Tacos x={880} y={900} z={1.35} />
  <Pj f={f} a={{c: 'AR', x: 1640, y: 850, r: 165, e: 'laugh', look: -1, still: true}} />
  <svg width={1920} height={1080} style={{position: 'absolute'}}><T y={190} t="¡ÚLTIMO TREN!" z={205} c="#ffd05a" /></svg>
</AbsoluteFill>; };
