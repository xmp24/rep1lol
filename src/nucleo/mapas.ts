/** Registro de mapas de fondo. Para cambiar de mapa: añade una entrada y usa su clave en la prop `mapa`. */
export type Punto = [number, number];
export type MapaFuente = {
  src: string;                               // ruta dentro de public/
  ancho: number; alto: number;               // tamaño lógico en píxeles de mapa
  proyectar: (lon: number, lat: number) => Punto; // lon/lat -> píxel de mapa
  /** Corrección vertical (1 = ninguna): devuelve a los países su forma real al acercarse */
  estirar: (lat: number, zoom: number) => number;
  /** true: fondo por teselas en alta calidad (public/mapa); `src` no se usa */
  teselas?: boolean;
};

/** Proyección del canal: la misma que /mapa/projection.json (tipo Miller, a=0.6), lienzo lógico 2560x1440 */
const P = {kx: 7.268, x0: 1252.4, ky: 8.046, y0: 815.5, a: 0.6};
const Q = Math.PI / 180;
const proyectar = (lon: number, lat: number): Punto => [
  P.x0 + P.kx * (lon < -172.32 ? lon + 360 : lon),
  P.y0 - (P.ky / P.a / Q) * Math.log(Math.tan(Math.PI / 4 + (P.a * lat * Q) / 2)),
];
const estirar = (lat: number, zoom: number) => {
  const real = (P.kx * Math.cos(P.a * lat * Q)) / (P.ky * Math.cos(lat * Q));
  const t = Math.min(1, Math.max(0, (zoom - 1.5) / 3.5));
  return 1 + t * t * (3 - 2 * t) * (real - 1);
};
const provisional: MapaFuente = {src: 'provisional.png', ancho: 2560, alto: 1440, proyectar, estirar};

/** Mapa en alta calidad de la plantilla del canal */
const hd: MapaFuente = {...provisional, src: 'hd', teselas: true};

export const MAPAS = {hd, provisional} satisfies Record<string, MapaFuente>;
export type MapaId = keyof typeof MAPAS;
export const MAPA_POR_DEFECTO: MapaId = 'hd';
export const obtenerMapa = (id: MapaId): MapaFuente => MAPAS[id];
