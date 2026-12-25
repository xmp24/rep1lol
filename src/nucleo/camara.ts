import {interpolateZoom} from 'd3-interpolate';
import {LIENZO, TEMA} from '../tema';
import type {MapaFuente, Punto} from './mapas';

export type Clave = {
  /** fotograma en el que la cámara llega aquí */
  f: number; lon: number; lat: number;
  /** 1 = mundo entero; 6 = Europa occidental; 12 = un país mediano */
  zoom: number;
  /** inclinación 2.5D en grados (0-50) y giro en grados */
  incl?: number; giro?: number;
};
export type Camara = {s: number; sy: number; tx: number; ty: number; incl: number; giro: number; zoom: number};
const {ancho: W, alto: H} = LIENZO;
export const PERSPECTIVA = 2900;

const cache = new Map<string, (t: number) => [number, number, number]>();
const mezcla = (a: number, b: number, t: number) => a + (b - a) * t;

/** Cámara en un fotograma: vuelo de van Wijk entre claves + deriva lenta que nunca se detiene. */
export const camaraEn = (m: MapaFuente, claves: Clave[], frame: number, deriva = 1): Camara => {
  const k360 = m.ancho;
  const vista = (k: Clave): [number, number, number] => { const [u, v] = m.proyectar(k.lon, k.lat); return [u, v, k360 / k.zoom]; };
  let i = 0;
  while (i < claves.length - 2 && frame >= claves[i + 1].f) i++;
  const a = claves[i], b = claves[Math.min(i + 1, claves.length - 1)];
  const bruto = b.f === a.f ? 1 : Math.min(1, Math.max(0, (frame - a.f) / (b.f - a.f)));
  const t = TEMA.curva.vuelo(bruto);
  const id = JSON.stringify([m.src, a, b]);
  let fn = cache.get(id);
  if (!fn) { fn = (interpolateZoom as unknown as {rho: (r: number) => typeof interpolateZoom}).rho(1.05)(vista(a), vista(b)) as (t: number) => [number, number, number]; cache.set(id, fn); }
  const [u0, v0, w0] = fn(t);
  const zoom = (k360 / w0) * (1 + deriva * 0.018 * Math.sin(frame / 240));
  const s = (zoom * W) / k360;
  const lat = mezcla(a.lat, b.lat, t), sy = s * m.estirar(lat, zoom);
  const u = u0 + (deriva * 16 * Math.sin(frame / 165)) / s;
  const v = v0 + (deriva * 10 * Math.sin(frame / 214 + 0.8)) / sy;
  const borde = (t0: number, vis: number, tot: number) => (tot <= vis ? (vis - tot) / 2 : Math.min(0, Math.max(vis - tot, t0)));
  return {
    s, sy, zoom,
    tx: borde(W / 2 - s * u, W, s * m.ancho), ty: borde(H / 2 - sy * v, H, sy * m.alto),
    incl: mezcla(a.incl ?? 0, b.incl ?? 0, t),
    giro: mezcla(a.giro ?? 0, b.giro ?? 0, t) + deriva * 0.25 * Math.sin(frame / 260) * ((a.incl ?? 0) + (b.incl ?? 0) > 0 ? 1 : 0),
  };
};

/** Píxel de mapa -> plano del suelo (pantalla antes de inclinar). Aquí se dibujan países, rutas y flujos. */
export const aSuelo = (c: Camara, [u, v]: Punto): Punto => [c.s * u + c.tx, c.sy * v + c.ty];
/** Píxel de mapa -> píxel final de pantalla, contando inclinación y giro (igual que hace el CSS del suelo). */
export const aPantalla = (c: Camara, [u, v]: Punto): {x: number; y: number; escala: number} => {
  const x0 = c.s * u + c.tx - W / 2, y0 = c.sy * v + c.ty - H / 2;
  const g = (c.giro * Math.PI) / 180, i = (c.incl * Math.PI) / 180;
  const x1 = x0 * Math.cos(g) - y0 * Math.sin(g), y1 = x0 * Math.sin(g) + y0 * Math.cos(g);
  const e = PERSPECTIVA / (PERSPECTIVA - y1 * Math.sin(i));
  return {x: W / 2 + x1 * e, y: H / 2 + y1 * Math.cos(i) * e, escala: e};
};
