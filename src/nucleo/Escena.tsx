import React, {createContext, useContext, useMemo} from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {LIENZO, TEMA} from '../tema';
import {aPantalla, aSuelo, Camara, camaraEn, Clave, PERSPECTIVA} from './camara';
import {MapaFuente, MapaId, MAPA_POR_DEFECTO, obtenerMapa, Punto} from './mapas';
import {FondoTeselas} from '../mapa_hd/FondoTeselas';
import {cargarFuentes} from '../fuentes';

cargarFuentes();
type Ctx = {
  mapa: MapaFuente; cam: Camara;
  /** lon/lat -> plano del suelo (para dibujar en `suelo`) */
  suelo: (lon: number, lat: number) => Punto;
  /** lon/lat -> pantalla final (para textos y placas) */
  pantalla: (lon: number, lat: number) => {x: number; y: number; escala: number};
};
const Contexto = createContext<Ctx | null>(null);
export const useEscena = () => {
  const c = useContext(Contexto);
  if (!c) throw new Error('Este componente debe ir dentro de <Escena>');
  return c;
};

/** Fondo de mapa colocado según una cámara. Se reutiliza en la cara superior de la extrusión. */
export const ImagenMapa: React.FC<{mapa: MapaFuente; cam: Camara}> = ({mapa, cam}) => mapa.teselas
  ? <FondoTeselas cam={cam} ancho={LIENZO.ancho} alto={LIENZO.alto} />
  : <Img src={staticFile(mapa.src)} style={{position: 'absolute', left: 0, top: 0, transformOrigin: '0 0', maxWidth: 'none', width: mapa.ancho, height: mapa.alto, transform: `matrix(${cam.s},0,0,${cam.sy},${cam.tx},${cam.ty})`}} />;

export type EscenaProps = {
  mapa?: MapaId;
  /** claves de cámara; con una sola la cámara solo deriva */
  camara: Clave[];
  /** 0 = sin deriva, 1 = normal */
  deriva?: number;
  /** elementos SVG pegados al terreno (se inclinan con él) */
  suelo?: React.ReactNode;
  /** elementos HTML sobre la pantalla: textos, placas, ambiente */
  children?: React.ReactNode;
};
/** Contenedor de todo: pinta el mapa con su cámara y da a los hijos las funciones de proyección. */
export const Escena: React.FC<EscenaProps> = ({mapa = MAPA_POR_DEFECTO, camara, deriva = 1, suelo, children}) => {
  const frame = useCurrentFrame();
  const m = obtenerMapa(mapa);
  const cam = camaraEn(m, camara, frame, deriva);
  const ctx = useMemo<Ctx>(() => ({
    mapa: m, cam,
    suelo: (lon, lat) => aSuelo(cam, m.proyectar(lon, lat)),
    pantalla: (lon, lat) => aPantalla(cam, m.proyectar(lon, lat)),
  }), [m, frame, camara]);
  const inclinada = cam.incl > 0.01;
  return (
    <Contexto.Provider value={ctx}>
      <AbsoluteFill style={{backgroundColor: TEMA.color.oceano, overflow: 'hidden', perspective: inclinada ? PERSPECTIVA : undefined, perspectiveOrigin: '50% 50%'}}>
        <div style={{position: 'absolute', inset: 0, transform: inclinada ? `rotateX(${cam.incl}deg) rotateZ(${cam.giro}deg)` : undefined}}>
          <ImagenMapa mapa={m} cam={cam} />
          <svg width={LIENZO.ancho} height={LIENZO.alto} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>{suelo}</svg>
        </div>
        {inclinada && <AbsoluteFill style={{background: `linear-gradient(180deg, ${TEMA.color.oceano} 0%, rgba(2,11,34,0) 34%)`, opacity: Math.min(1, cam.incl / 28)}} />}
        {children}
      </AbsoluteFill>
    </Contexto.Provider>
  );
};
