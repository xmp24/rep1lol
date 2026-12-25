import React from 'react';
import {AbsoluteFill} from 'remotion';
import {TEMA} from '../tema';
import {tramo, useVida} from '../nucleo/tiempo';
type Tiempo = {inicio?: number; dura?: number};
const {papel, niebla, acento, tinta, placa} = TEMA.color, T = TEMA.letra.titular;

/** líneas que suben desde detrás de un borde, una tras otra */
const Lineas: React.FC<{lineas: string[]; f: number; s: number; estilo: React.CSSProperties; desde?: number; paso?: number}> = ({lineas, f, s, estilo, desde = 0, paso = 9}) => (
  <>{lineas.map((l, i) => { const p = tramo(f, desde + i * paso, 52); return <div key={i} style={{overflow: 'hidden', padding: '0.1em 0.08em 0.14em', margin: '-0.1em -0.08em -0.14em'}}><div style={{...estilo, transform: `translateY(${(1 - p) * 112 - s * 112}%)`, whiteSpace: 'nowrap'}}>{l}</div></div>; })}</>
);

/** PANTALLA. Título de apertura del vídeo. Una o dos líneas cortas. */
export const TituloApertura: React.FC<Tiempo & {lineas: string[]; sub?: string; tam?: number}> = ({lineas, sub, tam = TEMA.tam.titulo, inicio, dura}) => {
  const {f, e, s, visible, d} = useVida(inicio, dura, 34, 28);
  if (!visible) return null;
  const q = tramo(f, 34, 44);
  return (
    <AbsoluteFill style={{opacity: 1 - s * 0.4}}>
      <AbsoluteFill style={{background: 'linear-gradient(90deg, rgba(2,6,18,0.82) 0%, rgba(2,6,18,0.45) 46%, rgba(2,6,18,0) 76%)', opacity: e * (1 - s)}} />
      <AbsoluteFill style={{justifyContent: 'center', paddingLeft: TEMA.margen.x + 20, fontFamily: T, color: papel, transform: `translateX(${(f / d) * 26}px)`}}>
        <Lineas lineas={lineas} f={f} s={s} estilo={{fontSize: tam, fontWeight: 850, fontStretch: '100%', letterSpacing: '-0.025em', lineHeight: 1.0}} />
        <div style={{height: 12, width: 420 * q * (1 - s), background: acento, margin: '48px 0 40px'}} />
        {sub && <div style={{fontSize: 74, fontWeight: 520, opacity: q * (1 - s), maxWidth: 1500, lineHeight: 1.2}}>{sub}</div>}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/** PANTALLA. Tarjeta de capítulo: número gigante en contorno y título. */
export const Capitulo: React.FC<Tiempo & {numero: number; titulo: string; fondo?: number}> = ({numero, titulo, fondo = 0.62, inicio, dura}) => {
  const {f, e, s, visible, d} = useVida(inicio, dura, 40, 26);
  if (!visible) return null;
  const n = tramo(f, 0, 60);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{background: tinta, opacity: fondo * e * (1 - s)}} />
      <div style={{position: 'absolute', left: TEMA.margen.x + 20, top: 0, bottom: 0, display: 'flex', alignItems: 'center', gap: 90, fontFamily: T, color: papel}}>
        <div style={{fontSize: 800, fontWeight: 850, fontStretch: '80%', lineHeight: 0.8, letterSpacing: '-0.05em', color: 'transparent', WebkitTextStroke: `9px ${acento}`, opacity: n * (1 - s), transform: `translateX(${(1 - n) * -160 + (f / d) * 30}px)`, fontVariantNumeric: 'tabular-nums'}}>{numero}</div>
        <div>
          <div style={{fontSize: 68, fontWeight: 560, color: niebla, opacity: tramo(f, 16, 30) * (1 - s), marginBottom: 22}}>Chapter {numero}</div>
          <Lineas lineas={titulo.split('\n')} f={f} s={s} desde={18} estilo={{fontSize: 156, fontWeight: 820, letterSpacing: '-0.02em', lineHeight: 1.04}} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

/** PANTALLA. Un dato que hay que recordar: cifra o palabra en color y su frase. */
export const DatoClave: React.FC<Tiempo & {dato: string; texto: string; lado?: 'izquierda' | 'derecha'; arriba?: number}> = ({dato, texto, lado = 'izquierda', arriba = 460, inicio, dura}) => {
  const {f, s, visible} = useVida(inicio, dura);
  if (!visible) return null;
  const p = tramo(f, 0, 44, 'vuelo'), q = tramo(f, 26, 40);
  return (
    <div style={{position: 'absolute', [lado === 'izquierda' ? 'left' : 'right']: TEMA.margen.x, top: arriba, width: 1180, fontFamily: T, opacity: 1 - s, transform: `translateY(${-s * 40}px)`}}>
      <div style={{background: acento, color: tinta, display: 'inline-block', padding: '20px 46px 26px', fontSize: 220, fontWeight: 850, fontStretch: '92%', letterSpacing: '-0.03em', lineHeight: 1, whiteSpace: 'nowrap', borderRadius: TEMA.radio, clipPath: `inset(0 ${(1 - p) * 100}% 0 0)`}}>{dato}</div>
      <div style={{background: placa, color: papel, padding: '36px 46px 42px', fontSize: 70, fontWeight: 580, lineHeight: 1.22, borderRadius: TEMA.radio, marginTop: 14, textWrap: 'balance', opacity: q, transform: `translateY(${(1 - q) * 36}px)`}}>{texto}</div>
    </div>
  );
};

/** PANTALLA. Cita textual con autor. Las palabras entran en cadena. */
export const Cita: React.FC<Tiempo & {texto: string; autor: string; detalle?: string; fondo?: number}> = ({texto, autor, detalle, fondo = 0.7, inicio, dura}) => {
  const {f, e, s, visible} = useVida(inicio, dura, 40, 28);
  if (!visible) return null;
  const pal = texto.split(' '), q = tramo(f, 20 + pal.length * 3.2, 40);
  return (
    <AbsoluteFill style={{opacity: 1 - s}}>
      <AbsoluteFill style={{background: tinta, opacity: fondo * e}} />
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center'}}>
        <div style={{width: 1900, color: papel}}>
          <div style={{fontFamily: TEMA.letra.cita, fontStyle: 'italic', fontSize: 138, fontWeight: 420, lineHeight: 1.2, letterSpacing: '-0.012em', textIndent: '-0.42em'}}>
            {pal.map((w, i) => { const p = tramo(f, 8 + i * 3.2, 38); return <span key={i} style={{opacity: p, display: 'inline-block', textIndent: 0, transform: `translateY(${(1 - p) * 34}px)`, marginRight: '0.26em'}}>{(i ? '' : '“') + w + (i === pal.length - 1 ? '”' : '')}</span>; })}
          </div>
          <div style={{fontFamily: T, marginTop: 60, opacity: q, transform: `translateY(${(1 - q) * 24}px)`}}><div style={{fontSize: 74, fontWeight: 740, color: acento}}>{autor}</div>{detalle && <div style={{fontSize: 56, fontWeight: 480, color: niebla, marginTop: 6}}>{detalle}</div>}</div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/** PANTALLA. Fuente del dato que se está viendo. Siempre en la misma esquina. */
export const FuentePantalla: React.FC<Tiempo & {texto: string; ejemplo?: boolean}> = ({texto, ejemplo, inicio, dura}) => {
  const {e, s, visible} = useVida(inicio, dura, 30, 20);
  if (!visible) return null;
  return <div style={{position: 'absolute', right: 60, bottom: 44, fontFamily: T, fontSize: TEMA.tam.fuente, fontWeight: 520, color: papel, opacity: e * (1 - s), background: 'rgba(5,11,28,0.78)', borderRadius: TEMA.radio, padding: '8px 22px 12px', whiteSpace: 'nowrap'}}>{ejemplo ? <b style={{color: tinta, background: acento, padding: '2px 16px 4px', borderRadius: 4, textShadow: 'none', marginRight: 16}}>EJEMPLO</b> : 'Source: '}{texto}</div>;
};

export type Frase = {de: number; a: number; texto: string};
/** PANTALLA. Subtítulos: frases con fotograma de entrada y salida. *palabra* sale en color. */
export const Subtitulos: React.FC<{frases: Frase[]; abajo?: number}> = ({frases, abajo = 120}) => {
  const {f} = useVida(0);
  const x = frases.find((q) => f >= q.de && f < q.a);
  if (!x) return null;
  const p = tramo(f, x.de, 12);
  return (
    <div style={{position: 'absolute', left: 260, right: 260, bottom: abajo, textAlign: 'center', fontFamily: T, fontSize: TEMA.tam.subtitulo, fontWeight: 680, lineHeight: 1.24, color: papel, opacity: p, textWrap: 'balance'} as React.CSSProperties}>
      <span style={{background: 'rgba(5,11,28,0.82)', padding: '8px 30px 12px', borderRadius: TEMA.radio, boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone'}}>{x.texto.split(/(\*[^*]+\*)/).map((t, i) => (t.startsWith('*') ? <span key={i} style={{color: acento}}>{t.slice(1, -1)}</span> : t))}</span>
    </div>
  );
};
