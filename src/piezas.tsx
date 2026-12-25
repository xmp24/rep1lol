import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, staticFile} from 'remotion';
import {LIENZO, TEMA} from './tema';
import {useEscena} from './nucleo/Escena';
import {siluetaKm} from './nucleo/geo';
import {numero, tramo, useVida} from './nucleo/tiempo';
export type Tiempo = {inicio?: number; dura?: number};
const {papel, niebla, acento, placa, linea, tinta} = TEMA.color, T = TEMA.letra.titular;
export const AZUL = '#1E96C8', ROJO = '#E5533D', ORO = '#FFC93C', VERDE = '#49B97A', GRIS = '#51617F';
type Lado = 'izq' | 'der' | 'cen';
const caja = (lado: Lado, an: number): React.CSSProperties => ({position: 'absolute', width: an, boxSizing: 'border-box', left: lado === 'izq' ? TEMA.margen.x : lado === 'cen' ? (LIENZO.ancho - an) / 2 : LIENZO.ancho - TEMA.margen.x - an, fontFamily: T, color: papel});
const Panel: React.FC<Tiempo & {lado?: Lado; an: number; titulo?: string; sub?: string; children: (f: number) => React.ReactNode}> = ({lado = 'izq', an, titulo, sub, inicio, dura, children}) => {
  const {f, e, s, visible} = useVida(inicio, dura, 30, 18);
  if (!visible) return null;
  const dx = lado === 'der' ? 1 : lado === 'izq' ? -1 : 0;
  return <div style={{...caja(lado, an), top: '50%', transform: `translateY(calc(-50% + ${dx ? 0 : (1 - e) * 70}px)) translateX(${dx * ((1 - e) * 110 + s * 70)}px)`, opacity: e * (1 - s), background: placa, borderRadius: TEMA.radio, padding: '54px 62px 58px'}}>
    {titulo && <div style={{fontSize: 74, fontWeight: 790, lineHeight: 1.08, marginBottom: sub ? 10 : 40, textWrap: 'balance'} as React.CSSProperties}>{titulo}</div>}
    {sub && <div style={{fontSize: 48, fontWeight: 480, color: niebla, marginBottom: 40}}>{sub}</div>}
    {children(f)}
  </div>;
};
export type FilaB = {n: string; v: number; c?: string; t?: number; pre?: string; suf?: string; dec?: number};
/** Barras horizontales; cada fila puede entrar en su propio momento (t, fotogramas desde el inicio) */
export const Barras2: React.FC<Tiempo & {titulo: string; sub?: string; filas: FilaB[]; max?: number; lado?: Lado; an?: number}> = ({filas, max, an = 1180, ...r}) => {
  const M = max ?? Math.max(...filas.map((x) => Math.abs(x.v))), util = an - 124 - 330;
  return <Panel an={an} {...r}>{(f) => filas.map((x, i) => {
    const t0 = Math.min(x.t ?? 16 + i * 12, (r.dura ?? 9999) - 130 + i * 8), p = tramo(f, t0, 60, 'crecer'), a = tramo(f, t0, 20);
    return <div key={i} style={{marginTop: i ? 34 : 0, opacity: a, transform: `translateX(${(1 - a) * -40}px)`}}>
      <div style={{fontSize: 54, fontWeight: 620, marginBottom: 12}}>{x.n}</div>
      <div style={{display: 'flex', alignItems: 'center', height: 58}}><div style={{width: Math.max(6, (util * Math.abs(x.v) * p) / M), height: 58, background: x.c ?? TEMA.serie[0], borderRadius: '0 6px 6px 0'}} />
        <div style={{marginLeft: 22, fontSize: 72, fontWeight: 800, whiteSpace: 'nowrap', fontVariantNumeric: 'tabular-nums'}}>{x.pre}{numero(x.v * p, x.dec ?? 0)}{x.suf}</div></div>
    </div>;
  })}</Panel>;
};
/** Barra partida a todo lo ancho: el resultado del referéndum */
export const Partida: React.FC<Tiempo & {a: [string, number, string]; b: [string, number, string]; dec?: number; pie?: string}> = ({a, b, dec = 1, pie, inicio, dura}) => {
  const {f, e, s, visible} = useVida(inicio, dura); if (!visible) return null;
  const p = tramo(f, 6, 80, 'crecer'), W = LIENZO.ancho - 2 * TEMA.margen.x;
  const L = ([n, v, c]: [string, number, string], der: boolean) => <div style={{width: (W * v * p) / 100, background: c, height: 210, display: 'flex', alignItems: 'center', justifyContent: der ? 'flex-end' : 'flex-start', padding: '0 46px', boxSizing: 'border-box', gap: 34, flexDirection: der ? 'row-reverse' : 'row', overflow: 'hidden', whiteSpace: 'nowrap', color: '#fff'}}><span style={{fontSize: 130, fontWeight: 850, fontVariantNumeric: 'tabular-nums'}}>{numero(v * p, dec)}%</span><span style={{fontSize: 76, fontWeight: 680}}>{n}</span></div>;
  return <div style={{position: 'absolute', left: TEMA.margen.x, bottom: 170, width: W, fontFamily: T, opacity: e * (1 - s), transform: `translateY(${(1 - e) * 80 + s * 60}px)`}}>
    <div style={{display: 'flex', justifyContent: 'space-between', background: placa, borderRadius: TEMA.radio, overflow: 'hidden', position: 'relative'}}>{L(a, false)}{L(b, true)}<div style={{position: 'absolute', left: W / 2 - 3, top: 0, bottom: 0, width: 6, background: papel, opacity: p}} /></div>
    {pie && <div style={{fontSize: 60, fontWeight: 600, color: papel, marginTop: 22, textShadow: TEMA.sombraTexto, opacity: tramo(f, 70, 30)}}>{pie}</div>}
  </div>;
};
export type Carta = {k?: string; t: string; d?: string; c?: string; en?: number; marca?: 'si' | 'no' | 'medio'};
const Marca: React.FC<{m: 'si' | 'no' | 'medio'; tam?: number}> = ({m, tam = 84}) => <svg width={tam} height={tam} viewBox="0 0 24 24" fill="none" strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" style={{flex: 'none'}}><circle cx={12} cy={12} r={11} fill={m === 'si' ? VERDE : m === 'no' ? ROJO : TEMA.serie[0]} />{m === 'si' ? <path d="M6.5 12.5l3.6 3.6L17.5 8.5" stroke="#fff" /> : m === 'no' ? <path d="M8 8l8 8M16 8l-8 8" stroke="#fff" /> : <path d="M7 12h10" stroke="#fff" />}</svg>;
/** Fila de tarjetas que entran una a una (en = fotograma relativo) */
export const Tarjetas: React.FC<Tiempo & {cartas: Carta[]; abajo?: number; titulo?: string; columnas?: number}> = ({cartas, abajo = 190, titulo, columnas, inicio, dura}) => {
  const {f, s, visible} = useVida(inicio, dura); if (!visible) return null;
  const n = columnas ?? cartas.length;
  return <div style={{position: 'absolute', left: TEMA.margen.x, right: TEMA.margen.x, bottom: abajo, fontFamily: T, color: papel, opacity: 1 - s, transform: `translateY(${s * 50}px)`}}>
    {titulo && <div style={{display: 'inline-block', background: placa, padding: '16px 34px 20px', borderRadius: TEMA.radio, fontSize: 80, fontWeight: 800, marginBottom: 26, opacity: tramo(f, 0, 24)}}>{titulo}</div>}
    <div style={{display: 'grid', gridTemplateColumns: `repeat(${n}, 1fr)`, gap: 26}}>{cartas.map((c, i) => { const p = tramo(f, Math.min(c.en ?? 6 + i * 10, (dura ?? 9999) - 85 + i * 6), 34); return <div key={i} style={{background: placa, borderTop: `12px solid ${c.c ?? acento}`, borderRadius: TEMA.radio, padding: n > 5 ? '26px 24px 30px' : '34px 38px 40px', opacity: p, transform: `translateY(${(1 - p) * 90}px)`}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 22}}>{c.marca && <Marca m={c.marca} tam={70} />}{c.k && <div style={{fontSize: n > 5 ? 46 : 58, fontWeight: 760, color: c.c ?? acento, fontVariantNumeric: 'tabular-nums'}}>{c.k}</div>}</div>
      <div style={{fontSize: n > 5 ? 50 : 60, fontWeight: 740, lineHeight: 1.12, marginTop: c.k || c.marca ? 12 : 0}}>{c.t}</div>{c.d && <div style={{fontSize: 46, fontWeight: 480, color: niebla, lineHeight: 1.2, marginTop: 12}}>{c.d}</div>}</div>; })}</div>
  </div>;
};
/** Marcador de promesas: se rellena al final del vídeo */
export const Marcador: React.FC<Tiempo & {titulo: string; filas: {t: string; r?: string; m?: 'si' | 'no' | 'medio'; en: number}[]}> = ({filas, ...r}) => <Panel an={1960} lado="cen" {...r}>{(f) => filas.map((x, i) => { const p = tramo(f, 10 + i * 6, 26), q = tramo(f, Math.min(x.en, (r.dura ?? 9999) - 80), 26); return <div key={i} style={{display: 'flex', alignItems: 'center', gap: 36, padding: '26px 0', borderTop: `3px solid ${linea}`, opacity: p}}>
  <div style={{width: 84, height: 84, borderRadius: 42, border: x.m ? undefined : `5px dashed ${niebla}`, boxSizing: 'border-box', flex: 'none', transform: x.m ? `scale(${0.4 + 0.6 * q})` : undefined, opacity: x.m ? q : 1}}>{x.m && <Marca m={x.m} />}</div>
  <div style={{fontSize: 66, fontWeight: 740, width: x.r ? 700 : undefined}}>{x.t}</div>{x.r && <div style={{fontSize: 56, fontWeight: 520, color: papel, flex: 1, lineHeight: 1.15, opacity: q, transform: `translateX(${(1 - q) * 40}px)`}}>{x.r}</div>}</div>; })}</Panel>;
/** Índice 2019 = 100: dos líneas que se separan */
export const Indice: React.FC<Tiempo & {t2: number}> = ({t2, ...r}) => <Panel an={1400} titulo="UK exports to the EU" sub="After inflation. 2019 = 100" {...r}>{(f) => { const X0 = 70, X1 = 900, y = (v: number) => 470 - ((v - 75) / 60) * 440;
  const L = (v: number, c: string, n: string, t0: number) => { const p = tramo(f, t0, 80, 'vuelo'); return p > 0 && <g><line x1={X0} y1={y(100)} x2={X0 + (X1 - X0) * p} y2={y(100 + (v - 100) * p)} stroke={c} strokeWidth={14} strokeLinecap="round" /><circle cx={X0 + (X1 - X0) * p} cy={y(100 + (v - 100) * p)} r={20} fill="#fff" stroke={c} strokeWidth={9} /><text x={X1 + 44} y={y(v) + 2} fill={papel} fontSize={84} fontWeight={820} opacity={tramo(f, t0 + 60, 24)}>{v > 100 ? '+' : '−'}{Math.abs(v - 100)}%</text><text x={X1 + 44} y={y(v) + 58} fill={c} fontSize={52} fontWeight={680} opacity={tramo(f, t0 + 60, 24)}>{n}</text></g>; };
  return <svg width={1276} height={560} style={{fontFamily: T}}><line x1={X0} x2={X1} y1={y(100)} y2={y(100)} stroke={linea} strokeWidth={5} strokeDasharray="14 12" />{['2019', '2025'].map((a, i) => <text key={a} x={i ? X1 : X0} y={550} textAnchor="middle" fill={niebla} fontSize={50} fontWeight={560}>{a}</text>)}{L(86, ROJO, 'Goods', 14)}{L(128, AZUL, 'Services', t2)}</svg>; }}</Panel>;
/** Rangos de los estudios de PIB */
export const Rangos: React.FC<Tiempo & {filas: [string, number, number][]; sub: string}> = ({filas, ...r}) => <Panel an={1760} lado="cen" titulo="How much smaller is the UK economy because of Brexit?" {...r}>{(f) => <div>{filas.map(([n, a, b], i) => { const p = tramo(f, 16 + i * 14, 50, 'crecer'), k = 88; return <div key={n} style={{display: 'flex', alignItems: 'center', height: 92, opacity: tramo(f, 16 + i * 14, 20)}}><div style={{width: 600, whiteSpace: 'nowrap', fontSize: 50, fontWeight: 600}}>{n}</div><div style={{position: 'relative', width: 900, height: 60, background: 'rgba(246,242,233,0.06)'}}><div style={{position: 'absolute', left: a === b ? a * k - 22 : a * k, width: (a === b ? 44 : (b - a) * k) * p, top: 8, height: 44, background: ROJO, borderRadius: 22}} /></div><div style={{fontSize: 54, fontWeight: 780, marginLeft: 26, whiteSpace: 'nowrap', opacity: p}}>−{a === b ? a : `${a}–${b}`}%</div></div>; })}</div>}</Panel>;
/** Texto de lugar pegado al mapa */
export const Lugar: React.FC<Tiempo & {lon: number; lat: number; t: string; d?: string; tam?: number; c?: string}> = ({lon, lat, t, d, tam = 74, c = papel, inicio, dura}) => {
  const {f, s, visible} = useVida(inicio, dura); const {pantalla} = useEscena(); if (!visible) return null;
  const p = pantalla(lon, lat), e = tramo(f, 0, 26);
  return <div style={{position: 'absolute', left: p.x, top: p.y, transform: `translate(-50%,-50%) scale(${0.8 + 0.2 * e})`, opacity: e * (1 - s), fontFamily: T, textAlign: 'center', color: c, fontWeight: 820, fontSize: tam, lineHeight: 1, whiteSpace: 'nowrap', WebkitTextStroke: `12px ${tinta}`, paintOrder: 'stroke fill'} as React.CSSProperties}>{t}{d && <div style={{fontSize: tam * 1.25, marginTop: 8, fontVariantNumeric: 'tabular-nums'}}>{d}</div>}</div>;
};
/** Rótulo de capítulo: pequeño y rápido, no para el vídeo */
export const Rotulo: React.FC<Tiempo & {n: number; t: string}> = ({n, t, inicio, dura}) => { const {f, s, visible} = useVida(inicio, dura); if (!visible) return null; const p = tramo(f, 0, 40, 'vuelo');
  return <div style={{position: 'absolute', left: TEMA.margen.x, top: TEMA.margen.y, display: 'flex', fontFamily: T, clipPath: `inset(0 ${(1 - p + s) * 100}% 0 0)`}}><div style={{background: acento, color: tinta, fontSize: 84, fontWeight: 850, padding: '18px 34px 22px'}}>{n}</div><div style={{background: placa, color: papel, fontSize: 78, fontWeight: 760, padding: '20px 44px 24px 36px', whiteSpace: 'nowrap'}}>{t}</div></div>; };
/** Autobús de la promesa, dibujado con formas propias y sin logotipos */
export const Bus: React.FC<Tiempo> = ({inicio, dura}) => { const {f, s, visible} = useVida(inicio, dura); if (!visible) return null; const p = tramo(f, 0, 90, 'vuelo'), g = f * 4 * (1 - p) + p * 0; const b = Math.sin(f / 5) * 3;
  return <svg width={1900} height={900} viewBox="0 0 1900 900" style={{position: 'absolute', left: 330, top: 330, transform: `translateX(${(1 - p) * 2400 - s * 2600}px)`, fontFamily: T}}>
    <ellipse cx={950} cy={846} rx={880} ry={30} fill="#000" opacity={0.45} /><g transform={`translate(0 ${b})`}><rect x={60} y={110} width={1780} height={640} rx={60} fill="#C8322B" /><rect x={60} y={660} width={1780} height={90} fill="#8E1F1B" />
    {[0, 1, 2, 3, 4, 5, 6].map((i) => <rect key={i} x={330 + i * 208} y={165} width={184} height={170} rx={14} fill="#13233F" />)}<rect x={96} y={165} width={200} height={300} rx={20} fill="#1B3157" /><path d="M110 455L200 175H280L190 455Z" fill="#fff" opacity={0.12} />
    <text x={1060} y={468} textAnchor="middle" fill="#fff" fontSize={112} fontWeight={850}>“£350 million a week”</text><text x={1060} y={590} textAnchor="middle" fill="#fff" fontSize={78} fontWeight={600} opacity={tramo(f, 90, 40)}>for the health service instead</text><rect x={70} y={590} width={90} height={50} rx={12} fill="#FFE9A8" /></g>
    {[420, 1480].map((x) => <g key={x} transform={`translate(${x} 760) rotate(${-g})`}><circle r={92} fill="#10141E" /><circle r={46} fill="#8C95A8" />{[0, 60, 120].map((a) => <rect key={a} x={-6} y={-44} width={12} height={88} fill="#59627A" transform={`rotate(${a})`} />)}</g>)}</svg>; };
/** Balanza: k(f) de -1 (coste) a 1 (ganancia) */
export const Balanza: React.FC<Tiempo & {a: string; b: string; de: number; hasta: number}> = ({a, b, de, hasta, inicio, dura}) => { const {f, e, s, visible} = useVida(inicio, dura); if (!visible) return null; const k = de + (hasta - de) * tramo(f, 20, 110, 'vuelo') + 0.04 * Math.sin(f / 22), g = k * 13, r = (g * Math.PI) / 180; const pl = (sg: number, t: string, c: string) => { const x = 900 + sg * 560 * Math.cos(r), y = 240 + sg * 560 * Math.sin(r); return <g><path d={`M${x} ${y}L${x - 190} ${y + 330}M${x} ${y}L${x + 190} ${y + 330}`} stroke={niebla} strokeWidth={6} /><path d={`M${x - 230} ${y + 330}H${x + 230}Q${x} ${y + 470} ${x - 230} ${y + 330}Z`} fill={c} /><text x={x} y={y + 290} textAnchor="middle" fill={papel} fontSize={72} fontWeight={800} stroke={tinta} strokeWidth={12} paintOrder="stroke">{t}</text></g>; };
  return <svg width={1800} height={1000} style={{position: 'absolute', left: 380, top: 260 + (1 - e) * 80, opacity: e * (1 - s), fontFamily: T}} fill="none"><rect x={0} y={60} width={1800} height={920} rx={6} fill={placa} /><path d="M900 240V880M700 890H1100" stroke={papel} strokeWidth={20} strokeLinecap="round" /><g transform={`rotate(${g} 900 240)`}><path d="M340 240H1460" stroke={acento} strokeWidth={18} strokeLinecap="round" /></g><circle cx={900} cy={240} r={26} fill={acento} />{pl(-1, a, ROJO)}{pl(1, b, VERDE)}</svg>; };
/** Pregunta final */
export const Pregunta: React.FC<Tiempo & {t: string}> = ({t, inicio, dura}) => { const {f, visible} = useVida(inicio, dura); if (!visible) return null; return <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', background: `rgba(2,6,18,${0.55 * tramo(f, 0, 30)})`, fontFamily: T}}><div style={{fontSize: 168, fontWeight: 850, color: papel, textAlign: 'center', letterSpacing: '-0.02em', lineHeight: 1.08, width: 1900, textWrap: 'balance', transform: `scale(${0.94 + 0.06 * tramo(f, 0, 40)})`, opacity: tramo(f, 0, 24)} as React.CSSProperties}>{t}</div></AbsoluteFill>; };
export type ClipDef = {archivo: string; tipo: 'video' | 'foto'; desde?: number; credito: string};
/** Imagen real a pantalla completa con movimiento continuo y crédito */
export const Clip: React.FC<{c: ClipDef; inicio: number; dura: number}> = ({c, inicio, dura}) => { const {f, visible} = useVida(inicio, dura); if (!visible) return null; const e = tramo(f, 0, 16, 'vuelo'), s = tramo(f, dura - 16, 16, 'vuelo'), z = 1.04 + 0.07 * (f / dura); const st: React.CSSProperties = {width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${z}) translateX(${(f / dura - 0.5) * 24}px)`};
  return <AbsoluteFill style={{clipPath: `inset(0 ${s * 100}% 0 ${(1 - e) * 100}%)`, background: tinta, overflow: 'hidden'}}>{c.tipo === 'video' ? <Sequence from={inicio} layout="none"><OffthreadVideo muted src={staticFile('clips/' + c.archivo)} startFrom={Math.round((c.desde ?? 0) * 60)} style={st} /></Sequence> : <Img src={staticFile('clips/' + c.archivo)} style={st} />}<div style={{position: 'absolute', left: 60, bottom: 44, fontFamily: T, fontSize: 38, fontWeight: 520, color: papel, background: 'rgba(5,11,28,0.7)', padding: '6px 18px 10px', borderRadius: 6}}>{c.credito}</div></AbsoluteFill>; };
/** Dos Reinos Unidos a la vez: el real y el simulado (el que se quedó), con distinto tamaño */
export const DosReinos: React.FC<Tiempo & {t2: number}> = ({t2, inicio, dura}) => { const {f, e, s, visible} = useVida(inicio, dura); if (!visible) return null; const S = siluetaKm('GBR'), k = 0.72, q = tramo(f, t2, 50), h = 1 - 0.07 * tramo(f, t2 + 40, 90, 'crecer');
  const G = (x: number, c: string, z: number, o: number, t: string, d: string, dis: boolean) => <g opacity={o} transform={`translate(${x} ${610 + Math.sin(f / 40 + x) * 8})`}><g transform={`scale(${k * z})`}><path d={S.d} fill={c} fillOpacity={dis ? 0.2 : 0.75} stroke={c} strokeWidth={6 / k} strokeDasharray={dis ? '18 12' : undefined} strokeLinejoin="round" /></g><text y={540} textAnchor="middle" fill={papel} fontSize={78} fontWeight={820}>{t}</text><text y={610} textAnchor="middle" fill={niebla} fontSize={52} fontWeight={520}>{d}</text></g>;
  return <AbsoluteFill style={{opacity: e * (1 - s)}}><AbsoluteFill style={{background: `rgba(4,10,30,0.8)`}} /><svg width={2560} height={1440} style={{position: 'absolute', fontFamily: T}}>{G(780, ORO, h, tramo(f, 6, 34), 'Real Britain', 'Left the EU', false)}{G(1780, AZUL, 1, q, 'Simulated Britain', 'Stayed. Built from similar countries', true)}</svg></AbsoluteFill>; };
/** Golpe seco frente a pinchazo lento */
export const Pinchazo: React.FC<Tiempo & {t2: number}> = ({t2, ...r}) => <Panel an={1900} lado="cen" titulo="Two ways to lose speed" {...r}>{(f) => { const p = tramo(f, 10, 60, 'vuelo'), q = tramo(f, t2, 110, 'vuelo'); const A = 'M60 90H520L560 430H1500', B = 'M60 90C500 110 900 210 1500 330'; return <svg width={1776} height={500} fill="none" strokeLinecap="round" strokeLinejoin="round" style={{fontFamily: T}}><path d="M60 470H1500" stroke={linea} strokeWidth={5} /><path d={A} pathLength={1} strokeDasharray={`${p} 2`} stroke={GRIS} strokeWidth={13} /><path d={B} pathLength={1} strokeDasharray={`${q} 2`} stroke={ORO} strokeWidth={17} /><text x={620} y={410} fill={niebla} fontSize={60} fontWeight={700} opacity={tramo(f, 50, 24)}>Car accident</text><text x={960} y={170} fill={ORO} fontSize={72} fontWeight={820} opacity={tramo(f, t2 + 30, 30)}>Slow puncture</text></svg>; }}</Panel>;
