import {staticFile} from 'remotion';
import type {Topology, GeometryCollection, MultiPolygon, Polygon} from 'topojson-specification';
import {latAY, P, PERIODO_X, Vista} from './proyeccion';

export type Pais = {
	id: string; iso2: string | null; iso3: string | null;
	nombre: string; name: string; continente: string; subregion: string;
	soberano: string; tipo: string; poblacion: number;
	etiqueta: [number, number]; bbox: [number, number, number, number];
};
type Arco = {x: Float64Array; y: Float64Array; caja: [number, number, number, number]; camino: Path2D; interior: boolean};
type Anillo = {arcos: number[]};
export type Capa = {arcos: Arco[]; paises: Map<string, {pais: Pais; poligonos: Anillo[][]}>};
export type Manifiesto = {tesela: number; niveles: {n: number; escala: number; cols: number; filas: number}[]; nivel5: string[]};
export type Datos = {ligero: Capa; detalle: Capa; rios: Capa; estados: Capa; manifiesto: Manifiesto};

const leer = async (f: string) => {
	const r = await fetch(staticFile(`mapa/${f}`));
	if (!r.ok) throw new Error(`No se pudo leer public/mapa/${f}`);
	return r.json();
};

const capa = (t: Topology): Capa => {
	const {scale, translate} = t.transform!;
	const usos = new Uint8Array(t.arcs.length);
	const paises: Capa['paises'] = new Map();
	const obj = Object.values(t.objects)[0] as GeometryCollection;
	const marca = (a: number) => { const i = a < 0 ? ~a : a; if (usos[i] < 9) usos[i]++; };
	for (const g of obj.geometries) {
		if (g.type === 'Polygon' || g.type === 'MultiPolygon') {
			const ps = g.type === 'Polygon' ? [(g as Polygon).arcs] : (g as MultiPolygon).arcs;
			ps.forEach((p) => p.forEach((r) => r.forEach(marca)));
			const pais = g.properties as unknown as Pais;
			paises.set(pais.id, {pais, poligonos: ps.map((p) => p.map((arcos) => ({arcos})))});
		}
	}
	const arcos = t.arcs.map((a, k): Arco => {
		const x = new Float64Array(a.length);
		const y = new Float64Array(a.length);
		let [px, py] = [0, 0];
		const caja: Arco['caja'] = [Infinity, Infinity, -Infinity, -Infinity];
		const camino = new Path2D();
		for (let i = 0; i < a.length; i++) {
			px += a[i][0]; py += a[i][1];
			const lat = Math.max(-85, py * scale[1] + translate[1]);
			x[i] = P.x0 + P.kx * (px * scale[0] + translate[0]);
			y[i] = latAY(lat);
			caja[0] = Math.min(caja[0], x[i]); caja[1] = Math.min(caja[1], y[i]);
			caja[2] = Math.max(caja[2], x[i]); caja[3] = Math.max(caja[3], y[i]);
			if (i === 0 || Math.abs(x[i] - x[i - 1]) > 800) camino.moveTo(x[i], y[i]); else camino.lineTo(x[i], y[i]);
		}
		return {x, y, caja, camino, interior: usos[k] > 1};
	});
	return {arcos, paises};
};

let promesa: Promise<Datos> | null = null;
export const cargarDatos = () =>
	(promesa ??= Promise.all([
		leer('datos/paises_ligero.topo.json'), leer('datos/paises_detalle.topo.json'),
		leer('datos/rios.topo.json'), leer('datos/estados_usa.topo.json'), leer('manifest.json'),
	]).then(([l, d, r, e, manifiesto]) => ({ligero: capa(l), detalle: capa(d), rios: capa(r), estados: capa(e), manifiesto})));

const COPIAS = [0, PERIODO_X, -PERIODO_X];
const LIMITE_SUR = latAY(-60); // la plantilla no muestra la Antártida

/** Une en un Path2D (ya en píxeles de pantalla) los arcos visibles. */
export const caminoArcos = (c: Capa, v: Vista, w: number, h: number, filtro?: (interior: boolean) => boolean) => {
	const out = new Path2D();
	const [x0, x1, y0, y1] = [-v.tx / v.sx - 3, (w - v.tx) / v.sx + 3, -v.ty / v.sy - 3, (h - v.ty) / v.sy + 3];
	for (const a of c.arcos) {
		if (filtro && !filtro(a.interior)) continue;
		if (a.caja[1] > y1 || a.caja[3] < y0 || a.caja[1] > LIMITE_SUR) continue;
		for (const d of COPIAS) {
			if (a.caja[0] + d > x1 || a.caja[2] + d < x0) continue;
			out.addPath(a.camino, {a: v.sx, d: v.sy, e: v.tx + d * v.sx, f: v.ty});
		}
	}
	return out;
};

/** Contorno de un país como atributo `d` de SVG, en píxeles de pantalla. */
export const caminoPais = (c: Capa, v: Vista, id: string): string => {
	const p = c.paises.get(id);
	if (!p) throw new Error(`País desconocido: ${id}. Usa el campo "id" de paises.json (ESP, FRA, USA...)`);
	const t: string[] = [];
	for (const pol of p.poligonos) for (const an of pol) {
		let primero = true;
		for (const k of an.arcos) {
			const a = c.arcos[k < 0 ? ~k : k];
			const n = a.x.length;
			let [ux, uy] = [NaN, NaN];
			for (let i = primero ? 0 : 1; i < n; i++) {
				const j = k < 0 ? n - 1 - i : i;
				const x = a.x[j] * v.sx + v.tx;
				const y = a.y[j] * v.sy + v.ty;
				// descarta puntos a menos de 0,4 px: no se ven y pesan
				if (i > 0 && i < n - 1 && Math.abs(x - ux) + Math.abs(y - uy) < 0.4) continue;
				t.push(`${primero ? 'M' : 'L'}${x.toFixed(2)} ${y.toFixed(2)}`);
				primero = false; ux = x; uy = y;
			}
		}
		t.push('Z');
	}
	return t.join('');
};
