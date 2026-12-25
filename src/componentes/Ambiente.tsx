import React, {useMemo} from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import luces from '../datos/luces.json';
import {LIENZO, TEMA} from '../tema';
import {useEscena} from '../nucleo/Escena';
import {azar, tramo, useVida} from '../nucleo/tiempo';
const {ancho: W, alto: H} = LIENZO;

/** PANTALLA. Nubes con paralaje: acompañan a la cámara pero más cerca del espectador, y avanzan con el viento. */
export const Nubes: React.FC<{opacidad?: number; viento?: number; escala?: number; sombra?: boolean}> = ({opacidad = 0.5, viento = 1, escala = 1, sombra = true}) => {
  const f = useCurrentFrame();
  const {cam} = useEscena();
  const capa = (k: number, dx: number, op: number, src = 'nubes') => {
    const z = escala * k * Math.max(1, cam.zoom ** 0.55), an = 2560 * z, al = 1440 * z;
    const x = (((cam.tx * 0.32 * k + f * 1.1 * viento * k + dx) % an) - an) % an, y = (((cam.ty * 0.32 * k + dx * 0.6) % al) - al) % al;
    const t: React.ReactNode[] = [];
    for (let i = 0; x + i * an < W; i++) for (let j = 0; y + j * al < H; j++) {
      if (x + (i + 1) * an < 0 || y + (j + 1) * al < 0) continue;
      t.push(<Img key={`${k}${i}-${j}`} src={staticFile(`texturas/${src}.webp`)} style={{position: 'absolute', left: 0, top: 0, width: 2560, height: 1440, maxWidth: 'none', transformOrigin: '0 0', transform: `translate(${x + i * an}px,${y + j * al}px) scale(${z * 1.0005})`, opacity: op}} />);
    }
    return t;
  };
  return (
    <AbsoluteFill style={{overflow: 'hidden', opacity: opacidad, pointerEvents: 'none'}}>
      {sombra && <AbsoluteFill style={{transform: 'translate(46px,60px)'}}>{capa(1, 0, 1, 'nubes_sombra')}</AbsoluteFill>}
      {capa(1, 0, 1)}
    </AbsoluteFill>
  );
};

/** PANTALLA. Oscurece las esquinas para llevar el ojo al centro. */
export const Vineta: React.FC<{fuerza?: number}> = ({fuerza = 0.6}) => (
  <AbsoluteFill style={{pointerEvents: 'none', opacity: fuerza, background: 'radial-gradient(ellipse 78% 82% at 50% 48%, rgba(2,6,18,0) 48%, rgba(2,6,18,0.55) 82%, rgba(2,6,18,0.95) 100%)'}} />
);

/** PANTALLA. Grano de película muy sutil; cambia cada 3 fotogramas con semilla fija. */
export const Grano: React.FC<{fuerza?: number}> = ({fuerza = 0.05}) => {
  const n = Math.floor(useCurrentFrame() / 3);
  return <AbsoluteFill style={{overflow: 'hidden', pointerEvents: 'none', opacity: fuerza}}><Img src={staticFile('texturas/grano.png')} style={{position: 'absolute', width: 2880, height: 1640, maxWidth: 'none', left: -Math.floor(azar('gx' + n) * 320), top: -Math.floor(azar('gy' + n) * 200)}} /></AbsoluteFill>;
};

/** SUELO. Cae la noche y se encienden las ciudades (posiciones y tamaño reales; el halo urbano es decorativo). */
export const LucesNocturnas: React.FC<{inicio?: number; dura?: number; noche?: number; entrada?: number; brillo?: number}> = ({inicio, dura, noche = 0.8, entrada = 80, brillo = 1}) => {
  const {f, s, visible} = useVida(inicio, dura, 34, 50);
  const {mapa, cam} = useEscena();
  const pts = useMemo(() => (luces as number[][]).map((l) => { const o = new Float64Array(l.length); for (let i = 0; i < l.length; i += 2) { const p = mapa.proyectar(l[i], l[i + 1]); o[i] = p[0]; o[i + 1] = p[1]; } return o; }), [mapa]);
  if (!visible) return null;
  const n = tramo(f, 0, entrada, 'crecer') * (1 - s);
  const GRUPOS = 6; // se encienden por tandas
  const d = pts.map((p) => {
    const g = Array.from({length: GRUPOS}, () => '');
    for (let i = 0; i < p.length; i += 2) {
      const x = p[i] * cam.s + cam.tx, y = p[i + 1] * cam.sy + cam.ty;
      if (x < -500 || x > W + 500 || y < -900 || y > H + 100) continue;
      g[(i / 2) % GRUPOS] += `M${x.toFixed(1)} ${y.toFixed(1)}h0`;
    }
    return g;
  });
  const z = Math.min(2.4, Math.max(0.75, cam.zoom ** 0.5 / 2.1));
  const capas = [[0, 26, 0.05, '#FF9D3C'], [0, 9, 0.22, TEMA.color.luz], [0, 3.6, 0.95, '#FFF1CF'], [1, 30, 0.13, '#FFB04D'], [1, 6, 0.95, '#FFF6E0'], [2, 64, 0.15, '#FFB04D'], [2, 10, 1, '#FFFFFF']] as const;
  return (
    <g>
      <rect x={-3000} y={-3000} width={W + 6000} height={H + 6000} fill={TEMA.color.noche} opacity={noche * n} />
      {capas.map(([c, w, o, col], k) => d[c].map((t, g) => {
        const on = tramo(f, entrada * 0.35 + g * 9, 34, 'entrar') * (1 - s);
        return on > 0 && t ? <path key={`${k}-${g}`} d={t} stroke={col} strokeWidth={w * z} strokeLinecap="round" strokeOpacity={o * on * brillo * (0.94 + 0.06 * Math.sin(f / 23 + g * 2))} fill="none" /> : null;
      }))}
    </g>
  );
};

/** PANTALLA. La luz del día gira: amanecer cálido, mediodía neutro, atardecer. de/a en horas (6-20). */
export const LuzCambiante: React.FC<{de?: number; a?: number; fuerza?: number; inicio?: number; dura?: number}> = ({de = 7, a = 19, fuerza = 1, inicio = 0, dura}) => {
  const {f, d, s, visible} = useVida(inicio, dura, 34, 60);
  if (!visible) return null;
  const h = de + (a - de) * Math.min(1, f / d);
  const t = (h - 13) / 6; // -1 amanecer, 0 mediodía, 1 atardecer
  const c = Math.min(1, Math.abs(t)) ** 1.5 * fuerza * (dura ? 1 - s : 1), ang = 90 + t * 62;
  const calido = t < 0 ? '255,186,120' : '255,128,62';
  return <AbsoluteFill style={{pointerEvents: 'none', background: `linear-gradient(${ang + (t > 0 ? 180 : 0)}deg, rgba(${calido},${0.42 * c}) 0%, rgba(${calido},${0.14 * c}) 38%, rgba(8,14,52,${0.3 * c}) 68%, rgba(4,8,34,${0.66 * c}) 100%)`}} />;
};
