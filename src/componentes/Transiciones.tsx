import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {LIENZO, TEMA} from '../tema';
import {siluetaKm} from '../nucleo/geo';
import {tramo} from '../nucleo/tiempo';
const {ancho: W, alto: H} = LIENZO;

/**
 * Todas funcionan igual: ponlas en una Sequence que dure lo que la transición y pasa la escena saliente en `de`
 * y la entrante en `a`. Cada escena se monta solo mientras se ve.
 */
export type TransicionProps = {de: React.ReactNode; a: React.ReactNode};
const usarP = () => { const f = useCurrentFrame(), {durationInFrames: d} = useVideoConfig(); return {f, d, b: Math.min(1, f / Math.max(1, d - 1))}; };

/** Atraviesa una capa de nubes: la cámara se hunde en blanco y sale en la otra escena. */
export const TransicionNubes: React.FC<TransicionProps> = ({de, a}) => {
  const {b} = usarP();
  const tapa = Math.sin(Math.PI * b) ** 0.8, z = 1 + 0.35 * b * b;
  const nube = (k: number, dx: number, dy: number) => <Img src={staticFile('texturas/nubes.webp')} style={{position: 'absolute', left: -W * 0.25, top: -H * 0.25, width: W * 1.5, height: H * 1.5, maxWidth: 'none', opacity: Math.min(1, tapa * 1.5), transform: `translate(${dx}px,${dy}px) scale(${k * (0.8 + 2.6 * b ** 1.4)})`}} />;
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      {b < 0.5 ? <AbsoluteFill style={{transform: `scale(${z})`}}>{de}</AbsoluteFill> : <AbsoluteFill style={{transform: `scale(${1 + 0.1 * (1 - TEMA.curva.entrar(Math.min(1, (b - 0.5) * 2)))})`}}>{a}</AbsoluteFill>}
      {nube(1, 0, 0)}{nube(1.5, 260, -120)}{nube(2.1, -340, 160)}
      <AbsoluteFill style={{background: '#E9EDF3', opacity: Math.min(1, Math.max(0, (tapa - 0.62) / 0.34))}} />
    </AbsoluteFill>
  );
};

/** La escena nueva entra por la silueta de un país que crece hasta llenar la pantalla. */
export const TransicionSilueta: React.FC<TransicionProps & {pais: string}> = ({de, a, pais}) => {
  const {b} = usarP();
  const S = siluetaKm(pais), base = 900 / Math.max(S.alto, S.ancho);
  const k = base * (b < 0.42 ? tramo(b * 1000, 0, 420) : 1 + 26 * ((b - 0.42) / 0.58) ** 3.2);
  const giro = -8 * (1 - Math.min(1, b / 0.42));
  const t = `translate(${W / 2} ${H / 2}) rotate(${giro}) scale(${Math.max(0.0001, k)})`;
  return (
    <AbsoluteFill>
      <AbsoluteFill>{de}</AbsoluteFill>
      <AbsoluteFill style={{background: TEMA.color.tinta, opacity: 0.55 * Math.min(1, b / 0.3)}} />
      <svg width={0} height={0} style={{position: 'absolute'}}><clipPath id={'ts' + pais} clipPathUnits="userSpaceOnUse"><path d={S.d} transform={t} />{b > 0.97 && <rect width={W} height={H} />}</clipPath></svg>
      <AbsoluteFill style={{clipPath: `url(#ts${pais})`}}>{a}</AbsoluteFill>
      <svg width={W} height={H} style={{position: 'absolute'}}><path d={S.d} transform={t} fill="none" stroke={TEMA.color.acento} strokeWidth={9 / Math.max(k, 0.001)} strokeLinejoin="round" opacity={1 - Math.min(1, Math.max(0, (b - 0.6) / 0.2))} /></svg>
    </AbsoluteFill>
  );
};

/** Un meridiano luminoso barre la pantalla y deja detrás la escena nueva. */
export const TransicionMeridiano: React.FC<TransicionProps> = ({de, a}) => {
  const {b} = usarP();
  const p = TEMA.curva.vuelo(b), x = -160 + (W + 320) * p, cur = 260 * Math.sin(Math.PI * p);
  const borde = `M${x} -20Q${x + cur} ${H / 2} ${x} ${H + 20}`;
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `translateX(${p * 130}px) scale(1.12)`}}>{de}</AbsoluteFill>
      <svg width={0} height={0} style={{position: 'absolute'}}><clipPath id="tm" clipPathUnits="userSpaceOnUse"><path d={borde + 'L-400 1500L-400 -60Z'} /></clipPath></svg>
      <AbsoluteFill style={{clipPath: 'url(#tm)'}}><AbsoluteFill style={{transform: `translateX(${(p - 1) * 130}px) scale(${1 + 0.1 * (1 - p)})`}}>{a}</AbsoluteFill></AbsoluteFill>
      <svg width={W} height={H} style={{position: 'absolute'}} fill="none">{[[60, 0.12], [26, 0.3], [8, 1]].map(([w, o]) => <path key={w} d={borde} stroke={TEMA.color.acento} strokeWidth={w} strokeOpacity={o} />)}</svg>
    </AbsoluteFill>
  );
};

/** Franjas de latitud que se cierran en tinta y se abren con la escena nueva. Buena para cambiar de capítulo. */
export const TransicionLatitudes: React.FC<TransicionProps & {franjas?: number}> = ({de, a, franjas = 7}) => {
  const {b} = usarP();
  const h = H / franjas;
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: TEMA.color.tinta}}>
      {b < 0.5 ? de : a}
      {Array.from({length: franjas}, (_, i) => {
        const r = (i / franjas) * 0.16, c = TEMA.curva.vuelo(Math.min(1, Math.max(0, (b - r) / 0.32))), o = TEMA.curva.vuelo(Math.min(1, Math.max(0, (b - 0.52 - r) / 0.32)));
        const x0 = W * o, x1 = W * c;
        return x1 > x0 ? <div key={i} style={{position: 'absolute', top: i * h - 1, height: h + 2, left: x0, width: x1 - x0, background: TEMA.color.tinta}}><div style={{position: 'absolute', right: 0, top: 0, bottom: 0, width: 8, background: TEMA.color.acento, opacity: c < 1 ? 1 : 0}} /><div style={{position: 'absolute', left: 0, top: 0, bottom: 0, width: 8, background: TEMA.color.acento, opacity: o > 0 ? 1 : 0}} /></div> : null;
      })}
    </AbsoluteFill>
  );
};
