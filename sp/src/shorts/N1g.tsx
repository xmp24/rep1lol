// N1 general: «What if X disappeared tomorrow?» / «¿Y si X desapareciera mañana?». Todo sale de plan/n1.py -> N1_<k>_cfg.json. India usa N1.tsx.
import React from 'react';
import {Img, staticFile, useCurrentFrame} from 'remotion';
import {RBN} from './banderas_n';
import {Bocadillo, Chof, Dato, Remolino} from './piezasN';
import {BANDERAS, Ico} from './Ico';
import {Ambiente, gagSvg} from './movs';
import {back, C, Cam, camara, camino, cl, Confeti, enMapa, FPS, Golpe, Marco, mez, O, OpB, orden, Pide, Plano, pos, proy, pulso, RB, rnd, Seg, suave, suave5, Svg, tiempos, Titulo, vis, Ballena, Barco} from './kit';
Object.entries(BANDERAS).forEach(([k, f]) => {if (!(RB as any)[k]) (RB as any)[k] = f;});
export const desapareceG = (SN: string, F: any, S: any, D: any, P: any, GEO: any) => {
  const T = tiempos(SN, S, D, P), {L} = T, a = (i: string) => L(i).t0, z = (i: string) => L(i).t1;
  const M = {id: SN, C: GEO.C, rect: GEO.rect, E: GEO.E}, G = pos(M), g = (p: number[]) => {const q = G(p[0], p[1]); return [q.X, q.Y];}, DD = camino(GEO.es);
  const [bx0, by0, bx1, by1] = GEO.caja, cx = (bx0 + bx1) / 2, cy = (by0 + by1) / 2, bw = bx1 - bx0, bh = by1 - by0, LADO = (GEO.rect[1] - GEO.rect[0]) * GEO.E, RING: number[][] = [...GEO.es].sort((p: any, q: any) => q.length - p.length)[0];
  const T0 = z('l1') - 0.12, HU = F.modo === 'hunde' ? 0.6 : 0.8, TV = a(F.vuelve) + 0.12, FIN = T.FIN, casa = F.bola ? g(F.bola) : [cx, cy], V: Record<string, number[]> = Object.fromEntries(Object.entries(F.vecinos).map(([k, p]) => [k, g(p as number[])]));
  const Zb = Math.min(880 / Math.max(bw, bh * 0.8), 1.5) * (F.zoom ?? 1), iw = Zb < 0.92 ? 12 : 24;
  const esc = F.esc.map((e: any, i: number) => {const v = e.id ? V[e.id] : [cx, cy], L0 = Math.hypot(cx - v[0], cy - v[1]) || 1, q = e.mar ? g(e.mar) : e.id ? [v[0] + ((cx - v[0]) / L0) * 185, v[1] + ((cy - v[1]) / L0) * 185 + 25] : [cx, cy]; return {...e, i, t0: a(e.l), t1: z(e.l), v, m: q};});
  const ini = (t: number): Cam => C(cx + 14 * Math.sin(t * 0.9), cy + 24 - t * 5, Zb + 0.03 * t, iw, 1.5 * Math.sin(t * 0.7));
  const segs: Seg[] = [{a: T0 - 0.25, d: 0.7, f: (d) => C(cx, cy, Zb * 1.1 - d * 0.04, iw + 2, -3 + d * 1.6)},
    ...esc.map((e: any, i: number) => ({a: e.t0 - 0.24, d: 0.62, dip: 0.12, f: (d: number) => e.id ? C(mez(e.v[0], e.m[0], 0.45) + (i % 2 ? -1 : 1) * d * 7, mez(e.v[1], e.m[1], 0.45) + 10, 2.0 + d * 0.07, 34, (i % 2 ? 3 : -3) + (i % 2 ? -1 : 1) * d * 1.3) : C(cx + (i % 2 ? -10 : 10), cy + 40 - d * 7, Zb * 1.12 + d * 0.035, iw + 3, (i % 2 ? 2 : -2) + d * 0.8)})),
    {a: a(F.vuelve) - 0.18, d: 0.6, f: (d) => C(cx, cy + 36, Zb * 1.04 + d * 0.03, iw + 2, -2 + d)}];
  const cam = camara(ini, segs, FIN), OL = Array.from({length: 26}, (_, k) => [bx0 + (0.12 + 0.76 * rnd(k)) * bw, by0 + (0.12 + 0.76 * rnd(k + 40)) * bh]), NB = Object.keys(V);
  const Comp: React.FC = () => {
    const t = useCurrentFrame() / FPS, c = cam(t), pr = proy(c), va = t < T0 ? 0 : t < TV ? cl((t - T0) / HU) : 1 - cl((t - TV) / 0.5), vu = t >= TV ? back((t - TV) / 0.5) : 0, hueco = t >= TV ? 1 - suave((t - TV) / 0.35) : suave((t - T0) / 0.3);
    const tiem = t < T0 ? 1 : t > FIN - 0.6 ? cl((t - FIN + 0.6) / 0.5) : 0, tx = Math.sin(t * 47) * 5 * tiem, ty = Math.cos(t * 39) * 4 * tiem;
    const h = va, md = F.modo as string, K = {x: 0, y: 0, s: 1, r: 0, o: 1}; // cómo desaparece (y vuelve) el país
    if (md === 'hunde') {K.s = 1 - suave5(h) * 0.42; K.o = 1 - suave((h - 0.45) / 0.55); K.r = h * 13;} if (md === 'globo') {K.y = -h * h * bh * 1.9; K.s = 1 - 0.3 * h; K.r = Math.sin(h * 9) * 7; K.o = 1 - suave((h - 0.8) / 0.2);} if (md === 'cohete') {K.y = -h * h * h * bh * 2.6; K.s = 1 - 0.15 * h; K.r = Math.sin(t * 60) * 1.5 * (1 - h); K.o = 1 - suave((h - 0.85) / 0.15);}
    if (md === 'encoge') {K.s = 1 - suave5(h); K.r = h * h * 420; K.o = h > 0.97 ? 0 : 1;} if (md === 'navega') {const [nx, ny] = F.rumbo ?? [1, 0.3]; K.x = nx * h * h * 1500; K.y = ny * h * h * 1500 + Math.sin(h * 14) * 12; K.r = Math.sin(h * 11) * 5; K.o = 1 - suave((h - 0.85) / 0.15);} if (md === 'gira') {K.s = 1 - 0.75 * suave5(h); K.r = h * h * 900; K.y = -Math.sin(h * Math.PI) * 120; K.o = 1 - suave((h - 0.8) / 0.2);}
    if (t >= TV && vu > 1) {K.s = vu; K.o = 1;}
    const act = esc.find((e: any) => t > e.t0 - 0.35 && t < e.t1 + 0.12), foco = act?.id ?? '', cerca = suave((c.z - 1.45) / 0.45), its: any[] = [], gm0 = act?.g?.mov, encima = gm0 === 'orbita' || gm0 === 'nube' || gm0 === 'malabar';
    if (va < 0.98) its.push(enMapa(T, t, pr, c.z, F.k, casa[0] + tx + K.x, casa[1] + ty + K.y, 118 * (md === 'hunde' || md === 'encoge' || md === 'gira' ? 1 - suave(va / 0.75) : K.s) * (t > TV ? back((t - TV - 0.05) / 0.4) : 1), t > TV && t < FIN - 0.45 ? 'risa' : 'miedo', {agita: t < T0, manos: 0.95, rot: t < T0 ? Math.sin(t * 17) * 7 : va > 0 ? K.r * (md === 'encoge' || md === 'gira' ? 1 : 0.8) : undefined, sudor: t < TV || t > FIN - 0.45 ? 1 : 0, h: t > TV ? Math.max(0, Math.sin(cl((t - TV) / 0.65) * Math.PI)) * 120 : 0, delante: (R) => t > TV + 0.2 && t < FIN - 0.45 && <Ico n={F.trae} x={-R * 1.2} y={-R * 0.35} s={R * 1.05} rot={Math.sin(t * 5) * 9} />}));
    NB.forEach((k, i) => {const p = V[k], e = foco === k ? act : null, d = e ? t - e.t0 : 0, susto = pulso(t, T0 + 0.1 + i * 0.07, 0.45), r = (e ? 76 : mez(58, 44, cerca)) * (F.tam?.[k] ?? 1), gm = e?.g?.mov;
      const o: OpB = {mirar: e ? cl((e.m[0] - p[0]) / 60, -1, 1) : cl((cx - p[0]) / 300, -1, 1), h: susto * 55, agita: susto > 0, agua: F.flota?.includes(k)};
      if (e) {if (['malabar', 'globo'].includes(gm)) o.manos = 1; if (['pasa', 'llueve'].includes(gm)) o.mirar = Math.sin(t * 2.2); if (gm === 'orbita') o.rot = Math.sin(t * 5) * 11; if (gm === 'lanza') o.rot = -16 + 32 * Math.max(0, Math.sin(d * 8.7)); if (gm === 'salta') o.h = Math.abs(Math.sin(t * 7)) * 34; if (gm === 'chispas') o.rot = Math.sin(t * 40) * 3; if (gm === 'fila') o.rot = Math.sin(t * 2.4) * 8;
        o.delante = (R) => <>{e.g?.acc && <Ico n={e.g.acc} x={R * 1.2} y={-R * 0.32} s={R * back((d + 0.1) / 0.25)} rot={Math.sin(t * 4.5) * 12} />}{e.g?.gorro && <Ico n={e.g.gorro} x={R * 0.05} y={-R * 1.12} s={R * 1.15 * back((d + 0.1) / 0.25)} rot={Math.sin(t * 3) * 6} />}</>;}
      its.push(enMapa(T, t, pr, c.z, k, p[0], p[1], r, t > TV + 0.3 ? (i % 2 ? 'feliz' : 'enfado') : t > T0 ? (i % 3 === 0 ? 'miedo' : i % 3 === 1 ? 'nervioso' : 'duda') : i % 2 ? 'duda' : 'neutral', o));});
    let gag: React.ReactNode[] = []; if (act?.g) {const v = pr(act.v[0], act.v[1]), e = act.id ? v.e / 2.05 : 1.12, m = act.id ? pr(act.m[0], act.m[1]) : {x: 540, y: 960}; gag = gagSvg(act.g, t - act.t0, act.t1 - act.t0, t, m, v, e, (u) => {const q = u * RING.length, i = Math.floor(q) % RING.length, j = (i + 1) % RING.length, f = q - Math.floor(q); return pr(mez(RING[i][0], RING[j][0], f), mez(RING[i][1], RING[j][1], f));});}
    const zumb = t > T0 + 0.25 && t < T0 + 1.8, pc = pr(cx, cy), fuego = md === 'cohete' && ((t > T0 - 0.35 && t < T0 + HU) || (t > TV && t < TV + 0.45));
    return <Marco T={T} t={t} fondo="#2c6892" golpes={[[T0 + 0.28, 18], [TV + 0.3, 13], ...esc.filter((e: any) => ['rompe', 'crece'].includes(e.g?.mov)).map((e: any): [number, number] => [e.t0 + (e.t1 - e.t0) * 0.42, 9])]} destellos={[T0 + 0.1]} encima={<>
      <Titulo T={T} t={t} hasta={T0 + 0.75} tam={84} top={84}>{F.tit[0]}<br /><span style={{fontSize: Math.min(168, 1580 / F.nom.length), color: '#ffd84a'}}>{F.nom}</span>{F.tit.slice(1).map((x: string) => <React.Fragment key={x}><br />{x}</React.Fragment>)}</Titulo>
      <Golpe t={t} a={T0 + 0.28} x={pc.x} y={pc.y} txt={F.pum} tam={190} ty={1090} /><Confeti t={t} a={TV + 0.15} y={1050} />
      <Dato v={vis(t, a('l2') + 0.1, z('l2') + 0.05, 0.25, 0.2)} k={F.k} n={F.dato2.n} pie={F.dato2.pie} />
      {esc.map((e: any) => e.n && <Dato key={e.l} v={vis(t, e.t0 - 0.05, e.t1 + 0.02, 0.22, 0.14)} k={e.id ?? F.k} n={e.n} pie={e.pie} sello={e.sello} sv={e.sello ? cl((t - e.t0 - (e.t1 - e.t0) * 0.6) / 0.16) : 0} />)}
      <Pide T={T} t={t} a={a(F.fin) + 0.1} top={230}>{F.pide} 👇</Pide></>}>
      <Plano c={c}><Img src={staticFile(`shorts/${SN}/region.jpg`)} style={{position: 'absolute', left: 0, top: 0, width: LADO, height: LADO, maxWidth: 'none'}} />
        <Img src={staticFile(`shorts/${SN}/sin.jpg`)} style={{position: 'absolute', left: GEO.sin[0], top: GEO.sin[1], width: GEO.sin[2] - GEO.sin[0], height: GEO.sin[3] - GEO.sin[1], maxWidth: 'none', opacity: hueco}} />
        <svg width={LADO} height={LADO} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}><defs><clipPath id="pais"><path d={DD} /></clipPath></defs>
          {hueco > 0.02 && <><path d={DD} fill="none" stroke="#fff" strokeWidth={5 + 2 * Math.sin(t * 4)} strokeDasharray="16 12" strokeDashoffset={-t * 26} opacity={0.75 * hueco} />{OL.map(([x, y], k) => {const q = Math.sin(t * 2.2 + k) * 12; return <path key={k} d={`M${x + q - 20},${y} q10,-10 20,0 t20,0`} fill="none" stroke="#dff4ff" strokeWidth={4} strokeLinecap="round" opacity={hueco * (0.4 + 0.3 * Math.sin(t * 3 + k * 2))} />;})}<Remolino x={cx} y={cy} r={Math.min(bw, bh) * 0.36} t={t} v={hueco * (1 - suave((t - T0 - 2.4) / 0.6))} /></>}
          {(F.mar ?? []).map((q: number[], k: number) => {const [x, y] = g(q); return k % 2 ? <g key={k} transform={`translate(${x} ${y}) scale(.6)`}><Ballena t={t} x={0} y={0} /></g> : <g key={k} transform={`translate(${x + (k ? -5 : 5) * t} ${y}) scale(.55)`}><Barco t={t + k} x={0} y={0} /></g>;})}
          {K.o > 0.01 && K.s > 0.01 && (t < TV || vu > 0) && <g opacity={K.o} transform={`translate(${cx + tx + K.x} ${cy + ty + K.y}) rotate(${va > 0 && va < 1 ? K.r : Math.sin(t * 31) * 1.2 * tiem}) scale(${K.s}) translate(${-cx} ${-cy})`} strokeLinejoin="round"><path d={DD} fill="#1a1208" opacity={0.35 * (1 - va)} transform="translate(12 20)" /><path d={DD} fill="#5a3a1c" stroke={O} strokeWidth={9} transform="translate(3 11)" /><path d={DD} fill={F.fondoB ?? '#fff'} /><g clipPath="url(#pais)"><g transform={`translate(${cx} ${cy}) scale(${bw / 200} ${bh / 200})`}>{RBN(F.k)(100)}</g></g><path d={DD} fill="none" stroke={O} strokeWidth={6} /><path d={DD} fill="none" stroke="#fff" strokeWidth={2.5} />
            {md === 'globo' && [-0.28, 0, 0.28].map((q, k) => <g key={k}><path d={`M${cx + q * bw},${cy}L${cx + q * bw * 1.25},${cy - bh * 0.5}`} stroke={O} strokeWidth={6} opacity={cl((t - T0 + 0.7) / 0.3) * (t < T0 + HU ? 1 : 0)} /><Ico n="balloon" x={cx + q * bw * 1.3} y={cy - bh * 0.62} s={210 * back((t - T0 + 0.75 - k * 0.1) / 0.3) * (t < T0 + HU ? 1 : 0)} rot={Math.sin(t * 5 + k) * 9} /></g>)}
            {fuego && [-0.25, 0, 0.25].map((q, k) => <Ico key={k} n="fire" x={cx + q * bw} y={by1 + 40 + Math.sin(t * 40 + k) * 12} s={210 + 50 * Math.sin(t * 33 + k * 2)} rot={180} />)}{md === 'navega' && t > T0 - 0.6 && t < T0 + HU && <Ico n="sailboat" x={cx} y={by0 + bh * 0.2} s={280 * back((t - T0 + 0.6) / 0.3)} rot={Math.sin(t * 6) * 8} />}</g>}
        </svg></Plano>
      <Ambiente a={act?.g?.amb} v={act ? vis(t, act.t0 - 0.05, act.t1 - 0.02, 0.18, 0.12) : 0} t={t} x={act ? pr(act.v[0], act.v[1]).x : 540} y={act ? pr(act.v[0], act.v[1]).y : 900} />
      <Svg>{encima ? null : gag}<Chof x={pc.x} y={pc.y} d={(t - T0 - 0.2) * 0.8} e={2.3} /><Chof x={pc.x} y={pc.y} d={(t - TV) * 0.8} e={2.3} /></Svg>
      {orden(its)}{encima ? <Svg>{gag}</Svg> : null}
      {zumb && Object.entries(F.gritos).map(([k, txt], i) => {const p = pr(V[k][0], V[k][1]); return <Bocadillo key={k} x={p.x} y={p.y - 124 * p.e} v={vis(t, T0 + 0.35 + i * 0.09, T0 + 1.7, 0.16, 0.12)} txt={txt as string} t={t} lado={p.x > 540 ? -1 : 1} grito={i % 2 === 0} tam={48} />;})}
      {t > TV + 0.55 && t < a(F.fin) - 0.1 && NB.slice(0, F.vuelta.length).map((k, i) => {const p = pr(V[k][0], V[k][1]); return <Bocadillo key={k} x={p.x} y={p.y - 124 * p.e} v={vis(t, TV + 0.6 + i * 0.1, a(F.fin) - 0.25, 0.16, 0.12)} txt={F.vuelta[i]} t={t} lado={p.x > 540 ? -1 : 1} tam={46} />;})}
    </Marco>;
  };
  return {Comp, DUR: T.DUR};
};
