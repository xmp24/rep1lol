import React from 'react';
import {TEMA} from '../tema';
import {useEscena} from '../nucleo/Escena';
import {azar, tramo, useVida} from '../nucleo/tiempo';
import {RellenoPais, TrazoFrontera} from './Pais';

export type LonLat = [number, number];
type Tiempo = {inicio?: number; dura?: number};
/** curva cuadrática en el plano del suelo. arco: 0 recta, 0.25 normal, negativo = al otro lado */
const useCurva = (de: LonLat, a: LonLat, arco: number) => {
  const {suelo} = useEscena();
  const A = suelo(...de), B = suelo(...a);
  const C: LonLat = [(A[0] + B[0]) / 2 + (B[1] - A[1]) * arco, (A[1] + B[1]) / 2 - (B[0] - A[0]) * arco];
  const en = (t: number): LonLat => [0, 1].map((i) => (1 - t) ** 2 * A[i] + 2 * t * (1 - t) * C[i] + t * t * B[i]) as LonLat;
  const dir = (t: number) => Math.atan2(2 * (1 - t) * (C[1] - A[1]) + 2 * t * (B[1] - C[1]), 2 * (1 - t) * (C[0] - A[0]) + 2 * t * (B[0] - C[0]));
  /** trozo de la curva de 0 a t */
  const hasta = (t: number) => { const q: LonLat = [A[0] + (C[0] - A[0]) * t, A[1] + (C[1] - A[1]) * t], p = en(t); return `M${A}Q${q} ${p}`; };
  return {A, B, C, en, dir, hasta, largo: Math.hypot(B[0] - A[0], B[1] - A[1])};
};

/** SUELO. Ruta que avanza con su punta; al llegar queda la línea. estilo 'flecha' o 'viaje' (discontinua con punto). */
export const Ruta: React.FC<Tiempo & {de: LonLat; a: LonLat; arco?: number; color?: string; grosor?: number; viaje?: number; estilo?: 'flecha' | 'viaje'}> = ({de, a, arco = 0.22, color = TEMA.color.acento, grosor = TEMA.trazo.grueso, viaje = 100, estilo = 'flecha', inicio, dura}) => {
  const {f, s, visible} = useVida(inicio, dura);
  const c = useCurva(de, a, arco);
  if (!visible) return null;
  const p = tramo(f, 0, viaje, 'vuelo');
  const [x, y] = c.en(p), g = (c.dir(Math.max(p, 0.001)) * 180) / Math.PI;
  const corte = estilo === 'flecha' ? Math.max(0, p - (grosor * 2.2) / Math.max(1, c.largo)) : p;
  const onda = (f % 90) / 90;
  return (
    <g opacity={1 - s} fill="none" strokeLinecap={estilo === 'viaje' ? 'butt' : 'round'}>
      <path d={c.hasta(corte)} stroke={TEMA.color.tinta} strokeOpacity={0.6} strokeWidth={grosor + 9} />
      <path d={c.hasta(corte)} stroke={color} strokeWidth={grosor} strokeDasharray={estilo === 'viaje' ? `${grosor * 2.6} ${grosor * 1.7}` : undefined} />
      <circle cx={c.A[0]} cy={c.A[1]} r={13 * tramo(f, 0, 20)} fill={TEMA.color.papel} stroke={TEMA.color.tinta} strokeWidth={5} />
      <g transform={`translate(${x} ${y}) rotate(${g})`} opacity={tramo(f, 4, 10)}>
        {estilo === 'flecha'
          ? <path d={`M${grosor * 0.6} 0L${-grosor * 2.6} ${-grosor * 2}L${-grosor * 1.9} 0L${-grosor * 2.6} ${grosor * 2}Z`} fill={color} stroke={TEMA.color.tinta} strokeWidth={5} paintOrder="stroke" strokeLinejoin="round" />
          : <><circle r={grosor * 1.6 + 26 * onda} stroke={color} strokeWidth={4} opacity={1 - onda} /><circle r={grosor * 1.6} fill="#fff" stroke={color} strokeWidth={6} /></>}
      </g>
    </g>
  );
};

/** SUELO. Corriente continua de partículas entre dos puntos: comercio, migración, gas, datos... */
export const Flujo: React.FC<Tiempo & {de: LonLat; a: LonLat; arco?: number; color?: string; cantidad?: number; ancho?: number; velocidad?: number; tam?: number; guia?: boolean}> = ({de, a, arco = 0.2, color = TEMA.color.acento, cantidad = 70, ancho = 46, velocidad = 1, tam = 7, guia = true, inicio, dura}) => {
  const {f, e, s, visible} = useVida(inicio, dura, 40, 30);
  const c = useCurva(de, a, arco);
  if (!visible) return null;
  const k = `${de}${a}`;
  return (
    <g opacity={1 - s}>
      {guia && <path d={c.hasta(1)} fill="none" stroke={color} strokeOpacity={0.2 * e} strokeWidth={ancho * 1.5} strokeLinecap="round" />}
      {Array.from({length: cantidad}, (_, i) => {
        const v = 0.0042 * velocidad * (0.75 + 0.5 * azar(k + 'v' + i));
        const vida = f * v + azar(k + 'o' + i) - 1; // todas nacen en el origen durante el primer ciclo
        if (vida < 0) return null;
        const t = vida % 1;
        const [x, y] = c.en(t), g = c.dir(t);
        const d = (azar(k + 'd' + i) + azar(k + 'e' + i) - 1) * ancho * (0.45 + 0.9 * Math.sin(Math.PI * t));
        const op = Math.min(1, t * 9, (1 - t) * 9), r = tam * (0.6 + 0.8 * azar(k + 'r' + i));
        const px = x - Math.sin(g) * d, py = y + Math.cos(g) * d, l = r * 5;
        return (
          <g key={i} opacity={op}>
            <line x1={px - Math.cos(g) * l} y1={py - Math.sin(g) * l} x2={px} y2={py} stroke={color} strokeOpacity={0.4} strokeWidth={r} strokeLinecap="round" />
            <circle cx={px} cy={py} r={r} fill={i % 4 ? color : '#fff'} />
          </g>
        );
      })}
    </g>
  );
};

/** SUELO. Ondas que salen de un punto: terremoto, explosión, influencia, capital. radio en km. */
export const Ondas: React.FC<Tiempo & {lon: number; lat: number; radioKm?: number; color?: string; anillos?: number; ciclo?: number}> = ({lon, lat, radioKm = 900, color = TEMA.serie[2], anillos = 4, ciclo = 130, inicio, dura}) => {
  const {f, e, s, visible} = useVida(inicio, dura);
  const {suelo} = useEscena();
  if (!visible) return null;
  const [x, y] = suelo(lon, lat);
  const R = Math.abs(suelo(lon, Math.min(84, lat + radioKm / 111.2))[1] - y);
  return (
    <g opacity={1 - s} fill="none">
      {Array.from({length: anillos}, (_, i) => {
        const q = f / ciclo - i / anillos;
        if (q < 0) return null;
        const t = q % 1, r = R * (1 - (1 - t) ** 1.7);
        return <g key={i} opacity={(1 - t) ** 1.2}><circle cx={x} cy={y} r={r} fill={color} fillOpacity={0.16} stroke={color} strokeWidth={4 + 10 * (1 - t)} /></g>;
      })}
      <circle cx={x} cy={y} r={20 * e} fill={color} stroke={TEMA.color.papel} strokeWidth={6} />
    </g>
  );
};

export type Etapa = {/** fotograma en el que entra */ f: number; paises: string[]; color?: string; /** true: estos países se van del territorio */ salen?: boolean};
/** SUELO. Un territorio que crece por etapas: cada grupo se rellena desde su centro y queda delimitado. */
export const Expansion: React.FC<Tiempo & {etapas: Etapa[]; color?: string; opacidad?: number; escalon?: number}> = ({etapas, color = TEMA.color.acento, opacidad = 0.6, escalon = 5, inicio = 0, dura}) => (
  <>
    {etapas.map((et) => et.paises.map((p, j) => {
      const t = et.f + j * escalon;
      if (et.salen) return <Destello key={p + 's'} pais={p} inicio={inicio + t} color={TEMA.serie[2]} dura={150} />;
      const fuera = etapas.find((x) => x.salen && x.f > et.f && x.paises.includes(p));
      return (
        <React.Fragment key={p}>
          <RellenoPais pais={p} color={et.color ?? color} opacidad={opacidad} detalle="media" entrada={48} inicio={inicio + t} dura={fuera ? fuera.f - t + 22 : dura === undefined ? undefined : dura - t} />
          <Destello pais={p} inicio={inicio + t} />
        </React.Fragment>
      );
    }))}
  </>
);
/** contorno claro que aparece al entrar un país y se apaga */
const Destello: React.FC<{pais: string; inicio: number; color?: string; dura?: number}> = ({pais, inicio, color = TEMA.color.papel, dura = 80}) => <TrazoFrontera pais={pais} color={color} grosor={5} trazado={44} inicio={inicio} dura={dura} />;
