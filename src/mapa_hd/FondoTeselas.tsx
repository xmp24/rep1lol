import React, {useEffect, useLayoutEffect, useRef, useState} from 'react';
import {cancelRender, continueRender, delayRender, staticFile} from 'remotion';
import type {Camara} from '../nucleo/camara';
import {caminoArcos, cargarDatos, Datos} from './datos';

/**
 * Fondo en alta calidad: usa las teselas y fronteras de la plantilla de mapa (public/mapa) con la cámara de este proyecto.
 * Con inclinación pinta un lienzo mayor que la pantalla para que no se vean los bordes.
 */
const cache = new Map<string, Promise<ImageBitmap>>();
const tesela = (k: string) => {
  let p = cache.get(k);
  if (p) { cache.delete(k); cache.set(k, p); return p; }
  p = fetch(staticFile(`mapa/${k}.jpg`)).then((r) => { if (!r.ok) throw new Error(`Falta public/mapa/${k}.jpg`); return r.blob(); }).then((b) => createImageBitmap(b));
  cache.set(k, p);
  while (cache.size > 80) { const [c, v] = cache.entries().next().value!; cache.delete(c); v.then((b) => b.close()).catch(() => undefined); }
  return p;
};
const rampa = (a: number, b: number, x: number) => Math.min(1, Math.max(0, (x - a) / (b - a)));

export const FondoTeselas: React.FC<{cam: Camara; ancho: number; alto: number; rios?: boolean; estadosUSA?: boolean; fronteras?: boolean}> = ({cam, ancho, alto, rios = true, estadosUSA = false, fronteras = true}) => {
  const ref = useRef<HTMLCanvasElement>(null);
  const [datos, setDatos] = useState<Datos | null>(null);
  const [espera] = useState(() => delayRender('Cargando datos del mapa HD'));
  useEffect(() => { cargarDatos().then((d) => { setDatos(d); continueRender(espera); }).catch(cancelRender); }, [espera]);
  const inc = cam.incl > 0.01, mx = inc ? Math.round(ancho * 0.3) : 0, arr = inc ? Math.round(alto * 0.75) : 0, aba = inc ? Math.round(alto * 0.12) : 0;
  const w = ancho + 2 * mx, h = alto + arr + aba;
  useLayoutEffect(() => {
    if (!datos) return;
    const mano = delayRender('Dibujando el mapa HD');
    let vivo = true;
    const v = {sx: cam.s, sy: cam.sy, tx: cam.tx + mx, ty: cam.ty + arr, cam: {lon: 0, lat: 0, zoom: cam.zoom}};
    const {tesela: T, niveles, nivel5} = datos.manifiesto;
    const nv = niveles.find((n) => n.escala >= Math.max(v.sx, v.sy) * (inc ? 0.8 : 0.95)) ?? niveles[niveles.length - 1];
    const lado = T / nv.escala, n5 = new Set(nv.n === 5 ? nivel5 : []);
    const lim = (x: number, m: number) => Math.min(m - 1, Math.max(0, Math.floor(x)));
    const i0 = lim(-v.tx / v.sx / lado, nv.cols), i1 = lim((w - v.tx) / v.sx / lado, nv.cols), j0 = lim(-v.ty / v.sy / lado, nv.filas), j1 = lim((h - v.ty) / v.sy / lado, nv.filas);
    const tareas: Promise<[ImageBitmap, number, number, boolean]>[] = [];
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const padre = nv.n === 5 && !n5.has(`${i}_${j}`); // en mar abierto no hay nivel 5
      tareas.push(tesela(padre ? `4/${i >> 1}_${j >> 1}` : `${nv.n}/${i}_${j}`).then((b) => [b, i, j, padre]));
    }
    Promise.all(tareas).then((l) => {
      const c = ref.current?.getContext('2d', {alpha: false});
      if (vivo && c) {
        // mosaico intermedio: evita costuras entre teselas al escalar
        const mos = new OffscreenCanvas((i1 - i0 + 1) * T, (j1 - j0 + 1) * T), q = mos.getContext('2d', {alpha: false})!;
        for (const [b, i, j, padre] of l) {
          const x = (i - i0) * T, y = (j - j0) * T;
          if (padre) q.drawImage(b, ((i & 1) * T) / 2, ((j & 1) * T) / 2, T / 2, T / 2, x, y, T, T); else q.drawImage(b, x, y);
        }
        c.globalAlpha = 1; c.fillStyle = '#02122f'; c.fillRect(0, 0, w, h);
        c.imageSmoothingEnabled = true; c.imageSmoothingQuality = v.sx > nv.escala * 1.02 ? 'high' : 'low';
        c.drawImage(mos, i0 * lado * v.sx + v.tx, j0 * lado * v.sy + v.ty, (mos.width / nv.escala) * v.sx, (mos.height / nv.escala) * v.sy);
        c.lineJoin = 'round'; c.lineCap = 'round';
        const z = cam.zoom;
        const linea = (capa: Datos['rios'], color: string, an: number, al: number) => { if (al <= 0) return; c.globalAlpha = al; c.strokeStyle = color; c.lineWidth = an; c.stroke(caminoArcos(capa, v, w, h)); };
        if (rios && z > 4) linea(datos.rios, '#0d2f6b', 1 + 0.8 * rampa(6, 20, z), 0.75 * rampa(4, 8, z));
        if (estadosUSA) linea(datos.estados, '#ffffff', 1.4, 0.55 * rampa(1.5, 3, z));
        if (fronteras) { const t = rampa(3.6, 4.6, z), g = 2.6; for (const [capa, a] of [[datos.ligero, 1 - t], [datos.detalle, t]] as const) { linea(capa, '#00060f', g + 3.4, 0.3 * a); linea(capa, '#ffffff', g * (0.72 + 0.28 * rampa(1, 3, z)), 0.95 * a); } }
        c.globalAlpha = 1;
      }
      continueRender(mano);
    }).catch(cancelRender);
    return () => { vivo = false; continueRender(mano); };
  }, [datos, cam.s, cam.sy, cam.tx, cam.ty, w, h, rios, estadosUSA, fronteras]);
  return <canvas ref={ref} width={w} height={h} style={{position: 'absolute', left: -mx, top: -arr, width: w, height: h, maxWidth: 'none'}} />;
};
