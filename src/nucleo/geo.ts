import g10 from '../datos/geo10.json';
import g50 from '../datos/geo50.json';
import tabla from '../datos/paises.json';
import type {MapaFuente, Punto} from './mapas';
import {aSuelo, type Camara} from './camara';

/** Geometría: Natural Earth (dominio público). Cada país: polígonos -> anillos -> [lon,lat,lon,lat...] */
type Geo = Record<string, number[][][]>;
const GEO = {fina: g10 as unknown as Geo, media: g50 as unknown as Geo};
export type Pais = {n: string; i2: string; pob: number; pobA: number; pib: number; pibA: number; lon: number; lat: number; cont: string};
export const PAISES = tabla as Record<string, Pais>;
export type Detalle = keyof typeof GEO;
/** Países cuyos territorios de ultramar se dejan fuera del dibujo salvo que se pida `ultramar` */
const SIN_ULTRAMAR = new Set(['FRA', 'NLD', 'NOR']);

export const pais = (iso: string): Pais => {
  const p = PAISES[iso];
  if (!p) throw new Error(`No existe el país "${iso}". Usa el código ISO de 3 letras (ESP, FRA, USA...).`);
  return p;
};
const caja = (r: number[]) => {
  let a = 1e9, b = 1e9, c = -1e9, d = -1e9;
  for (let i = 0; i < r.length; i += 2) { a = Math.min(a, r[i]); c = Math.max(c, r[i]); b = Math.min(b, r[i + 1]); d = Math.max(d, r[i + 1]); }
  return [a, b, c, d];
};
export const poligonos = (iso: string, det: Detalle = 'fina', ultramar = false): number[][][] => {
  const ps = GEO[det][iso] ?? GEO.fina[iso] ?? [];
  if (ultramar || !SIN_ULTRAMAR.has(iso) || !ps.length) return ps;
  const k = caja(ps[0][0]);
  return ps.filter((p) => { const c = caja(p[0]); return c[0] < k[2] + 12 && c[2] > k[0] - 12 && c[1] < k[3] + 12 && c[3] > k[1] - 12; });
};
type Pieza = {anillos: Float64Array[]; caja: number[]};
const c1 = new Map<string, Pieza[]>();
const piezas = (m: MapaFuente, iso: string, det: Detalle, ultramar: boolean) => {
  const id = m.src + iso + det + ultramar;
  let r = c1.get(id);
  if (!r) {
    r = poligonos(iso, det, ultramar).map((p) => {
      const anillos = p.map((a) => { const o = new Float64Array(a.length); for (let i = 0; i < a.length; i += 2) { const q = m.proyectar(a[i], a[i + 1]); let x = q[0]; if (i) { if (x - o[i - 2] > 1300) x -= 2616.48; else if (o[i - 2] - x > 1300) x += 2616.48; } o[i] = x; o[i + 1] = q[1]; } return o; });
      return {anillos, caja: caja(anillos[0] as unknown as number[])};
    });
    c1.set(id, r);
  }
  return r;
};
export type Camino = {trozos: string[]; todo: string; caja: number[]; centro: Punto};
/**
 * Trazado SVG del país en el plano del suelo, en píxeles y para la cámara dada.
 * Se simplifica a menos de un píxel, así que el detalle sigue al zoom. trozos[0] = polígono mayor; caja = la del mayor.
 */
export const camino = (m: MapaFuente, c: Camara, iso: string, det: Detalle = 'fina', ultramar = false): Camino => {
  const trozos: string[] = [];
  let k: number[] = [0, 0, 0, 0];
  piezas(m, iso, det, ultramar).forEach((p, n) => {
    const b = [p.caja[0] * c.s + c.tx, p.caja[1] * c.sy + c.ty, p.caja[2] * c.s + c.tx, p.caja[3] * c.sy + c.ty];
    if (!n) k = b;
    else if (b[2] - b[0] < 1.5 && b[3] - b[1] < 1.5) return;
    let d = '';
    for (const a of p.anillos) {
      let px = 1e9, py = 1e9;
      for (let i = 0; i < a.length; i += 2) {
        const x = a[i] * c.s + c.tx, y = a[i + 1] * c.sy + c.ty;
        const dx = x - px, dy = y - py;
        if (dx * dx + dy * dy < 0.8 && i < a.length - 2) continue;
        d += (i ? 'L' : 'M') + x.toFixed(2) + ' ' + y.toFixed(2); px = x; py = y;
      }
      d += 'Z';
    }
    trozos.push(d);
  });
  const p = pais(iso);
  return {trozos, todo: trozos.join(''), caja: k, centro: aSuelo(c, m.proyectar(p.lon, p.lat))};
};
const R = 6371.0072;
const areaAnillo = (a: number[]) => {
  let s = 0; const n = a.length, q = Math.PI / 180;
  for (let i = 0; i < n; i += 2) { const j = (i + 2) % n; s += (a[j] - a[i]) * q * (2 + Math.sin(a[i + 1] * q) + Math.sin(a[j + 1] * q)); }
  return Math.abs((s * R * R) / 2);
};
/** Superficie en km² medida sobre la geometría (esfera equivalente) */
export const areaKm2 = (iso: string) => poligonos(iso).reduce((t, p) => t + areaAnillo(p[0]) - p.slice(1).reduce((h, a) => h + areaAnillo(a), 0), 0);
/** Silueta a escala real: proyección equivalente centrada en el país; 1 unidad = 1 km, origen en el centro de su caja */
export const siluetaKm = (iso: string) => {
  const ps = poligonos(iso); const b = caja(ps[0][0]); const q = Math.PI / 180;
  const l0 = ((b[0] + b[2]) / 2) * q, f0 = ((b[1] + b[3]) / 2) * q;
  let a0 = 1e9, b0 = 1e9, a1 = -1e9, b1 = -1e9;
  const an = ps.map((p) => p.map((r) => { const o: Punto[] = []; for (let i = 0; i < r.length; i += 2) {
    const l = r[i] * q - l0, f = r[i + 1] * q;
    const k = Math.sqrt(2 / (1 + Math.sin(f0) * Math.sin(f) + Math.cos(f0) * Math.cos(f) * Math.cos(l)));
    const x = R * k * Math.cos(f) * Math.sin(l), y = -R * k * (Math.cos(f0) * Math.sin(f) - Math.sin(f0) * Math.cos(f) * Math.cos(l));
    a0 = Math.min(a0, x); a1 = Math.max(a1, x); b0 = Math.min(b0, y); b1 = Math.max(b1, y); o.push([x, y]); } return o; }));
  const cx = (a0 + a1) / 2, cy = (b0 + b1) / 2;
  return {ancho: a1 - a0, alto: b1 - b0, d: an.map((p) => p.map((r) => 'M' + r.map(([x, y]) => (x - cx).toFixed(1) + ' ' + (y - cy).toFixed(1)).join('L') + 'Z').join('')).join('')};
};
