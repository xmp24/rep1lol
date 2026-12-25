// Proyección única del canal. Los mismos números que projection.json.
export const ANCHO = 2560;
export const ALTO = 1440;
export const P = {kx: 7.268, x0: 1252.4, ky: 8.046, y0: 815.5, a: 0.6};
export const PERIODO_X = 360 * P.kx;
const R = Math.PI / 180;

export type LonLat = [number, number];
export type Camara = {lon: number; lat: number; zoom: number};

/** lon/lat -> píxel del mapa mundial 2560x1440 (sin cámara). */
export const project = ([lon, lat]: LonLat): [number, number] => [
	P.x0 + P.kx * (lon < -172.32 ? lon + 360 : lon),
	latAY(lat),
];
export const latAY = (lat: number) =>
	P.y0 - (P.ky / P.a / R) * Math.log(Math.tan(Math.PI / 4 + (P.a * lat * R) / 2));
export const unproject = ([x, y]: [number, number]): LonLat => [
	(x - P.x0) / P.kx,
	(2 / (P.a * R)) * (Math.atan(Math.exp(((P.y0 - y) * P.a * R) / P.ky)) - Math.PI / 4),
];

const suave = (a: number, b: number, x: number) => {
	const t = Math.min(1, Math.max(0, (x - a) / (b - a)));
	return t * t * (3 - 2 * t);
};

/** Corrección vertical: 1 en el mundo entero, forma real del país al acercarse. */
export const estiramiento = (cam: Camara, formaReal = true) => {
	if (!formaReal) return 1;
	const vReal = (P.kx * Math.cos(P.a * cam.lat * R)) / (P.ky * Math.cos(cam.lat * R));
	return 1 + suave(1.5, 5, cam.zoom) * (vReal - 1);
};

export type Vista = {sx: number; sy: number; tx: number; ty: number; cam: Camara};
/** Afín mundo->pantalla: X*sx+tx, Y*sy+ty. Nunca deja ver fuera del mapa. */
export const camara = (cam: Camara, formaReal = true, ancho = ANCHO, alto = ALTO): Vista => {
	const k = Math.max(ancho / ANCHO, alto / ALTO);
	const sx = Math.max(1, cam.zoom) * k;
	const sy = sx * estiramiento(cam, formaReal);
	const [xc, yc] = project([cam.lon, cam.lat]);
	const mx = ancho / 2 / sx;
	const my = alto / 2 / sy;
	const x = Math.min(ANCHO - mx, Math.max(mx, xc));
	const y = Math.min(ALTO - my, Math.max(my, yc));
	return {sx, sy, tx: ancho / 2 - x * sx, ty: alto / 2 - y * sy, cam};
};
/** lon/lat -> píxel de pantalla con la cámara aplicada. */
export const aPantalla = (v: Vista, p: LonLat): [number, number] => {
	const [x, y] = project(p);
	return [x * v.sx + v.tx, y * v.sy + v.ty];
};

/** Cámara que encuadra una caja [oeste, sur, este, norte]; margen 0.12 = 12 % por lado. */
export const encuadrar = (bbox: number[], margen = 0.12, zoomMax = 25): Camara => {
	const [o, s, e, n] = bbox;
	const lon = (o + e) / 2;
	const lat = unproject([0, (latAY(s) + latAY(n)) / 2])[1];
	const util = 1 - 2 * margen;
	let zoom = Math.min(zoomMax, (ANCHO * util) / ((e - o) * P.kx));
	for (let i = 0; i < 6; i++) {
		const h = (latAY(s) - latAY(n)) * estiramiento({lon, lat, zoom});
		zoom = Math.min(zoomMax, (ANCHO * util) / ((e - o) * P.kx), (ALTO * util) / h);
	}
	return {lon, lat, zoom: Math.max(1, zoom)};
};

/** Viaje suave entre dos cámaras (van Wijk y Nuij, 2003): aleja, cruza y acerca sin tirones. */
export const viajar = (a: Camara, b: Camara, t: number, rho = 1.2): Camara => {
	const [ax, ay] = project([a.lon, a.lat]);
	const [bx, by] = project([b.lon, b.lat]);
	const w0 = ANCHO / a.zoom;
	const w1 = ANCHO / b.zoom;
	const dx = bx - ax;
	const dy = by - ay;
	const d2 = dx * dx + dy * dy;
	const r2 = rho * rho;
	const r4 = r2 * r2;
	let u: number;
	let w: number;
	if (d2 < 1e-9) {
		w = w0 * Math.pow(w1 / w0, t);
		u = 0;
	} else {
		const d1 = Math.sqrt(d2);
		const b0 = (w1 * w1 - w0 * w0 + r4 * d2) / (2 * w0 * r2 * d1);
		const b1 = (w1 * w1 - w0 * w0 - r4 * d2) / (2 * w1 * r2 * d1);
		const r0 = Math.log(Math.sqrt(b0 * b0 + 1) - b0);
		const r1 = Math.log(Math.sqrt(b1 * b1 + 1) - b1);
		const S = (r1 - r0) / rho;
		const s = t * S;
		const c = Math.cosh(r0);
		u = (w0 / (r2 * d1)) * (c * Math.tanh(rho * s + r0) - Math.sinh(r0));
		w = (w0 * c) / Math.cosh(rho * s + r0);
	}
	const [lon, lat] = unproject([ax + u * dx, ay + u * dy]);
	return {lon, lat, zoom: ANCHO / w};
};

export type Clave = Camara & {f: number};
const facil = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
/** Cámara a partir de fotogramas clave [{f, lon, lat, zoom}, ...]. */
export const camaraEnClaves = (claves: Clave[], f: number): Camara => {
	if (f <= claves[0].f) return claves[0];
	for (let i = 0; i < claves.length - 1; i++) {
		const [a, b] = [claves[i], claves[i + 1]];
		if (f <= b.f) return viajar(a, b, facil((f - a.f) / (b.f - a.f)));
	}
	return claves[claves.length - 1];
};
