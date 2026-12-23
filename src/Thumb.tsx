import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {Casa} from './Casa';
import {Bola, FH, INK} from './Lib';
export const Thumb: React.FC = () => { const f = useCurrentFrame(); const T = (y: number, s: number, t: string, c: string, x = 960) => <text x={x} y={y} fontFamily={FH} fontSize={s} fill={c} stroke={INK} strokeWidth={s * 0.17} strokeLinejoin="round" paintOrder="stroke" textAnchor="middle">{t}</text>;
  return <AbsoluteFill style={{background: '#111'}}><svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{position: 'absolute'}}><g style={{filter: 'brightness(.62) saturate(.9) hue-rotate(-8deg)'}} transform="translate(960,540) scale(1.25) translate(-1130,-620)"><Casa f={40} dark={1} candles={0} rain={1} /></g></svg><AbsoluteFill style={{background: 'radial-gradient(circle at 50% 74%,rgba(255,214,120,.42),rgba(12,10,50,.5) 60%)'}} />
  <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{position: 'absolute'}}>{f === 1 ? <><Bola c="MX" x={640} y={770} r={262} e="cry" f={40} trophy="L" tg={0.9} look={0.5} /><Bola c="FR" x={1290} y={840} r={150} e="smug" f={60} look={-0.7} /><Bola c="AR" x={1560} y={815} r={165} e="smug" f={90} look={-0.8} /><Bola c="DE" x={1790} y={880} r={150} e="smug" f={120} look={-0.8} /></> : <Bola c="MX" x={960} y={778} r={272} e="cry" f={40} trophy="R" tg={0.9} />}
  {T(205, 235, f === 1 ? '¿CAMPEÓN?' : 'NADIE', '#fff', f === 1 ? 960 : 560)}{f !== 1 && T(205, 235, 'VINO', '#ffb21a', 1390)}</svg></AbsoluteFill>; };
