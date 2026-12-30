import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {INK} from './HospChars';
import {Bandera, SolD, Cara, Pj} from './Sol';
export const Mini: React.FC = () => { const f = 30; const hh = 760 * 9 / 14; return <AbsoluteFill style={{overflow: 'hidden', background: '#5fbcf2'}}>
  <Img src={staticFile('f/plaza_lejos.png')} style={{position: 'absolute', left: -160, top: 30, width: 2240, height: 1260}} /><Img src={staticFile('f/plaza.png')} style={{position: 'absolute', left: -160, top: 60, width: 2240, height: 1260}} />
  <svg width={1920} height={1080} style={{position: 'absolute'}}><g transform="translate(960,640)">{Array.from({length: 20}, (_, i) => <path key={i} d="M-40,-300 L-120,-1500 H120 L40,-300 Z" fill="#fff" opacity={.22} transform={`rotate(${i * 18})`} />)}</g>
    <path d="M900,300 L720,1060 M1020,300 L1200,1060" stroke={INK} strokeWidth={46} strokeLinecap="round" /><path d="M900,300 L720,1060 M1020,300 L1200,1060" stroke="#c0733a" strokeWidth={28} strokeLinecap="round" />
    <g transform={`translate(${960 - 380},290) rotate(-2 380 240)`}><rect x={14} y={20} width={760} height={hh} fill="rgba(20,10,40,.4)" /><Bandera d="huevo" w={760} f={0} k={.9} /><rect x={8} y={hh / 3 - 2} width={744} height={hh / 3 + 4} fill="#fffdf6" /><g transform={`translate(380,${hh / 2}) scale(1.02,.98)`}><SolD r={104} tipo="huevo" /><Cara r={92} tipo="emoji" /></g><rect width={760} height={hh} fill="none" stroke={INK} strokeWidth={14} strokeLinejoin="round" /></g></svg>
  <Pj f={f} a={{c: 'ES', x: 335, y: 780, r: 235, e: 'laugh', look: 1, rot: -8, still: true}} />
  <svg width={1920} height={1080} style={{position: 'absolute'}}><g transform="translate(742,500) rotate(64) scale(1.9)"><path d="M0,0 L-9,-22 H9 Z" fill="#f6b40e" stroke={INK} strokeWidth={5} strokeLinejoin="round" transform="rotate(180)" /><rect x={-15} y={22} width={30} height={88} rx={7} fill="#fffaf0" stroke={INK} strokeWidth={6} /><rect x={-15} y={104} width={30} height={46} rx={8} fill="#f6b40e" stroke={INK} strokeWidth={6} /></g></svg>
  <Pj f={f} a={{c: 'AR', x: 1590, y: 790, r: 225, e: 'furious', look: -1, rot: 8, still: true}} />
  <svg width={1920} height={1080} style={{position: 'absolute'}}><text x={960} y={215} textAnchor="middle" fontFamily="Lilita" fontSize={218} stroke={INK} strokeWidth={44} strokeLinejoin="round" paintOrder="stroke"><tspan fill="#fff">¿ES UN </tspan><tspan fill="#ffd05a">HUEVO?</tspan></text></svg>
</AbsoluteFill>; };
