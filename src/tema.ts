import {Easing} from 'remotion';

/** ÚNICO sitio donde se tocan colores, letras, curvas y grosores del canal. Medidas en píxeles de 2560x1440. */
export const TEMA = {
  color: {
    tinta: '#050B1C',        // fondo de placas y oscurecidos
    placa: 'rgba(5,11,28,0.90)',
    papel: '#F6F2E9',        // texto principal
    niebla: '#B9C3D9',       // texto secundario
    linea: 'rgba(246,242,233,0.22)',
    acento: '#FFC93C',       // EL color del canal: trazos, foco, dato
    oceano: '#020B22',
    noche: '#040A1E',
    luz: '#FFD98A',
  },
  /** Series de datos: validadas para daltonismo sobre fondo oscuro. Usar en este orden. */
  serie: ['#C98F00', '#1E96C8', '#E5533D'],
  /** Escala secuencial de un solo tono (poco -> mucho) para mapas coropléticos */
  escala: ['#1D3557', '#26598C', '#2F83BC', '#5DB1DC', '#A9DDF3'],
  letra: {
    titular: '"Archivo Doc", Arial, sans-serif',
    cita: '"Source Serif Doc", Georgia, serif',
  },
  /** Nada por debajo de 44 px: en un móvil en horizontal equivale a unos 15 px */
  tam: {fuente: 44, etiqueta: 54, cuerpo: 60, subtitulo: 76, dato: 96, titulo: 190, cifra: 330},
  trazo: {fino: 3, medio: 6, grueso: 8},
  margen: {x: 140, y: 110},
  radio: 6,
  curva: {
    /** entra rápido y posa sin rebote: textos, placas, barras */
    entrar: Easing.bezier(0.16, 1, 0.3, 1),
    /** acelera al irse */
    salir: Easing.bezier(0.5, 0, 0.85, 0.3),
    /** vuelos de cámara y trazos: arranque y frenada largos */
    vuelo: Easing.bezier(0.55, 0.02, 0.2, 1),
    /** crecimiento de territorios y contadores */
    crecer: Easing.bezier(0.33, 0, 0.15, 1),
  },
  sombraTexto: '0 3px 14px rgba(2,6,18,0.85), 0 0 3px rgba(2,6,18,0.9)',
} as const;

export const LIENZO = {ancho: 2560, alto: 1440, fps: 60};
