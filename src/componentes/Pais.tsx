import React, {useId} from 'react';
import {AbsoluteFill, staticFile} from 'remotion';
import {LIENZO, TEMA} from '../tema';
import {ImagenMapa, useEscena} from '../nucleo/Escena';
import {areaKm2, camino, Detalle, pais, siluetaKm} from '../nucleo/geo';
import {numero, tramo, useVida} from '../nucleo/tiempo';

const useCaminos = (isos: string[], detalle: Detalle = 'fina', ultramar = false) => {
  const {mapa, cam} = useEscena();
  return isos.map((i) => camino(mapa, cam, i, detalle, ultramar));
};
const limpio = (s: string) => s.replace(/[^a-zA-Z0-9]/g, '');
type Tiempo = {/** fotograma de entrada */ inicio?: number; /** fotogramas en pantalla; por defecto hasta el final */ dura?: number};

/** SUELO. Oscurece todo menos los países elegidos. */
export const FocoPais: React.FC<Tiempo & {paises: string[]; fuerza?: number; ultramar?: boolean}> = ({paises, fuerza = 0.68, inicio, dura, ultramar}) => {
  const {e, s, visible} = useVida(inicio, dura, 45, 30);
  const c = useCaminos(paises, 'fina', ultramar);
  if (!visible) return null;
  const M = 3000;
  return <path fillRule="evenodd" fill={TEMA.color.noche} opacity={fuerza * e * (1 - s)} d={`M${-M} ${-M}H${LIENZO.ancho + M}V${LIENZO.alto + M}H${-M}Z` + c.map((x) => x.todo).join('')} />;
};

/** SUELO. La frontera se dibuja sola, con una punta de luz que la recorre. */
export const TrazoFrontera: React.FC<Tiempo & {pais: string; color?: string; grosor?: number; trazado?: number; ultramar?: boolean}> = ({pais: iso, color = TEMA.color.acento, grosor = TEMA.trazo.grueso, trazado = 110, inicio, dura, ultramar}) => {
  const {f, s, visible} = useVida(inicio, dura);
  const [c] = useCaminos([iso], 'fina', ultramar);
  if (!visible) return null;
  return (
    <g opacity={1 - s} fill="none" strokeLinejoin="round" strokeLinecap="round">
      {c.trozos.map((d, i) => {
        const p = tramo(f, i ? 12 + Math.min(i, 40) * 1.2 : 0, i ? trazado * 0.5 : trazado, 'vuelo');
        if (p <= 0) return null;
        const g = i ? grosor * 0.7 : grosor;
        const raya = p >= 1 ? undefined : `${p} 2`;
        return (
          <g key={i}>
            <path d={d} pathLength={1} strokeDasharray={raya} stroke={TEMA.color.tinta} strokeOpacity={0.55} strokeWidth={g + 9} />
            <path d={d} pathLength={1} strokeDasharray={raya} stroke={color} strokeOpacity={0.22} strokeWidth={g + 20} />
            <path d={d} pathLength={1} strokeDasharray={raya} stroke={color} strokeWidth={g} />
            {!i && p < 1 && <path d={d} pathLength={1} strokeDasharray="0.012 2" strokeDashoffset={-Math.max(0, p - 0.012)} stroke="#fff" strokeWidth={g * 1.7} />}
          </g>
        );
      })}
    </g>
  );
};

/** SUELO. Rellena el país con un color. modo: crece desde el centro, barre de oeste a este o funde. */
export const RellenoPais: React.FC<Tiempo & {pais: string; color?: string; opacidad?: number; modo?: 'radial' | 'barrido' | 'fundido'; entrada?: number; detalle?: Detalle}> = ({pais: iso, color = TEMA.color.acento, opacidad = 0.62, modo = 'radial', entrada = 60, detalle = 'fina', inicio, dura}) => {
  const {f, s, visible} = useVida(inicio, dura);
  const id = 'r' + limpio(useId());
  const [c] = useCaminos([iso], detalle);
  if (!visible) return null;
  const p = tramo(f, 0, entrada, modo === 'radial' ? 'crecer' : 'vuelo');
  const [x0, y0, x1, y1] = c.caja, an = x1 - x0, al = y1 - y0;
  if (modo === 'fundido' || p >= 1) return <path d={c.todo} fill={color} opacity={opacidad * (modo === 'fundido' ? p : 1) * (1 - s)} />;
  const r = Math.hypot(Math.max(c.centro[0] - x0, x1 - c.centro[0]), Math.max(c.centro[1] - y0, y1 - c.centro[1])) * 1.05 * p;
  return (
    <g opacity={1 - s}>
      <clipPath id={id}><path d={c.todo} /></clipPath>
      <g clipPath={`url(#${id})`}>
        {modo === 'radial'
          ? <><circle cx={c.centro[0]} cy={c.centro[1]} r={r} fill={color} opacity={opacidad} /><circle cx={c.centro[0]} cy={c.centro[1]} r={r} fill="none" stroke="#fff" strokeWidth={10 * (1 - p) + 1} opacity={0.8 * (1 - p)} /></>
          : <><rect x={x0 - 40} y={y0 - 40} width={(an + 80) * p} height={al + 80} fill={color} opacity={opacidad} /><rect x={x0 - 44 + (an + 80) * p} y={y0 - 40} width={8} height={al + 80} fill="#fff" opacity={0.85} /></>}
      </g>
    </g>
  );
};

/** SUELO. Bandera recortada a la silueta, dejando ver algo de relieve, con un brillo lento que la cruza. */
export const BanderaPais: React.FC<Tiempo & {pais: string; opacidad?: number; entrada?: number}> = ({pais: iso, opacidad = 0.86, entrada = 55, inicio, dura}) => {
  const {f, s, visible} = useVida(inicio, dura);
  const id = 'b' + limpio(useId());
  const [c] = useCaminos([iso]);
  if (!visible) return null;
  const p = tramo(f, 0, entrada, 'vuelo');
  const [x0, y0, x1, y1] = c.caja, an = x1 - x0, al = y1 - y0;
  const bw = Math.max(an, (al * 4) / 3) + 12; // la bandera (4:3) siempre cubre la silueta
  const b = x0 - an * 0.6 + ((f % 260) / 260) * an * 2.2;
  return (
    <g opacity={1 - s}>
      <clipPath id={id}><path d={c.todo} /></clipPath>
      <linearGradient id={id + 'g'} x1="0" x2="1" y1="0" y2="0.25"><stop offset="0" stopColor="#fff" stopOpacity="0" /><stop offset="0.5" stopColor="#fff" stopOpacity="0.3" /><stop offset="1" stopColor="#fff" stopOpacity="0" /></linearGradient>
      <g clipPath={`url(#${id})`}>
        <clipPath id={id + 'c'}><path d={`M${x0 - an} ${y0 - al}H${x0 - an + an * 3 * p + 60 * p}L${x0 - an + an * 3 * p - 60} ${y1 + al}H${x0 - an}Z`} /></clipPath>
        <g clipPath={`url(#${id}c)`}>
          <image href={staticFile(`banderas/${pais(iso).i2}.svg`)} x={(x0 + x1) / 2 - bw / 2} y={(y0 + y1) / 2 - bw * 0.375} width={bw} height={bw * 0.75} preserveAspectRatio="none" opacity={opacidad} />
          <rect x={b} y={y0 - 20} width={an * 0.35} height={al + 40} fill={`url(#${id}g)`} />
        </g>
      </g>
      <path d={c.todo} fill="none" stroke={TEMA.color.papel} strokeWidth={TEMA.trazo.medio} strokeLinejoin="round" opacity={p} />
    </g>
  );
};

/** SUELO. El país se levanta del mapa como una pieza sólida, con cantos y sombra. */
export const ExtrusionPais: React.FC<Tiempo & {pais: string; altura?: number; color?: string; entrada?: number; flota?: boolean}> = ({pais: iso, altura = 90, color = TEMA.color.acento, entrada = 70, flota = true, inicio, dura}) => {
  const {f, s, visible} = useVida(inicio, dura, 34, 34);
  const {mapa, cam} = useEscena();
  const id = 'x' + limpio(useId());
  const [c] = useCaminos([iso]);
  if (!visible) return null;
  const h = altura * tramo(f, 0, entrada, 'entrar') * (1 - s) + (flota ? 5 * Math.sin(f / 34) * Math.min(1, f / entrada) * (1 - s) : 0);
  if (h < 0.5) return null;
  const N = Math.min(34, Math.ceil(h / 3));
  return (
    <g>
      {[1, 0.72, 0.45].map((k) => <path key={k} d={c.todo} fill={TEMA.color.tinta} opacity={0.26} stroke={TEMA.color.tinta} strokeWidth={26 * k} strokeLinejoin="round" transform={`translate(${h * 0.55 * k} ${h * 0.4 * k})`} />)}
      {Array.from({length: N}, (_, i) => <path key={i} d={c.trozos.slice(0, 12).join('')} transform={`translate(0 ${-(h * i) / N})`} fill={i === N - 1 ? color : '#8A6A17'} stroke={i > N * 0.75 ? '#B98D1C' : '#6B5212'} strokeWidth={2} />)}
      <clipPath id={id}><path d={c.todo} /></clipPath>
      <g transform={`translate(0 ${-h})`}>
        <g clipPath={`url(#${id})`}>
          <foreignObject x={0} y={0} width={LIENZO.ancho} height={LIENZO.alto} style={{overflow: 'visible'}}><div style={{position: 'relative', width: LIENZO.ancho, height: LIENZO.alto}}><ImagenMapa mapa={mapa} cam={cam} /></div></foreignObject>
          <path d={c.todo} fill="#fff" opacity={0.1} />
        </g>
        <path d={c.todo} fill="none" stroke={color} strokeWidth={TEMA.trazo.medio} strokeLinejoin="round" />
      </g>
    </g>
  );
};

/** PANTALLA. Dos países a la misma escala real (proyección equivalente): B viaja y se posa sobre A. */
export const ComparaTamanos: React.FC<Tiempo & {a: string; b: string; colorA?: string; colorB?: string; areaA?: number; areaB?: number; fondo?: number}> = ({a, b, colorA = TEMA.serie[1], colorB = TEMA.color.acento, areaA, areaB, fondo = 0.88, inicio, dura}) => {
  const {f, e, s, visible} = useVida(inicio, dura, 40, 26);
  if (!visible) return null;
  const A = siluetaKm(a), B = siluetaKm(b);
  const CX = LIENZO.ancho / 2, CY = 640;
  const k = Math.min(1050 / Math.max(A.alto, B.alto), 1080 / Math.max(A.ancho, B.ancho));
  const junta = tramo(f, 95, 80, 'vuelo');
  const sepA = -620 * (1 - junta), sepB = 620 * (1 - junta);
  const aA = areaA ?? areaKm2(a), aB = areaB ?? areaKm2(b);
  const red = (v: number) => (v > 1e5 ? Math.round(v / 1e3) * 1e3 : Math.round(v / 100) * 100);
  const Placa = ({iso, area, color, lado, t}: {iso: string; area: number; color: string; lado: 'left' | 'right'; t: number}) => (
    <div style={{position: 'absolute', bottom: TEMA.margen.y + 10, [lado]: TEMA.margen.x + 60, textAlign: lado, opacity: t, transform: `translateY(${(1 - t) * 40}px)`, fontFamily: TEMA.letra.titular, color: TEMA.color.papel, textShadow: TEMA.sombraTexto}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 22, flexDirection: lado === 'left' ? 'row' : 'row-reverse', fontSize: 74, fontWeight: 750}}><span style={{width: 34, height: 34, background: color, borderRadius: 4}} />{pais(iso).n}</div>
      <div style={{fontSize: 62, fontWeight: 550, color: TEMA.color.niebla, fontVariantNumeric: 'tabular-nums', marginTop: 6}}>{numero(red(area * tramo(f, 25, 60, 'crecer')))} km²</div>
    </div>
  );
  return (
    <AbsoluteFill style={{opacity: 1 - s}}>
      <AbsoluteFill style={{background: TEMA.color.noche, opacity: fondo * e}} />
      <svg width={LIENZO.ancho} height={LIENZO.alto} style={{position: 'absolute'}}>
        <g transform={`translate(${CX + sepA} ${CY}) scale(${k * (0.92 + 0.08 * e)})`} opacity={e}>
          <path d={A.d} fill={colorA} fillOpacity={0.55} stroke={colorA} strokeWidth={7 / k} strokeLinejoin="round" />
        </g>
        <g transform={`translate(${CX + sepB} ${CY - 60 * Math.sin(junta * Math.PI)}) scale(${k * (0.92 + 0.08 * e)})`} opacity={e}>
          <path d={B.d} fill={colorB} fillOpacity={0.62 - 0.24 * junta} stroke={colorB} strokeWidth={7 / k} strokeLinejoin="round" />
        </g>
      </svg>
      <Placa iso={a} area={aA} color={colorA} lado="left" t={tramo(f, 14, 36)} />
      <Placa iso={b} area={aB} color={colorB} lado="right" t={tramo(f, 22, 36)} />
    </AbsoluteFill>
  );
};
