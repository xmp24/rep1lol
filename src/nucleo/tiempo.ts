import {createContext, useContext} from 'react';
import {interpolate, random, useCurrentFrame, useVideoConfig} from 'remotion';
import {TEMA} from '../tema';
export type Curva = keyof typeof TEMA.curva;
/** 0->1 entre dos fotogramas con una curva del tema */
export const tramo = (f: number, desde: number, dura: number, curva: Curva = 'entrar') =>
  interpolate(f, [desde, desde + Math.max(1, dura)], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: TEMA.curva[curva]});
/** Duración real de una escena montada dentro de una transición (la Sequence de la transición es más corta) */
export const DuracionEscena = createContext<number | null>(null);
/** Entrada y salida de un elemento que vive de `inicio` a `inicio+dura`. e = entrada 0-1, s = salida 0-1 */
export const useVida = (inicio = 0, dura?: number, entra = 34, sale = 22) => {
  const f = useCurrentFrame() - inicio;
  const {durationInFrames} = useVideoConfig();
  const escena = useContext(DuracionEscena);
  const d = dura ?? (escena ?? durationInFrames) - inicio;
  return {f, e: tramo(f, 0, entra), s: tramo(f, d - sale, sale, 'salir'), visible: f >= 0 && f < d, d};
};
export const azar = (semilla: string | number) => random('fx-' + semilla);
/** Formato español: 1.234.567,8 (con punto también en miles de 4 cifras) */
export const numero = (v: number, dec = 0) => {
  const [e, d] = Math.abs(v).toFixed(dec).split('.');
  return (v < 0 ? '−' : '') + e.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (d ? '.' + d : '');
};
