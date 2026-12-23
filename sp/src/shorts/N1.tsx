// N1 «What if X disappeared tomorrow?» — todo sale de n1_<k>_cfg.json + geo + guion. Para otro país no se toca este archivo.
import React from 'react';
import {Img, staticFile, useCurrentFrame} from 'remotion';
import {Avion} from './util6';
import {RBN} from './banderas_n';
import {Arrocero, Bate, Bocadillo, Caja, Chof, Cisterna, Dato, Maleta, Monte, Remolino, Taza, Torre, Vela} from './piezasN';
import {back, C, Cam, camara, camino, cl, Confeti, ease, enMapa, FPS, Golpe, letra, Marco, mez, O, OpB, orden, Pide, Plano, pos, proy, pulso, rnd, Seg, suave, suave5, Svg, tiempos, Titulo, vis, Ballena, Barco} from './kit';
export const desaparece = (SN: string, F: any, S: any, D: any, P: any, GEO: any) => {
  const T = tiempos(SN, S, D, P), {L} = T, a = (i: string) => L(i).t0, z = (i: string) => L(i).t1;
  const M = {id: SN, C: GEO.C, rect: GEO.rect, E: GEO.E}, G = pos(M), g = (p: number[]) => {const q = G(p[0], p[1]); return [q.X, q.Y];}, DD = camino(GEO.es);
  const [bx0, by0, bx1, by1] = GEO.caja, cx = (bx0 + bx1) / 2, cy = (by0 + by1) / 2, bw = bx1 - bx0, bh = by1 - by0, LADO = (GEO.rect[1] - GEO.rect[0]) * GEO.E;
  const T0 = z('l1') - 0.12, HU = 0.6, TV = a(F.vuelve) + 0.12, FIN = T.FIN, casa = g(F.bola), V: Record<string, number[]> = Object.fromEntries(Object.entries(F.vecinos).map(([k, p]) => [k, g(p as number[])]));
  const esc = F.esc.map((e: any) => ({...e, t0: a(e.l), t1: z(e.l), m: g(e.mar), v: V[e.id]})), X = F.export, H = F.hecho, MO = F.monte, mo = g(MO.p);
  const Z0 = F.zoom, ini = (t: number): Cam => C(cx + 14 * Math.sin(t * 0.9), cy + 10 - t * 5, Z0 + 0.03 * t, 24, 1.5 * Math.sin(t * 0.7));
  const segs: Seg[] = [{a: T0 - 0.25, d: 0.7, f: (d) => C(cx, cy - 10, Z0 * 1.13 - d * 0.045, 27, -3 + d * 1.6)},
    ...esc.map((e: any, i: number) => ({a: e.t0 - 0.24, d: 0.62, dip: 0.13, f: (d: number) => C(mez(e.v[0], e.m[0], 0.42) + (i % 2 ? -1 : 1) * d * 7, mez(e.v[1], e.m[1], 0.42), 2.06 + d * 0.07, 36, (i % 2 ? 3 : -3) + (i % 2 ? -1 : 1) * d * 1.3)})),
    {a: a(X.l) - 0.24, d: 0.7, dip: 0.1, f: (d) => C(cx, cy + 5 - d * 6, Z0 * 1.2 + d * 0.03, 28, 2 - d * 1.5)}, {a: a(H.l) - 0.2, d: 0.7, f: (d) => C(cx + 20, by0 + bh * 0.34 - d * 9, Z0 * 1.28 + d * 0.05, 32, -2 + d)},
    {a: a(MO.l) - 0.24, d: 0.6, dip: 0.12, f: (d) => C(mo[0] - 6, mo[1] + 22, 2.25 + d * 0.1, 38, 3 - d * 2)}, {a: a(F.vuelve) - 0.18, d: 0.6, f: (d) => C(cx, cy, Z0 * 1.12 + d * 0.035, 27, -2 + d)}];
  const cam = camara(ini, segs, FIN), OL = Array.from({length: 26}, (_, k) => [F.mares[0] + rnd(k) * (F.mares[1] - F.mares[0]), F.mares[2] + rnd(k + 40) * (F.mares[3] - F.mares[2])]).map(g);
  const Comp: React.FC = () => {
    const t = useCurrentFrame() / FPS, c = cam(t), pr = proy(c), h = cl((t - T0) / HU), fuera = t > T0 + HU && t < TV, vu = t >= TV ? back((t - TV) / 0.5) : 0, hueco = t >= TV ? 1 - suave((t - TV) / 0.35) : suave((t - T0) / 0.3);
    const tiem = t < T0 ? 1 : t > FIN - 0.6 ? cl((t - FIN + 0.6) / 0.5) : 0, tx = Math.sin(t * 47) * 5 * tiem, ty = Math.cos(t * 39) * 4 * tiem, HB = t >= T0 && t < TV;
    const plo = t < T0 ? 1 : t < TV ? 1 - suave5(h) * 0.42 : 0.6 + 0.4 * vu, pop = t < T0 ? 1 : t < TV ? 1 - suave((h - 0.45) / 0.55) : suave((t - TV) / 0.12), pro = t < T0 ? 0 : t < TV ? h * 13 : (1 - vu) * 10;
    const act = esc.find((e: any) => t > e.t0 - 0.35 && t < e.t1 + 0.12), foco = act?.id ?? (t > a(MO.l) - 0.3 && t < z(MO.l) + 0.2 ? MO.id : ''), cerca = suave((c.z - 1.45) / 0.45);
    const its: any[] = [];
    // el país
    if (t < T0 + 0.5) its.push(enMapa(T, t, pr, c.z, F.k, casa[0] + tx, casa[1] + ty, 118 * (1 - suave((t - T0) / 0.42)), 'miedo', {agita: true, manos: 1, rot: t < T0 ? Math.sin(t * 17) * 7 : (t - T0) * 700, sudor: 1, h: t < T0 ? 0 : Math.sin(cl((t - T0) / 0.42) * Math.PI) * 90}));
    if (t > TV) its.push(enMapa(T, t, pr, c.z, F.k, casa[0] + (t > FIN - 0.6 ? tx : 0), casa[1], mez(118, 118, 1) * back((t - TV - 0.08) / 0.4), t > FIN - 0.45 ? 'miedo' : 'risa', {h: Math.max(0, Math.sin(cl((t - TV) / 0.65) * Math.PI)) * 150, manos: 0.9, sudor: t > FIN - 0.45 ? 1 : 0, delante: (R) => t < FIN - 0.45 && <Taza R={R} t={t} />}));
    // vecinos: cada uno con su gesto
    Object.entries(V).forEach(([k, p], i) => {const e = act?.id === k ? act : null, mi = foco === k, d = e ? t - e.t0 : 0, susto = pulso(t, T0 + 0.1 + i * 0.07, 0.45), enM = k === MO.id && t > a(MO.l) - 0.3 && t < a(F.vuelve) - 0.05, q = enM ? [mo[0] - 62, mo[1] + 26] : p, r = (mi ? 76 : mez(60, 44, cerca)) * (k === 'lk' || k === 'bt' ? 0.92 : 1);
      const base: OpB = {mirar: mi ? cl(((e ? e.m[0] : mo[0]) - q[0]) / 60, -1, 1) : cl((cx - p[0]) / 300, -1, 1), h: susto * 55, agita: susto > 0 || (mi && ['camion', 'maletas'].includes(e?.gag)) || enM};
      if (e?.gag === 'criquet') base.delante = (R) => <Bate R={R} a={-50 + 150 * Math.max(0, Math.sin(((d - 0.2) % 1.05) * 6)) } />;
      if (e?.gag === 'luces') base.delante = (R) => d > 0.45 && <Vela R={R} t={t} />;
      if (e?.gag === 'maletas') {base.h = Math.abs(Math.sin(t * 9)) * 26; base.manos = 1;} if (e?.gag === 'cajas') {base.rot = Math.sin(t * 4) * 9;} if (e?.gag === 'camion') base.rot = Math.sin(t * 13) * 6;
      if (enM) {base.rot = 13 + Math.sin(t * 21) * 3; base.manos = 1; base.sudor = 1;}
      its.push(enMapa(T, t, pr, c.z, k, q[0], q[1], r, t > TV + 0.3 ? (i % 2 ? 'feliz' : 'enfado') : t > T0 ? (i % 3 === 0 ? 'miedo' : i % 3 === 1 ? 'nervioso' : 'duda') : i % 2 ? 'duda' : 'neutral', base));});
    // gags sobre el agua
    const gag: React.ReactNode[] = [], esp = (d: number, x: number, y: number, e = 1, k = 'c') => gag.push(<Chof key={k + x + y} x={x} y={y} d={d} e={e} />);
    if (act) {const d = t - act.t0, w = vis(t, act.t0 - 0.3, act.t1 + 0.05, 0.25, 0.15), m = pr(act.m[0], act.m[1]), v = pr(act.v[0], act.v[1]), e = m.e / 2.1;
      if (act.gag === 'camion') {const u = cl((d + 0.3) / 0.75), sal = d < 0.45, x = mez(m.x - 330 * e, m.x + 20, ease(u)), y = m.y - Math.sin(u * Math.PI) * 190 * e; gag.push(<Cisterna key="k" x={x} y={sal ? y : m.y + Math.sin(t * 5) * 9} e={1.95 * e * w} rot={sal ? -28 + 40 * u : Math.sin(t * 3.2) * 11 - 6} />); gag.push(<ellipse key="s" cx={x} cy={m.y + 46 * e} rx={(170 + 14 * Math.sin(t * 5)) * e} ry={30 * e} fill="none" stroke="#fff" strokeWidth={9} opacity={sal ? 0 : 0.85} />); esp(d - 0.42, x, m.y + 20, 1.25 * e);}
      if (act.gag === 'luces') gag.push(<Torre key="t" x={m.x - 40 * e} y={m.y - 40 * e} e={2 * e * w} rot={d > 0 ? Math.sin(t * 9) * 2 : 0} t={t} roto={1} />);
      if (act.gag === 'cajas') for (let k = 0; k < 6; k++) {const q = d + 0.35 - k * 0.36; if (q < 0) continue; const u = cl(q / 0.62), x = mez(v.x - 60 * e, m.x - 60 * e + (rnd(k) - 0.35) * 260 * e, u), y = mez(v.y - 40 * e, m.y + 60 * e * rnd(k + 3), u) - Math.sin(u * Math.PI) * 230 * e; if (u < 1) gag.push(<Caja key={k} x={x} y={y} e={1.7 * e} rot={q * 420} />); else {const hu = cl((q - 0.62) / 1.1); gag.push(<Caja key={k} x={x} y={y + hu * 34 + Math.sin(t * 5 + k) * 5} e={1.7 * e * (1 - 0.25 * hu)} rot={k * 40 + Math.sin(t * 3 + k) * 9} op={1 - hu * 0.85} />); esp(q - 0.6, x, y, 0.8 * e, 'q' + k);}}
      if (act.gag === 'maletas') {[['#3f8df0', -190, 30], ['#ff9933', -30, 90], ['#2fbf5f', 130, 10], ['#a05cf0', 250, 90], ['#e4233b', -290, 110]].forEach(([col, dx, dy], k) => gag.push(<Maleta key={k} c={col as string} x={m.x + (dx as number) * e + Math.sin(t * 1.4 + k) * 12} y={m.y + (dy as number) * e + Math.sin(t * 4 + k * 1.7) * 9} e={1.6 * e * w * back((d + 0.3 - k * 0.07) / 0.3)} rot={Math.sin(t * 2.6 + k * 2) * 14} />)); const u = (d + 0.3) / 1.5, giro = suave((u - 0.35) / 0.3); if (u < 1.6) gag.push(<g key="av" transform={`translate(${m.x - 420 + (u < 0.5 ? u * 900 : 450 + (u - 0.5) * -700)} ${m.y - 330 * e - Math.sin(u * 3) * 30}) scale(${1 - 2 * giro} 1)`}><Avion x={0} y={0} e={1.6 * e} /></g>);}
      if (act.gag === 'criquet') for (let k = 0; k < 3; k++) {const q = d - 0.32 - k * 1.05; if (q < 0 || q > 1.5) continue; const u = cl(q / 0.72), x = mez(v.x + 170 * e, m.x + (150 + 60 * k) * e, u), y = mez(v.y - 170 * e, m.y + 60 * e, u) - Math.sin(u * Math.PI) * 260 * e; if (u < 1) gag.push(<g key={'b' + k}><path d={`M${x},${y}L${x - 46 * e},${y + (u < 0.5 ? 34 : -34) * e}`} stroke="#fff" strokeWidth={11} strokeLinecap="round" opacity={0.6} /><circle cx={x} cy={y} r={25 * e} fill="#c4202c" stroke={O} strokeWidth={6} /><path d={`M${x - 16 * e},${y - 12 * e}Q${x},${y} ${x - 14 * e},${y + 14 * e}`} stroke="#fff" strokeWidth={4} fill="none" strokeDasharray="5 4" /></g>); esp(q - 0.7, x, y, 0.95 * e, 'cr' + k);}}
    // exportación: N barcos y se hunden los que toca
    const xe = vis(t, a(X.l) - 0.3, z(X.l) + 0.1, 0.35, 0.2), nx = X.de[1], hund = T.W(X.l, 1);
    if (xe > 0.01) for (let k = 0; k < nx; k++) {const f = Math.floor(k / 4), n = f < 2 ? 4 : 2, col = k % 4, p = pr(cx + (col - (n - 1) / 2) * bw * 0.27 + Math.sin(t + k) * 5, cy - bh * 0.22 + f * bh * 0.2), cae = [1, 4, 6, 8].concat([3, 9, 0, 5, 2, 7]).slice(0, X.de[0]).includes(k), q = cae ? cl((t - hund - 0.12 * (k % 5)) / 0.8) : 0; gag.push(<Arrocero key={'a' + k} x={p.x} y={p.y + q * 40 + Math.sin(t * 4 + k * 2) * 6} e={1.18 * xe * back((t - a(X.l) + 0.35 - k * 0.03) / 0.3)} rot={Math.sin(t * 2.4 + k) * 5 + q * 65} op={1 - suave((q - 0.5) / 0.5)} />); if (cae) esp(t - hund - 0.12 * (k % 5) - 0.45, p.x, p.y + 20, 0.7, 'z' + k);}
    // choque geológico
    const th = a(H.l), hv = vis(t, th - 0.15, z(H.l) + 0.05, 0.25, 0.2), ch = T.W(H.l, 3), des = (1 - suave5((t - th + 0.1) / (ch - th + 0.1))) * bh * 0.55, cre = back((t - ch) / 0.45) * (t > ch ? 1 : 0);
    const mv = Math.max(hv, vis(t, a(MO.l) - 0.3, a(F.vuelve) - 0.1, 0.1, 0.25));
    const picos = MO.sierra ?? [[75.5, 34.3], [78, 32.2], [80.5, 30.6], [83, 29.4], [89.5, 28.6], [92.3, 28.6], [95, 29.2]];
    const pm = pr(mo[0], mo[1]), tr = foco === MO.id && !act ? Math.sin(t * 34) * 5 : 0;
    const zumb = t > T0 + 0.25 && t < T0 + 1.9;
    return <Marco T={T} t={t} fondo="#2c6892" golpes={[[T0 + 0.28, 22], [ch, 16], [TV + 0.3, 15], ...esc.map((e: any): [number, number] => [e.t0 + 0.42, e.gag === 'camion' ? 9 : 0])]} destellos={[T0 + 0.1]} encima={<>
      <Titulo T={T} t={t} hasta={T0 + 0.75} tam={92} top={104}>WHAT IF<br /><span style={{fontSize: F.nom.length > 9 ? 120 : 168, color: '#ffd84a'}}>{F.nom}</span><br />DISAPPEARED?</Titulo>
      <Golpe t={t} a={T0 + 0.28} x={pr(cx, cy).x} y={pr(cx, cy).y} txt="SPLASH!" tam={190} ty={1090} />
      {(() => {const v = vis(t, a('l2') + 0.1, z('l2') + 0.05, 0.25, 0.2), u = suave((t - a('l2') - 0.5) / 1.1); return <Dato v={v} n={`${((F.mundo - F.pob * u) / 1e9).toFixed(2)} billion`} pie="people left on Earth" />;})()}
      {esc.map((e: any) => <Dato key={e.l} v={vis(t, e.t0 - 0.05, e.t1 + 0.02, 0.22, 0.14)} k={e.id} n={e.n} pie={e.pie} sello={e.gag === 'maletas' ? 'CANCELLED' : undefined} sv={cl((t - T.W(e.l, 4)) / 0.16)} />)}
      <Dato v={vis(t, a(X.l), z(X.l) + 0.05, 0.22, 0.15)} k={F.k} n={X.n} pie={X.pie} /><Dato v={vis(t, th, z(H.l) + 0.05, 0.22, 0.15)} n={H.n} pie={H.pie} col="#8a5a2b" />
      <Golpe t={t} a={ch} x={pr(mo[0], mo[1]).x} y={pr(mo[0], mo[1]).y} txt="CRASH!" tam={170} ty={1120} /><Confeti t={t} a={TV + 0.15} y={1050} />
      <Pide T={T} t={t} a={a(F.fin) + 0.1} top={230}>Which country next? 👇</Pide></>}>
      <Plano c={c}><Img src={staticFile(`shorts/${SN}/region.jpg`)} style={{position: 'absolute', left: 0, top: 0, width: LADO, height: LADO, maxWidth: 'none'}} />
        <Img src={staticFile(`shorts/${SN}/sin.jpg`)} style={{position: 'absolute', left: GEO.sin[0], top: GEO.sin[1], width: GEO.sin[2] - GEO.sin[0], height: GEO.sin[3] - GEO.sin[1], maxWidth: 'none', opacity: hueco}} />
        <svg width={LADO} height={LADO} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}><defs><clipPath id="pais"><path d={DD} /></clipPath></defs>
          {hueco > 0.02 && <><path d={DD} fill="none" stroke="#fff" strokeWidth={5 + 2 * Math.sin(t * 4)} strokeDasharray="16 12" strokeDashoffset={-t * 26} opacity={0.75 * hueco} />{OL.map(([x, y], k) => {const q = Math.sin(t * 2.2 + k) * 12; return <path key={k} d={`M${x + q - 20},${y} q10,-10 20,0 t20,0`} fill="none" stroke="#dff4ff" strokeWidth={4} strokeLinecap="round" opacity={hueco * (0.4 + 0.3 * Math.sin(t * 3 + k * 2))} />;})}<Remolino x={cx - bw * 0.05} y={cy + bh * 0.05} r={bw * 0.3} t={t} v={hueco * (1 - suave((t - T0 - 2.6) / 0.6)) + hueco * suave((t - a(F.vuelve) + 0.2) / 0.3)} /></>}
          {[[64, 15], [89, 13], [72, 4]].map(([lo, la], k) => {const [x, y] = g([lo, la]); return k === 1 ? <g key={k} transform={`translate(${x} ${y}) scale(.6)`}><Ballena t={t} x={0} y={0} /></g> : <g key={k} transform={`translate(${x + (k ? -5 : 5) * t} ${y}) scale(.55)`}><Barco t={t + k} x={0} y={0} /></g>;})}
          {hv > 0.02 && <g opacity={hv * 0.8} transform={`translate(0 ${des})`}><path d={DD} fill="#c79a5e" stroke={O} strokeWidth={9} strokeLinejoin="round" /></g>}
          {pop > 0.01 && <g opacity={pop} transform={`translate(${cx + tx} ${cy + ty}) rotate(${HB ? pro : Math.sin(t * 31) * 1.2 * tiem}) scale(${plo}) translate(${-cx} ${-cy})`} strokeLinejoin="round"><path d={DD} fill="#1a1208" opacity={0.35} transform="translate(12 20)" /><path d={DD} fill="#5a3a1c" stroke={O} strokeWidth={9} transform="translate(3 11)" /><path d={DD} fill="#fff" /><g clipPath="url(#pais)"><g transform={`translate(${cx} ${cy}) scale(${bw / 200} ${bh / 200})`}>{RBN(F.k)(100)}</g>{t < T0 + 0.5 && Array.from({length: 7}, (_, k) => {const u = cl((t + 0.25) / T0 * 1.2 - k * 0.1); let x = cx + (rnd(k) - 0.5) * bw * 0.25, y = by0 + (k / 7) * bh, s = `M${x},${y}`; for (let i = 0; i < 6 * u; i++) {x += (rnd(k * 9 + i) - 0.5) * 150; y += 26 + rnd(k + i * 7) * 34; s += `L${x},${y}`;} return <path key={k} d={s} fill="none" stroke="#1b4f78" strokeWidth={9} strokeLinejoin="round" />;})}</g><path d={DD} fill="none" stroke={O} strokeWidth={6} /><path d={DD} fill="none" stroke="#fff" strokeWidth={2.5} /></g>}
        </svg></Plano>
      {mv > 0.02 && <Svg op={mv}>{picos.map((q: number[], k: number) => {const [x, y] = g(q), p = pr(x, y), s = t < a(MO.l) - 0.35 ? cre * (0.85 + 0.15 * Math.sin(k * 2)) : 1; return s > 0.01 && <Monte key={k} n={k} x={p.x} y={p.y} e={0.62 * p.e * s} />;})}<Monte n={1} x={pm.x + tr} y={pm.y} e={1.12 * pm.e * (t < a(MO.l) - 0.35 ? cre : 1)} rot={foco === MO.id && !act ? -5 + Math.sin(t * 6) * 4 : 0} />{foco === MO.id && !act && Array.from({length: 7}, (_, k) => {const u = (t * 1.3 + k / 7) % 1; return <circle key={'r' + k} cx={pm.x - 130 + k * 42 + Math.sin(k) * 20} cy={pm.y - 60 + u * 190} r={9 + 6 * rnd(k)} fill="#96867a" stroke={O} strokeWidth={4} opacity={1 - u} />;})}</Svg>}
      {(act?.gag === 'luces') && <div style={{position: 'absolute', inset: -60, background: `radial-gradient(circle at ${pr(act.v[0], act.v[1]).x + 200}px ${pr(act.v[0], act.v[1]).y - 90}px, rgba(8,12,40,.1) 90px, rgba(8,12,40,.8) 520px)`, opacity: vis(t, act.t0 - 0.02, act.t1 - 0.03, 0.05, 0.12) * (t - act.t0 < 0.45 ? (Math.sin(t * 44) > -0.1 ? 1 : 0.25) : 1)}} />}
      <Svg>{gag}<Chof x={pr(cx, cy).x} y={pr(cx, cy).y} d={(t - T0 - 0.2) * 0.8} e={2.3} /><Chof x={pr(cx, cy).x} y={pr(cx, cy).y} d={(t - TV) * 0.8} e={2.3} /></Svg>
      {orden(its)}
      {zumb && Object.entries(F.gritos).map(([k, txt], i) => {const p = pr(V[k][0], V[k][1]); return <Bocadillo key={k} x={p.x} y={p.y - 128 * p.e} v={vis(t, T0 + 0.35 + i * 0.09, T0 + 1.75, 0.16, 0.12)} txt={txt as string} t={t} lado={p.x > 540 ? -1 : 1} grito={i % 2 === 0} tam={48} />;})}
      {t > TV + 0.55 && t < a(F.fin) - 0.1 && Object.keys(V).slice(0, 4).map((k, i) => {const p = pr(V[k][0], V[k][1]); return <Bocadillo key={k} x={p.x} y={p.y - 128 * p.e} v={vis(t, TV + 0.6 + i * 0.1, a(F.fin) - 0.25, 0.16, 0.12)} txt={['SERIOUSLY?', 'PHEW!', 'MY TRADE!', 'BRO!!'][i]} t={t} lado={p.x > 540 ? -1 : 1} tam={46} />;})}
      {t > T0 + 0.5 && !fuera ? null : null}
    </Marco>;
  };
  return {Comp, DUR: T.DUR};
};
