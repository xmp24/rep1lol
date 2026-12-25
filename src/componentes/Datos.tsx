import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {LIENZO, TEMA} from '../tema';
import {useEscena} from '../nucleo/Escena';
import {camino, pais} from '../nucleo/geo';
import {numero, tramo, useVida} from '../nucleo/tiempo';

type Tiempo = {inicio?: number; dura?: number};
const T = TEMA.letra.titular, {papel, niebla, acento, placa, linea, tinta} = TEMA.color;
const tab: React.CSSProperties = {fontVariantNumeric: 'tabular-nums'};
export const Bandera: React.FC<{pais: string; alto?: number}> = ({pais: i, alto = 54}) => <Img src={staticFile(`banderas/${pais(i).i2}.svg`)} style={{height: alto, width: (alto * 4) / 3, objectFit: 'cover', borderRadius: 4, boxShadow: '0 0 0 2px rgba(246,242,233,0.35)', flex: 'none'}} />;
const Titulo: React.FC<{t: string; sub?: string; e: number}> = ({t, sub, e}) => (
  <div style={{opacity: e, transform: `translateY(${(1 - e) * 30}px)`, marginBottom: 44}}>
    <div style={{fontSize: 78, fontWeight: 780, lineHeight: 1.08, color: papel}}>{t}</div>
    {sub && <div style={{fontSize: 48, fontWeight: 480, color: niebla, marginTop: 12}}>{sub}</div>}
  </div>
);

export type Lado = 'izquierda' | 'derecha' | 'centro';
const sitio = (lado: Lado, ancho: number): React.CSSProperties => ({position: 'absolute', width: ancho, left: lado === 'izquierda' ? TEMA.margen.x : lado === 'centro' ? (LIENZO.ancho - ancho) / 2 : LIENZO.ancho - TEMA.margen.x - ancho});

/** PANTALLA. Cifra grande que sube (o baja) hasta su valor. */
export const Contador: React.FC<Tiempo & {valor: number; desde?: number; decimales?: number; prefijo?: string; sufijo?: string; etiqueta: string; cuenta?: number; lado?: Lado; arriba?: number}> = ({valor, desde = 0, decimales = 0, prefijo = '', sufijo = '', etiqueta, cuenta = 110, lado = 'izquierda', arriba = 480, inicio, dura}) => {
  const {f, e, s, visible} = useVida(inicio, dura);
  if (!visible) return null;
  const v = desde + (valor - desde) * tramo(f, 0, cuenta, 'crecer');
  const fin = tramo(f, cuenta - 12, 40);
  return (
    <div style={{...sitio(lado, 1500), top: arriba, textAlign: lado === 'derecha' ? 'right' : lado === 'centro' ? 'center' : 'left', opacity: e * (1 - s), transform: `translateY(${(1 - e) * 60 - s * 40}px)`, fontFamily: T, color: papel, textShadow: TEMA.sombraTexto}}>
      <div style={{fontSize: TEMA.tam.cifra * 0.78, fontWeight: 820, fontStretch: '88%', lineHeight: 0.95, letterSpacing: '-0.02em', whiteSpace: 'nowrap', ...tab}}>{prefijo}{numero(v, decimales)}<span style={{fontSize: '0.42em', fontWeight: 700, marginLeft: 26, letterSpacing: 0}}>{sufijo}</span></div>
      <div style={{height: 10, width: 520 * fin, background: acento, margin: lado === 'centro' ? '30px auto' : lado === 'derecha' ? '30px 0 30px auto' : '30px 0'}} />
      <div style={{fontSize: 66, fontWeight: 560, lineHeight: 1.2}}>{etiqueta}</div>
    </div>
  );
};

export type FilaBarra = {pais?: string; nombre?: string; valor: number; resaltar?: boolean};
/** PANTALLA. Barras horizontales con bandera; entran en cascada y la cifra viaja con la punta. */
export const Barras: React.FC<Tiempo & {titulo: string; sub?: string; filas: FilaBarra[]; unidad?: string; decimales?: number; lado?: Lado; ancho?: number; cascada?: number}> = ({titulo, sub, filas, unidad = '', decimales = 0, lado = 'izquierda', ancho = 1330, cascada = 9, inicio, dura}) => {
  const {f, e, s, visible} = useVida(inicio, dura);
  if (!visible) return null;
  const max = Math.max(...filas.map((x) => x.valor)), hay = filas.some((x) => x.resaltar);
  const util = ancho - 120 - 260; // sitio para la cifra al final
  return (
    <div style={{...sitio(lado, ancho), top: '50%', boxSizing: 'border-box', padding: '56px 60px 60px', background: placa, borderRadius: TEMA.radio, fontFamily: T, color: papel, opacity: e * (1 - s), transform: `translateY(-50%) translateX(${((1 - e) * -90 - s * 60) * (lado === 'derecha' ? -1 : 1)}px)`}}>
      <Titulo t={titulo} sub={sub} e={tramo(f, 6, 34)} />
      {filas.map((x, i) => {
        const t0 = 18 + i * cascada, p = tramo(f, t0, 75, 'crecer'), a = tramo(f, t0, 26);
        const color = !hay || x.resaltar ? TEMA.serie[0] : '#51617F';
        return (
          <div key={i} style={{opacity: a, marginTop: i ? 30 : 0}}>
            <div style={{display: 'flex', alignItems: 'center', gap: 20, fontSize: TEMA.tam.etiqueta, fontWeight: 620, marginBottom: 12}}>{x.pais && <Bandera pais={x.pais} alto={42} />}{x.nombre ?? (x.pais ? pais(x.pais).n : '')}</div>
            <div style={{display: 'flex', alignItems: 'center', height: 46}}>
              <div style={{width: (util * x.valor * p) / max, height: 46, background: color, borderRadius: '0 6px 6px 0'}} />
              <div style={{marginLeft: 20, fontSize: 56, fontWeight: 740, whiteSpace: 'nowrap', ...tab}}>{numero(x.valor * p, decimales)}<span style={{fontWeight: 480, color: niebla, fontSize: 48}}>{unidad && ' ' + unidad}</span></div>
            </div>
          </div>
        );
      })}
    </div>
  );
};

export type Hito = {/** fotograma en el que el cursor llega */ f: number; fecha: string; texto: string};
/** PANTALLA. Línea temporal al pie: un cursor avanza y se posa en cada hito. Usa los mismos `f` que Expansion. */
export const LineaTemporal: React.FC<Tiempo & {hitos: Hito[]; abajo?: number}> = ({hitos, abajo = 120, inicio, dura}) => {
  const {f, e, s, visible} = useVida(inicio, dura);
  if (!visible) return null;
  const ancho = LIENZO.ancho - 2 * TEMA.margen.x - 200, x = (i: number) => 100 + (ancho * i) / Math.max(1, hitos.length - 1);
  let pos = x(0), act = 0;
  hitos.forEach((h, i) => { if (i) { const v = Math.min(46, (h.f - hitos[i - 1].f) * 0.55); pos += (x(i) - x(i - 1)) * tramo(f, h.f - v, v, 'vuelo'); } if (f >= h.f - 6) act = i; });
  const h = hitos[act], q = tramo(f, h.f - 6, 26);
  return (
    <div style={{position: 'absolute', left: TEMA.margen.x, right: TEMA.margen.x, bottom: abajo, opacity: e * (1 - s), transform: `translateY(${(1 - e) * 70 + s * 50}px)`, fontFamily: T, color: papel, background: placa, borderRadius: TEMA.radio, height: 330}}>
      <div style={{position: 'absolute', left: 100, right: 100, top: 40, display: 'flex', alignItems: 'baseline', gap: 36, opacity: q, transform: `translateY(${(1 - q) * 24}px)`, whiteSpace: 'nowrap'}}>
        <span style={{fontSize: 104, fontWeight: 820, color: acento, ...tab}}>{h.fecha}</span><span style={{fontSize: 62, fontWeight: 580}}>{h.texto}</span>
      </div>
      <svg width={LIENZO.ancho - 2 * TEMA.margen.x} height={130} style={{position: 'absolute', left: 0, bottom: 0}}>
        <line x1={x(0)} x2={x(hitos.length - 1)} y1={34} y2={34} stroke={linea} strokeWidth={8} strokeLinecap="round" />
        <line x1={x(0)} x2={pos} y1={34} y2={34} stroke={acento} strokeWidth={8} strokeLinecap="round" />
        {hitos.map((k, i) => <g key={i}><circle cx={x(i)} cy={34} r={14} fill={i <= act ? acento : '#51617F'} stroke={tinta} strokeWidth={5} /><text x={x(i)} y={104} textAnchor="middle" fill={i === act ? papel : niebla} fontSize={46} fontWeight={i === act ? 750 : 480} style={tab}>{k.fecha}</text></g>)}
        <circle cx={pos} cy={34} r={24} fill={papel} stroke={acento} strokeWidth={8} />
      </svg>
    </div>
  );
};

const mezclaHex = (a: string, b: string, t: number) => '#' + [1, 3, 5].map((i) => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - t) + parseInt(b.slice(i, i + 2), 16) * t).toString(16).padStart(2, '0')).join('');
export const colorEscala = (t: number) => { const E = TEMA.escala, q = Math.min(0.9999, Math.max(0, t)) * (E.length - 1), i = Math.floor(q); return mezclaHex(E[i], E[i + 1], q - i); };
export type ValoresPais = Record<string, number>;
/** SUELO. Colorea país a país según su valor. orden: 'valor' (menor a mayor), 'oeste' (de oeste a este) o 'dado'. */
export const Coropletico: React.FC<Tiempo & {valores: ValoresPais; min?: number; max?: number; orden?: 'valor' | 'oeste' | 'dado'; cascada?: number; opacidad?: number}> = ({valores, min, max, orden = 'valor', cascada = 3, opacidad = 0.88, inicio, dura}) => {
  const {f, s, visible} = useVida(inicio, dura);
  const {mapa, cam} = useEscena();
  if (!visible) return null;
  const vs = Object.values(valores), a = min ?? Math.min(...vs), b = max ?? Math.max(...vs);
  const l = Object.entries(valores);
  if (orden === 'valor') l.sort((p, q) => p[1] - q[1]);
  if (orden === 'oeste') l.sort((p, q) => pais(p[0]).lon - pais(q[0]).lon);
  return (
    <g opacity={1 - s}>
      {l.map(([iso, v], i) => {
        const p = tramo(f, i * cascada, 34, 'crecer');
        if (p <= 0) return null;
        const golpe = Math.sin(Math.PI * Math.min(1, p));
        return <path key={iso} d={camino(mapa, cam, iso, 'media').todo} fill={mezclaHex(colorEscala((v - a) / (b - a)), '#FFFFFF', golpe * 0.55)} fillOpacity={opacidad * p} stroke={papel} strokeOpacity={p} strokeWidth={TEMA.trazo.fino} strokeLinejoin="round" />;
      })}
    </g>
  );
};
/** PANTALLA. Leyenda de la escala del coroplético. */
export const LeyendaEscala: React.FC<Tiempo & {titulo: string; min: string; max: string; lado?: Lado; abajo?: number}> = ({titulo, min, max, lado = 'izquierda', abajo = 130, inicio, dura}) => {
  const {e, s, visible} = useVida(inicio, dura);
  if (!visible) return null;
  return (
    <div style={{...sitio(lado, 860), bottom: abajo, boxSizing: 'border-box', padding: '40px 48px', background: placa, borderRadius: TEMA.radio, fontFamily: T, color: papel, opacity: e * (1 - s), transform: `translateY(${(1 - e) * 50}px)`}}>
      <div style={{fontSize: 56, fontWeight: 720, lineHeight: 1.12, marginBottom: 28}}>{titulo}</div>
      <div style={{height: 34, borderRadius: 4, background: `linear-gradient(90deg, ${TEMA.escala.join(',')})`, clipPath: `inset(0 ${(1 - e) * 100}% 0 0)`}} />
      <div style={{display: 'flex', justifyContent: 'space-between', fontSize: 48, fontWeight: 560, marginTop: 14, ...tab}}><span>{min}</span><span>{max}</span></div>
    </div>
  );
};

/** PANTALLA. Etiqueta anclada a un punto del mapa con línea guía. dx/dy: a dónde se va la placa desde el punto. */
export const EtiquetaGuia: React.FC<Tiempo & {lon: number; lat: number; titulo: string; texto?: string; dx?: number; dy?: number; color?: string}> = ({lon, lat, titulo, texto, dx = 300, dy = -240, color = acento, inicio, dura}) => {
  const {f, s, visible} = useVida(inicio, dura);
  const {pantalla} = useEscena();
  if (!visible) return null;
  const p = pantalla(lon, lat), der = dx >= 0, codo = dx * 0.55;
  const l = tramo(f, 4, 34, 'vuelo'), t = tramo(f, 28, 34), a = Math.min(1, l / 0.6), b = Math.max(0, (l - 0.6) / 0.4);
  const X = p.x + dx, Y = p.y + dy, pulso = (f % 100) / 100;
  const d = `M${p.x} ${p.y}L${p.x + codo * a} ${p.y + dy * a}` + (b > 0 ? `L${p.x + codo + (dx - codo) * b} ${Y}` : '');
  return (
    <AbsoluteFill style={{opacity: 1 - s, pointerEvents: 'none'}}>
      <svg width={LIENZO.ancho} height={LIENZO.alto} style={{position: 'absolute', overflow: 'visible'}} fill="none" strokeLinejoin="round">
        <path d={d} stroke={tinta} strokeOpacity={0.6} strokeWidth={13} /><path d={d} stroke={papel} strokeWidth={6} />
        <circle cx={p.x} cy={p.y} r={16 + 34 * pulso} stroke={color} strokeWidth={4} opacity={(1 - pulso) * l} />
        <circle cx={p.x} cy={p.y} r={16 * tramo(f, 0, 18)} fill={color} stroke={tinta} strokeWidth={6} />
      </svg>
      <div style={{position: 'absolute', top: Y, [der ? 'left' : 'right']: der ? X : LIENZO.ancho - X, transform: 'translateY(-50%)', clipPath: der ? `inset(0 ${(1 - t) * 100}% 0 0)` : `inset(0 0 0 ${(1 - t) * 100}%)`, background: placa, borderRadius: TEMA.radio, padding: '26px 40px 28px', fontFamily: T, color: papel, whiteSpace: 'nowrap'}}>
        <div style={{fontSize: 66, fontWeight: 760, lineHeight: 1.1}}>{titulo}</div>
        {texto && <div style={{fontSize: 52, fontWeight: 500, color: niebla, marginTop: 6}}>{texto}</div>}
      </div>
    </AbsoluteFill>
  );
};

export type FilaCompara = {etiqueta: string; a: number; b: number; unidad?: string; decimales?: number};
/** PANTALLA. Dos países cara a cara: cada fila es una barra que crece desde el centro hacia cada lado. */
export const ComparativaPaises: React.FC<Tiempo & {a: string; b: string; filas: FilaCompara[]; colorA?: string; colorB?: string; cascada?: number}> = ({a, b, filas, colorA = TEMA.serie[1], colorB = TEMA.serie[0], cascada = 16, inicio, dura}) => {
  const {f, e, s, visible} = useVida(inicio, dura);
  if (!visible) return null;
  const an = 2040, medio = an / 2;
  const Cab = ({iso, dcha}: {iso: string; dcha?: boolean}) => <div style={{display: 'flex', flexDirection: dcha ? 'row-reverse' : 'row', alignItems: 'center', gap: 32, fontSize: 98, fontWeight: 800}}><Bandera pais={iso} alto={88} />{pais(iso).n}</div>;
  return (
    <div style={{...sitio('centro', an), top: '50%', transform: `translateY(-50%) scale(${0.96 + 0.04 * e})`, opacity: e * (1 - s), background: placa, borderRadius: TEMA.radio, padding: '64px 80px 70px', boxSizing: 'border-box', fontFamily: T, color: papel}}>
      <div style={{display: 'flex', justifyContent: 'space-between', marginBottom: 30}}><Cab iso={a} /><Cab iso={b} dcha /></div>
      {filas.map((x, i) => {
        const t0 = 20 + i * cascada, p = tramo(f, t0, 80, 'crecer'), o = tramo(f, t0, 26), M = Math.max(x.a, x.b), L = medio - 86;
        const cifra = (v: number) => `${numero(v * p, x.decimales)}${x.unidad ? ' ' + x.unidad : ''}`;
        const barra = (v: number, c: string, izq: boolean) => <div style={{width: L, display: 'flex', justifyContent: izq ? 'flex-end' : 'flex-start'}}><div style={{width: (L * v * p) / M, height: 40, background: c, borderRadius: izq ? '6px 0 0 6px' : '0 6px 6px 0'}} /></div>;
        return (
          <div key={i} style={{opacity: o, marginTop: 44}}>
            <div style={{display: 'grid', gridTemplateColumns: '1fr auto 1fr', alignItems: 'baseline', marginBottom: 16}}>
              <span style={{fontSize: 68, fontWeight: 760, ...tab}}>{cifra(x.a)}</span><span style={{fontSize: 52, fontWeight: 520, color: niebla}}>{x.etiqueta}</span><span style={{fontSize: 68, fontWeight: 760, textAlign: 'right', ...tab}}>{cifra(x.b)}</span>
            </div>
            <div style={{display: 'flex', gap: 12, justifyContent: 'center'}}>{barra(x.a, colorA, true)}{barra(x.b, colorB, false)}</div>
          </div>
        );
      })}
    </div>
  );
};
