// node fondos_src/a.mjs DIR nombre [nombre...]
import { createCanvas } from '@napi-rs/canvas';
import fs from 'fs';
import * as A from './kit_a.mjs';
const { K, W, H, TAU, rect, rr, eli, arco, suave, bulto, camara, mez, osc, cla, al } = A;
const E = {};
const franja = (k, x, y, w, h, c) => k.f(rect(x, y, w, h), c, { lw: 0 });
// reflejos en suelo pulido
const reflejo = (k, x, y, w, h, col, a = .3) => { k.velo([[x - w / 2, y], [x + w / 2, y], [x + w * .44, y + h], [x - w * .44, y + h]], col, a, 'source-over', 0); for (let i = 0; i < 4; i++) k.f(eli(x + k.R(-.3, .3) * w, y + h * (.2 + i * .2), w * k.R(.14, .28), 4), `rgba(255,255,255,.16)`, { lw: 0 }); };

// =================================================================== MUSEO
E.museum = k => {
  const vx = 1280, vy = 600, cm = camara(vx, vy), P = cm.p, Fl = 640, Ce = -840, B = 2.1, Xw = 1700, uB = (B - 1) * 1500, c1 = '#eadfc9', rojo = '#8f3b3f';
  k.f(rect(-20, -20, W + 40, H + 40), '#d9ccb4', { lw: 0 });
  // techo artesonado con claraboya
  k.con((x, u) => P(x, Ce, 1 + u / 1500), () => {
    k.f(rect(-Xw, -300, Xw * 2, uB + 300), '#d8c7a8', { lw: 0 });
    for (let u = -200; u < uB; u += 310) for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const x = s > 0 ? 760 + i * 310 : -760 - 280 - i * 310; k.f(rect(x, u, 280, 280), '#c7b28e', { lw: 4 }); k.f(rect(x + 34, u + 34, 212, 212), '#a98f6b', { lw: 3 }); k.f(rect(x + 66, u + 66, 148, 148), '#c2a878', { lw: 3 }); A.flor(k, x + 140, u + 140, 52, '#e3c572', { lw: 2.5 }); }
    k.f(rect(-700, -300, 1400, uB + 180), '#f4ead2', { lw: 6 });
    k.f(rect(-640, -300, 1280, uB + 120), ['#8fd0ea', '#eefaf4'], { lw: 5 });
    for (let i = 0; i < 9; i++) k.f([[-500 + i * 130, uB - 180], [-420 + i * 130, uB - 180], [-560 + i * 130, -300], [-640 + i * 130, -300]], 'rgba(255,255,255,.3)', { lw: 0 });
    for (let x = -640; x <= 640; x += 160) k.f(rect(x - 11, -300, 22, uB + 120), '#6f7f86', { lw: 3 });
    for (let u = -250; u < uB - 180; u += 190) k.f(rect(-640, u, 1280, 20), '#6f7f86', { lw: 3 });
  });
  // pared del fondo
  const x0 = vx - Xw / B, x1 = vx + Xw / B, yt = vy + Ce / B, yb = vy + Fl / B, w = x1 - x0;
  A.pared(k, x0, yt, w, yb - yt, rojo, { grietas: 0 });
  for (let x = x0 + 24; x < x1; x += 48) for (let y = yt + 110; y < yb - 90; y += 58) { const o = ((y - yt) / 58 | 0) % 2 * 24; k.f(suave([[x + o, y - 13], [x + o + 8, y], [x + o, y + 13], [x + o - 8, y]], true, 3), 'rgba(255,205,160,.11)', { lw: 0 }); }
  // sala siguiente por el arco
  const aw = 330, ax = vx - aw / 2, ay = yt + 145, ah = yb - ay;
  k.f(arco(ax - 42, ay - 42, aw + 84, ah + 42, aw / 2 + 42), c1, { lw: 6, sp: [0, 0], man: 4 });
  for (let i = 0; i < 11; i++) { const a = Math.PI + Math.PI * (i + .5) / 11, r0 = aw / 2, r1 = aw / 2 + 42; k.l([[vx + Math.cos(a) * r0, ay + aw / 2 + Math.sin(a) * r0], [vx + Math.cos(a) * r1, ay + aw / 2 + Math.sin(a) * r1]], 2.4); }
  k.f([[vx - 24, ay + 6], [vx - 34, ay - 58], [vx + 34, ay - 58], [vx + 24, ay + 6]], cla(c1, .3), { lw: 5, s: .3 });
  k.f(arco(ax, ay, aw, ah, aw / 2), ['#f6e6bd', '#e8cf9f'], { lw: 5 });
  k.clip(arco(ax, ay, aw, ah, aw / 2), () => {
    k.f(rect(ax, yb - 70, aw, 80), '#cdb38a', { lw: 3 });
    for (let i = -3; i < 4; i++) k.l([[vx + i * 34, yb - 70], [vx + i * 62, yb]], 2, al('#5a3a2a', .5));
    A.ventana(k, vx - 46, ay + 62, 92, 190, { nx: 2, ny: 4, g: 7, col: '#8b7558', arco: 46, alf: 0 });
    for (const s of [-1, 1]) { k.g = .7; A.columna(k, vx + s * 112, yb - 42, 34, 330, '#efe0bf', { jon: 0 }); k.g = 1; }
    k.f(rect(vx - 46, yb - 104, 92, 62), '#d9c6a0', { lw: 4, s: .3 }); k.f(rect(vx - 54, yb - 112, 108, 14), '#efe2c4', { lw: 4 }); elefante(k, vx, yb - 112, 92, '#a9a49c');
    k.velo([[vx - 30, ay], [vx + 30, ay], [vx + 190, yb], [vx - 60, yb]], '#fff4c8', .5, 'screen', .05);
    franja(k, ax, ay, 16, ah, 'rgba(50,10,40,.28)');
  });
  // friso y zócalo
  A.moldura(k, x0, yt, w, 58, c1, { dent: 26 }); A.moldura(k, x0, yt + 58, w, 26, '#cf9f4a');
  for (const [a, b] of [[x0, ax - 42], [ax + aw + 42, x1]]) { k.f(rect(a, yb - 62, b - a, 62), '#5c2f33', { lw: 5 }); k.f(rect(a, yb - 68, b - a, 13), '#cf9f4a', { lw: 3.5 }); }
  // cuadros sobre las vitrinas
  A.cuadro(k, x0 + 110, yt + 128, 215, 162, 1); A.cuadro(k, x0 + 370, yt + 116, 138, 180, 2);
  A.cuadro(k, x1 - 325, yt + 128, 215, 162, 0); A.cuadro(k, x1 - 508, yt + 116, 138, 180, 3);
  // suelo de mármol
  A.suelo(k, cm, Fl, { X: 2600, u0: -500, u1: uB, tam: 330, cols: ['#f0e4d0', '#c98f80'], marmol: 4, st: '#6a4040' });
  k.con(cm.su(Fl), () => { k.f(rect(-520, 120, 1040, 1300), null, { lw: 0 }); });
  k.velo([[vx - 190, yb], [vx + 190, yb], [vx + 420, 1180], [vx - 420, 1180]], '#fff6d4', .42, 'screen', 0);
  // vitrinas del fondo
  const V = (x, w_, h, fn, seed) => { reflejo(k, x + w_ / 2, yb + 24, w_, 110, '#6b3d26', .4); k.sombraSuelo(x + w_ / 2 + 8, yb + 22, w_ * .58, 14, .35); A.vitrina(k, x, yb + 22, w_, h, { base: .27, baldas: 2, col: '#7a4629', fondo: '#31566b', fn }); k.luz(x + w_ / 2, yb - h * .6, w_ * .75, '#ffe2a0', .28); };
  V(x0 + 104, 190, 352, (q, x, y, w_, h, b) => b ? (A.anfora(q, x + 40, y, 112), A.jarron(q, x + 112, y, 82, { col: '#d9a65a', az: '#7a2f2a' })) : (A.cuenco(q, x + 38, y, 42), A.anfora(q, x + 112, y, 92, { dib: 'z' })));
  V(x0 + 304, 190, 352, (q, x, y, w_, h, b) => b ? (corona(q, x + 46, y, 66), collar(q, x + 124, y, 100)) : (joya(q, x + 30, y, 44), collar(q, x + 92, y, 88, '#4cb5a0'), joya(q, x + 144, y, 44, '#d8435a')));
  V(x1 - 494, 190, 352, (q, x, y, w_, h, b) => b ? (collar(q, x + 42, y, 100, '#d8435a'), corona(q, x + 120, y, 70)) : (joya(q, x + 30, y, 44, '#5a8fe0'), corona(q, x + 84, y, 52, 1), joya(q, x + 140, y, 44)));
  V(x1 - 294, 190, 352, (q, x, y, w_, h, b) => b ? (gato(q, x + 42, y, 106), elefante(q, x + 112, y, 62)) : (elefante(q, x + 40, y, 54, '#8fa39a'), gato(q, x + 112, y, 80, '#c9a96e')));
  // paredes laterales con hornacinas y cuadros
  for (const s of [-1, 1]) {
    k.con(cm.iz(s * Xw), () => {
      k.f(rect(-400, Ce, uB + 400, Fl - Ce), s < 0 ? ['#6d2b34', '#85363c'] : ['#7c3038', '#a5484a'], { lw: 0, man: 20 });
      A.moldura(k, -400, Ce, uB + 400, 122, c1, { dent: 54 }); A.moldura(k, -400, Ce + 122, uB + 400, 54, '#cf9f4a');
      k.f(rect(-400, Fl - 130, uB + 400, 130), '#5c2f33', { lw: 5 }); k.f(rect(-400, Fl - 142, uB + 400, 26), '#cf9f4a', { lw: 3.5 });
      A.cuadro(k, 960, -470, 420, 560, s < 0 ? 5 : 3, '#c8953a', { sp: [10, 16] });
      A.cuadro(k, 420, -480, 330, 620, s < 0 ? 2 : 1, '#c8953a', { sp: [10, 16] });
    });
    k.l([P(s * Xw, Ce, B), P(s * Xw, Fl, B)], 5);
  }
  // rayos de la claraboya
  for (const [a, b, c, d] of [[1000, 1120, 760, 420], [1210, 1300, 1230, 1010], [1400, 1500, 1830, 1600]]) k.velo([[a, 60], [b, 60], [c, yb + 130], [d, yb + 130]], '#fff3c6', .26, 'screen', .02);
  // columnas y pedestales de lejos a cerca
  for (const z of [1.86, 1.42, 1.07]) {
    for (const s of [-1, 1]) k.con(cm.fr(z), () => { const X = s * (z > 1.2 ? 1425 : 1300); k.sombraSuelo(X + 30, Fl, 190, 26, .34); k.con((x, y) => [x, y], () => A.columna(k, X, Fl, 176, Fl - Ce + (z < 1.2 ? 260 : 0), c1)); reflejo(k, X, Fl + 4, 230, 190, '#fff4dc', .4); });
    if (z === 1.86) for (const s of [-1, 1]) k.con(cm.fr(1.88), () => { const X = s * 500; k.sombraSuelo(X + 14, Fl, 150, 22, .36); reflejo(k, X, Fl, 190, 150, '#e9dcc0', .4); k.f(rect(X - 100, Fl - 34, 200, 34), osc(c1, .1), { lw: 5, s: .2 }); k.f(rect(X - 82, Fl - 210, 164, 178), c1, { lw: 5, s: .24, man: 4 }); k.f(rect(X - 52, Fl - 176, 104, 110), osc(c1, .08), { lw: 3 }); k.f(rect(X - 28, Fl - 138, 56, 30), '#cf9f4a', { lw: 3 }); k.f(rect(X - 98, Fl - 232, 196, 26), cla(c1, .2), { lw: 5, s: .2 }); s < 0 ? A.anfora(k, X, Fl - 232, 300) : gato(k, X, Fl - 232, 270); });
  }
  // cordón de terciopelo
  k.con(cm.fr(1.62), () => { const xs = [-800, -565, -330, 330, 565, 800]; for (const [a, b] of [[-800, -565], [-565, -330], [330, 565], [565, 800]]) { const p = [[a, Fl - 168], [(a + b) / 2, Fl - 92], [b, Fl - 168]]; k.l(p, 24, k.ink, 1); k.l(p, 14, '#c33a48', 1); k.c.save(); k.c.translate(0, -3); k.l(p, 4, 'rgba(255,200,190,.6)', 1); k.c.restore(); } for (const x of xs) { k.sombraSuelo(x + 6, Fl, 48, 9); k.f(suave([[x - 36, Fl], [x - 30, Fl - 12], [x + 30, Fl - 12], [x + 36, Fl]], true, 4), '#d9a53c', { lw: 4.5, s: .3 }); k.f(rect(x - 8, Fl - 180, 16, 170), '#e3b44c', { lw: 4.5, s: .4 }); k.f(eli(x, Fl - 192, 17), '#f0c65e', { lw: 4.5, s: .35 }); } });
  A.acabado(k, { vin: .46, luces: [[1280, 120, 900, '#fff0c0', .34]], calor: 'rgba(255,214,150,.16)' });
};
const gato = (k, x, y, h, c = '#4d4a58') => { const s = h / 100, p = a => suave(a.map(([u, v]) => [x + u * s, y + v * s]), true, 5); k.f(rect(x - 34 * s, y - 8 * s, 68 * s, 8 * s), osc(c, .25), { lw: 4, s: .2 }); k.l([[x + 20 * s, y - 12 * s], [x + 33 * s, y - 14 * s], [x + 31 * s, y - 34 * s]], 7 * s + 5, k.ink, 1); k.l([[x + 20 * s, y - 12 * s], [x + 33 * s, y - 14 * s], [x + 31 * s, y - 34 * s]], 7 * s, c, 1); k.f(p([[-22, -8], [-18, -40], [-13, -66], [13, -66], [20, -40], [24, -8]]), c, { lw: 4.5, s: .32, l: .1, sp: [6, 4] }); for (const q of [-1, 1]) k.f([[x + q * 5 * s, y - 84 * s], [x + q * 15 * s, y - 101 * s], [x + q * 17 * s, y - 78 * s]], c, { lw: 4 }); k.f(p([[-17, -76], [-10, -87], [10, -87], [17, -76], [9, -60], [-9, -60]]), c, { lw: 4.5, s: .3 }); k.f(p([[-14, -62], [14, -62], [17, -53], [0, -46], [-17, -53]]), '#d9a53c', { lw: 3.5 }); k.f(eli(x, y - 52 * s, 4 * s), '#3fa8a0', { lw: 2 }); for (const q of [-1, 1]) k.t(x + q * 3 * s, y - 75 * s, x + q * 13 * s, y - 75 * s, 2.6 * s, '#f0c65e', q * 6 * s); k.t(x - 4 * s, y - 40 * s, x - 5 * s, y - 10 * s, 2.5); k.t(x + 6 * s, y - 38 * s, x + 6 * s, y - 10 * s, 2.5); };
const elefante = (k, x, y, h, c = '#b9a98c') => { const s = h / 100, p = a => suave(a.map(([u, v]) => [x + u * s, y + v * s]), true, 5), o = { lw: 4.5, s: .24, sp: [6, 3] }; for (const u of [-22, 26]) k.f(rect(x + (u - 8) * s, y - 34 * s, 18 * s, 34 * s), osc(c, .25), { lw: 4 }); k.f(p([[-34, -34], [-36, -64], [-10, -84], [28, -82], [50, -62], [50, -30], [10, -26]]), c, o); for (const u of [-34, 36]) k.f(rr(x + (u - 2) * s, y - 40 * s, 19 * s, 40 * s, 5 * s), c, { lw: 4.5, s: .3 }); k.f(p([[-30, -66], [-40, -96], [-66, -92], [-74, -62], [-80, -30], [-92, -20], [-86, -10], [-70, -18], [-64, -44], [-48, -48]]), cla(c, .06), o); k.f(p([[-34, -88], [-20, -92], [-12, -72], [-20, -50], [-34, -58]]), osc(c, .12), { lw: 4 }); k.f(p([[-62, -48], [-74, -36], [-76, -42], [-66, -54]]), '#fbf3df', { lw: 3 }); k.f(eli(x - 56 * s, y - 72 * s, 3.4 * s), k.ink, { lw: 0 }); k.f(p([[-6, -86], [30, -85], [34, -56], [16, -48], [-4, -56]]), '#b8453f', { lw: 3.5 }); k.l([[x - 4 * s, y - 60 * s], [x + 15 * s, y - 53 * s], [x + 33 * s, y - 60 * s]], 5 * s, '#e9bc4c', 1); k.f(eli(x + 14 * s, y - 70 * s, 6 * s), '#e9bc4c', { lw: 2 }); };
const corona = (k, x, y, h, t) => { const s = h / 100; k.f(rr(x - 62 * s, y - 16 * s, 124 * s, 16 * s, 6 * s), '#7a2740', { lw: 3.5 }); k.f([[x - 46 * s, y - 16 * s], [x - 58 * s, y - 78 * s], [x - 27 * s, y - 50 * s], [x, y - 94 * s], [x + 27 * s, y - 50 * s], [x + 58 * s, y - 78 * s], [x + 46 * s, y - 16 * s]], '#f0bb3e', { lw: 4, s: .28, l: .08 }); k.f(rect(x - 47 * s, y - 30 * s, 94 * s, 14 * s), '#d99a2c', { lw: 3 }); for (const [u, v, c] of [[-58, -80, '#d8435a'], [0, -96, t ? '#58b0e8' : '#4cb58a'], [58, -80, '#d8435a']]) k.f(eli(x + u * s, y + v * s, 8 * s), c, { lw: 3 }); for (let i = -2; i < 3; i++) k.f(eli(x + i * 18 * s, y - 23 * s, 5 * s), i % 2 ? '#58b0e8' : '#d8435a', { lw: 1.8 }); k.t(x - 30 * s, y - 40 * s, x - 42 * s, y - 62 * s, 4 * s, '#fff3c0'); };
const collar = (k, x, y, h, g = '#58b0e8') => { const s = h / 100; k.f(suave([[x - 10 * s, y - 96 * s], [x + 10 * s, y - 96 * s], [x + 13 * s, y - 72 * s], [x + 40 * s, y - 58 * s], [x + 36 * s, y - 8 * s], [x + 22 * s, y], [x - 22 * s, y], [x - 36 * s, y - 8 * s], [x - 40 * s, y - 58 * s], [x - 13 * s, y - 72 * s]], true, 4), '#4a2434', { lw: 4, s: .25 }); for (const [r, q] of [[24, 4.2], [33, 5.4]]) for (let i = 0; i <= 12; i++) { const a = Math.PI * i / 12; k.f(eli(x + Math.cos(a) * r * s, y - 62 * s + Math.sin(a) * r * 1.15 * s, q * s), i % 3 ? '#f2c14a' : g, { lw: 1.8 }); } k.f(suave([[x, y - 26 * s], [x + 10 * s, y - 14 * s], [x, y - 2 * s], [x - 10 * s, y - 14 * s]], true, 3), g, { lw: 3 }); k.f(eli(x - 3 * s, y - 17 * s, 2.6 * s), '#fff', { lw: 0 }); };
const joya = (k, x, y, h, g = '#4cb58a') => { const s = h / 100; k.f(rr(x - 46 * s, y - 24 * s, 92 * s, 24 * s, 8 * s), '#efe3c8', { lw: 3.5, s: .2 }); k.f([[x - 26 * s, y - 88 * s], [x + 26 * s, y - 88 * s], [x + 42 * s, y - 66 * s], [x, y - 24 * s], [x - 42 * s, y - 66 * s]], g, { lw: 3.5, s: .4 }); k.l([[x - 42 * s, y - 66 * s], [x + 42 * s, y - 66 * s]], 2); k.l([[x - 26 * s, y - 88 * s], [x - 14 * s, y - 66 * s], [x, y - 24 * s], [x + 14 * s, y - 66 * s], [x + 26 * s, y - 88 * s]], 2); k.f([[x - 22 * s, y - 84 * s], [x - 4 * s, y - 84 * s], [x - 14 * s, y - 70 * s]], 'rgba(255,255,255,.8)', { lw: 0 }); };

// =================================================================== COCINA INGLESA
E.english_kitchen = k => {
  const vx = 1280, vy = 560, Fl = 948, cr = '#efdcb4', v = '#5f8a66', ma = '#7b4a2b', cm = camara(vx, vy);
  A.pared(k, 0, 0, W, Fl, cr, { grietas: 9 });
  for (const [x, y] of [[700, 250], [1555, 690], [2455, 560]]) { const p = bulto(x, y, 76, 44, 7, .25, k.r); k.clip(p, () => A.ladrillos(k, x - 90, y - 60, 180, 120, '#b9694c')); k.l([...p, p[0]], 2.6, '#7a5038'); }
  // zócalo de madera machihembrada verde claro
  k.f(rect(0, 640, W, Fl - 640), '#c9d2ad', { lw: 4 }); for (let x = 20; x < W; x += 44) k.l([[x, 652], [x, Fl]], 2, al('#4a5a3a', .55)); k.f(rect(0, 630, W, 20), '#dbe2c2', { lw: 4 });
  // suelo damero + techo de vigas
  A.suelo(k, cm, (Fl - vy) * 1.55, { X: 3000, u0: -520, u1: 825, tam: 236, cols: ['#f1e6cd', '#56725f'], marmol: 2, st: '#33261f' });
  k.velo([[300, Fl], [720, Fl], [900, 1200], [180, 1200]], '#dff0ff', .3, 'screen', .03);
  k.f([[0, 0], [W, 0], [W, 0], [2330, 96], [230, 96], [0, 0]], '#e2cfa6', { lw: 0 });
  k.f([[-20, -20], [W + 20, -20], [W + 20, 84], [-20, 84]], '#d9c499', { lw: 4 });
  for (const x of [-1500, -900, -300, 300, 900, 1500]) { const a = vx + x * .78, b = vx + x * 1.02; k.f([[b - 52, -10], [b + 52, -10], [a + 34, 92], [a - 34, 92]], ma, { lw: 5, s: .3, man: 2 }); k.f([[b - 52, -10], [b + 52, -10], [b + 50, 4], [b - 50, 4]], osc(ma, .2), { lw: 0 }); k.t(b - 20, 0, a - 12, 80, 2); k.t(b + 20, 6, a + 8, 70, 2); }
  A.tablon(k, 0, 78, W, 46, osc(ma, .12), { sp: [0, 16, .22] });
  // VENTANA al jardín lluvioso
  A.ventana(k, 268, 232, 440, 352, {
    nx: 4, ny: 3, g: 15, col: '#f0e8d4', lluvia: 90, vidrio: ['#8fa9b8', '#c9d6cf'], vista: (q, x, y, w, h) => {
      q.f(rect(x, y, w, h), ['#8ea3b6', '#cfdcd8'], { lw: 0 }); A.nube(q, x + 110, y + 90, 260, 80, '#a9b9c6', { sombra: '#8a9cae' }); A.nube(q, x + 340, y + 70, 260, 90, '#9fb0bf', { sombra: '#8293a6' });
      q.f(suave([[x - 20, y + h * .6], [x + w * .3, y + h * .45], [x + w * .7, y + h * .54], [x + w + 20, y + h * .44], [x + w + 20, y + h + 10], [x - 20, y + h + 10]]), '#86a588', { lw: 2.5 });
      q.f(rect(x + 262, y + 142, 92, 72), '#b88a72', { lw: 3 }); A.tejado(q, [x + 268, y + 96], [x + 348, y + 96], [x + 366, y + 146], [x + 250, y + 146], '#6a5a68', { fil: 3, an: 20 }); q.f(rect(x + 286, y + 166, 20, 24), '#ffe08a', { lw: 2 }); q.f(rect(x + 318, y + 166, 20, 24), '#ffe08a', { lw: 2 });
      A.arbol(q, x + 90, y + 282, 220, '#5f8d5c', { lw: 3, n: 8 }); A.arbusto(q, x + 220, y + h, 180, 86, '#5a8f58', { lw: 3, flor: ['#e88aa8', '#fff'] }); A.arbusto(q, x + 385, y + h + 6, 190, 120, '#4c7f55', { lw: 3, flor: ['#e8577a', '#f5d0dc'] }); A.arbusto(q, x + 30, y + h + 4, 150, 70, '#4c7f55', { lw: 3, flor: ['#8f7fd0', '#fff'] });
    }
  });
  A.cortina(k, 212, 204, 170, 400, '#e9a8a0', 1, '#fff6e4'); A.cortina(k, 596, 204, 170, 400, '#e9a8a0', -1, '#fff6e4');
  k.f(rr(176, 188, 626, 18, 9), '#8a5a34', { lw: 5, sp: [6, 10, .22] }); k.f(eli(176, 197, 16), '#c9943c', { lw: 4 }); k.f(eli(802, 197, 16), '#c9943c', { lw: 4 });
  { const p = []; for (let i = 0; i <= 10; i++) p.push([196 + i * 58.6, 268 + (i % 2 ? 18 : 0)]); const q = [[196, 204], [782, 204], ...suave(p.reverse(), false, 4)]; k.f(q, '#e9a8a0', { lw: 5, sp: [4, 10, .2] }); k.clip(q, () => { for (let x = 196; x < 790; x += 28) franja(k, x, 200, 13, 100, 'rgba(255,246,228,.34)'); franja(k, 190, 226, 600, 13, 'rgba(255,246,228,.34)'); franja(k, 190, 254, 600, 13, 'rgba(255,246,228,.34)'); }); for (let i = 1; i < 10; i++) k.t(196 + i * 58.6, 206, 196 + i * 58.6, 262, 2, '#7a3a3a'); }
  A.maceta(k, 320, 598, 84, { flor: ['#f0708c', '#fff'] }); A.maceta(k, 655, 598, 78, { col: '#6aa04e' });
  // MUEBLE IZQUIERDO con fregadero
  A.mostrador(k, 36, 694, 800, Fl - 694 + 6, 5, v, { tapa: '#c69058', pomo: 'd', gt: 26 });
  k.f(rr(330, 690, 300, 112, 14), '#f7f3e9', { lw: 6, s: .14, b: .18 }); k.f(rect(350, 702, 260, 12), '#cfd6d2', { lw: 3 }); k.t(360, 740, 360, 785, 4, '#fff');
  { const p = [[480, 694], [480, 612], [512, 590], [540, 616], [540, 640]]; k.l(p, 19, k.ink, 1); k.l(p, 10, '#d8a94a', 1); for (const s of [-1, 1]) { k.f(rect(480 + s * 34 - 6, 664, 12, 30), '#d8a94a', { lw: 3.5 }); k.f(rr(480 + s * 34 - 18, 652, 36, 13, 6), '#f4ecd8', { lw: 3.5 }); } }
  A.tarro(k, 86, 694, 92, { col: '#d9a050' }); A.tarro(k, 152, 694, 74, { col: '#a8402f' }); A.lata(k, 216, 694, 74, { col: '#4f7f9a' });
  k.f(rr(668, 634, 64, 62, 12), '#dfe7ea', { lw: 4.5, s: .25 }); for (const [a, r] of [[680, -.25], [700, .02], [716, .22]]) k.en(a, 640, 1, () => { k.f(rect(-4, -66, 8, 70), '#b98049', { lw: 3.5 }); k.f(eli(0, -76, 13, 19), '#b98049', { lw: 3.5 }); }, r); A.taza(k, 784, 694, 44, { fx: 1 });
  // estante con tazas colgando (entre ventana y chimenea)
  A.estante(k, 20, 300, 150, { rep: 1 }); A.llenar(k, 24, 300, 150, [[A.tarro, 52, 74], [A.lata, 50, 64]]);
  A.estante(k, 20, 470, 150, { rep: 1 }); A.libros(k, 76, 470, 96, { n: 5 }); A.taza(k, 140, 470, 38);
  // CHIMENEA con cocina de hierro
  const cx = 1180; k.f(rect(cx - 322, 120, 644, Fl - 120), 'rgba(50,20,40,.2)', { lw: 0 });
  k.f([[cx - 250, 124], [cx + 250, 124], [cx + 296, 408], [cx - 296, 408]], cla(cr, .3), { lw: 6, s: .2, a: .16, man: 8 });
  k.t(cx + 120, 190, cx + 150, 250, 2.4); k.t(cx - 170, 300, cx - 140, 330, 2.4);
  A.ladrillos(k, cx - 300, 446, 600, Fl - 446, '#a9563f', { bw: 70, bh: 29 }); k.l(rect(cx - 300, 446, 600, Fl - 446).concat([[cx - 300, 446]]), 6);
  const hue = [[cx - 226, Fl], [cx - 226, 590], ...suave([[cx - 226, 590], [cx - 120, 530], [cx, 512], [cx + 120, 530], [cx + 226, 590]], false), [cx + 226, Fl]];
  k.f(hue, ['#3a2026', '#5b3430'], { lw: 6 }); k.clip(hue, () => { A.azulejos(k, cx - 226, 500, 452, 228, 8, 4, ['#f2e9d2', '#e6dcc0'], { dib: (q, x, y, r, i, j) => { q.f(bulto(x, y, r * .62, r * .62, 4, .35, q.r), (i + j) % 2 ? '#5f86b0' : '#7fa060', { lw: 0 }); q.f(eli(x, y, r * .2), '#f3d06a', { lw: 0 }); } }); franja(k, cx - 226, 500, 452, 60, 'rgba(40,10,30,.35)'); franja(k, cx - 226, 500, 40, 460, 'rgba(40,10,30,.25)'); });
  for (let i = 0; i < 13; i++) { const t = (i - 6) / 6, x = cx + t * 226, y = 590 - 78 * (1 - t * t); k.en(x, y, 1, () => k.f(rect(-17, -40, 33, 40), i % 2 ? '#c06a4c' : '#a9563f', { lw: 3.4 }), t * .55); }
  // repisa con objetos
  k.f(rect(cx - 336, 440, 672, 20), 'rgba(40,10,30,.3)', { lw: 0 }); A.tablon(k, cx - 350, 396, 700, 48, ma, { lw: 6, sp: [0, 14, .25] }); for (const s of [-1, 1]) k.f(suave([[cx + s * 318 - 20, 444], [cx + s * 318 + 20, 444], [cx + s * 318 + 16, 486], [cx + s * 318, 520], [cx + s * 318 - 18, 490]], true, 4), osc(ma, .15), { lw: 5, s: .3 });
  A.reloj(k, cx, 396, 150); A.tetera(k, cx - 150, 396, 88, { az: '#3f6cb0' }); A.tetera(k, cx + 150, 396, 80, { fx: -1, col: '#a9cfc0', az: '#fff' }); A.plato(k, cx - 262, 394, 112); A.plato(k, cx + 256, 394, 104, { az: '#b8485a', flor: '#5f86c0' });
  for (const q of [-78, 84]) { k.f(rect(cx + q - 7, 318, 14, 60), '#fbf3dc', { lw: 3.5 }); k.f(rr(cx + q - 17, 374, 34, 22, 6), '#d8a33c', { lw: 4 }); k.t(cx + q, 318, cx + q, 308, 2.5); }
  // barra con cazos
  k.f(rr(cx - 205, 574, 410, 11, 5), '#3a2f3a', { lw: 3.5 }); for (const [i, c] of [[-165, '#c8683c'], [-105, '#d27a48'], [108, '#8c939c'], [168, '#c8683c']]) A.sarten(k, cx + i, 700 - (i % 2 ? 10 : 0), 118, { col: c });
  // cocina grande crema
  const y0 = 722; k.sombraSuelo(cx, Fl + 6, 250, 16, .4); k.f(rect(cx - 212, y0 + 20, 424, Fl - y0 - 34), '#f3e8cc', { lw: 6, s: .1, l: .03 }); k.f(rect(cx - 226, y0, 452, 26), '#4b4450', { lw: 6, l: .9, a: .1 }); k.f(rect(cx - 212, Fl - 30, 424, 32), '#3a3038', { lw: 6 });
  for (const s of [-1, 1]) k.f(rr(cx + s * 110 - 70, y0 - 12, 140, 14, 6), '#8f97a0', { lw: 4, s: .2 });
  k.f(rr(cx - 196, y0 + 34, 392, 15, 7), '#cfd4d6', { lw: 4 });
  for (const [x, y, w, h] of [[-196, 60, 184, 104], [12, 60, 184, 104]]) { k.f(rr(cx + x, y0 + y, w, h, 12), '#e9dab6', { lw: 5, s: .1 }); k.f(rr(cx + x + 14, y0 + y + 14, w - 28, h - 28, 8), '#f6edd6', { lw: 2.5 }); k.f(rr(cx + x + w / 2 - 30, y0 + y + 24, 60, 12, 6), '#b9bec4', { lw: 3.5 }); }
  k.f(rr(cx + 48, y0 + 102, 112, 46, 6), ['#ffb648', '#e8622c'], { lw: 4 }); for (let i = 0; i < 5; i++) k.f(suave([[cx + 62 + i * 20, y0 + 146], [cx + 66 + i * 20, y0 + 120 + (i % 2) * 8], [cx + 76 + i * 20, y0 + 146]], true, 3), '#ffe27a', { lw: 0 }); k.luz(cx + 104, y0 + 124, 190, '#ff9a3c', .55);
  for (let i = 0; i < 5; i++) k.f(eli(cx - 170 + i * 30, y0 + 182, 9), i % 2 ? '#c8453a' : '#3a3038', { lw: 3 });
  { const p = [[cx - 150, y0 + 40], [cx - 66, y0 + 40], [cx - 62, y0 + 126], [cx - 154, y0 + 130]]; k.f(p, '#fbf6ea', { lw: 4.5, sp: [5, 6, .2] }); franja(k, cx - 152, y0 + 102, 90, 7, '#c8453a'); franja(k, cx - 152, y0 + 114, 90, 4, '#c8453a'); k.t(cx - 120, y0 + 44, cx - 124, y0 + 120, 2); k.t(cx - 90, y0 + 46, cx - 88, y0 + 110, 2); }
  A.hervidor(k, cx - 104, y0 - 12, 116); A.olla(k, cx + 110, y0 - 12, 92, { col: '#4f7f9a' });
  for (let i = 0; i < 3; i++) k.l([[cx - 226 + i * 10, y0 - 130 - i * 6], [cx - 240 + i * 14, y0 - 165], [cx - 218 + i * 10, y0 - 196], [cx - 232 + i * 12, y0 - 232]], 7, 'rgba(255,255,255,.3)', 1);
  // APARADOR verde con porcelana
  const dx = 1590, dw = 590, dy = 176; k.f(rect(dx + 16, dy + 20, dw + 18, Fl - dy - 20), 'rgba(50,20,40,.22)', { lw: 0 });
  k.f(rect(dx, dy + 20, dw, 480), osc(v, .12), { lw: 6 }); for (let x = dx + 50; x < dx + dw; x += 50) k.l([[x, dy + 24], [x, 690]], 2, al('#1f3326', .5));
  k.f(rect(dx - 24, dy - 14, dw + 48, 40), cla(v, .08), { lw: 6, b: .3 }); { const p = []; for (let i = 0; i < 12; i++) p.push(...eli(dx + 24.5 + i * 49.2, dy + 26, 24.5, 17, Math.PI, 0, 6)); k.f([[dx, dy + 24], ...p, [dx + dw, dy + 24]], v, { lw: 4 }); }
  for (const [y, o] of [[338, 0], [486, 1], [622, 2]]) { franja(k, dx + 8, y + 16, dw - 16, 24, 'rgba(20,20,20,.25)'); k.f(rect(dx + 4, y, dw - 8, 16), cla(v, .12), { lw: 4.5 }); }
  for (let i = 0; i < 5; i++) A.plato(k, dx + 68 + i * 114, 337, 104, { az: i % 2 ? '#b8485a' : '#3f6cb0', flor: i % 2 ? '#5f86c0' : '#d9577a' });
  A.tetera(k, dx + 90, 486, 92); for (let i = 0; i < 4; i++) A.taza(k, dx + 210 + i * 74, 486, 46, { platillo: 1 }); A.jarron(k, dx + 532, 486, 102);
  A.llenar(k, dx + 20, 622, 250, [[A.tarro, 66, 88], [A.lata, 60, 78], [A.tarro, 62, 80]]); A.jarron(k, dx + 322, 622, 84, { az: '#b8485a' }); A.tetera(k, dx + 450, 622, 80, { col: '#f3d9a0', az: '#c8453a', fx: -1 }); A.taza(k, dx + 548, 622, 42);
  for (const y of [356, 504]) for (let i = 0; i < 7; i++) { const x = dx + 54 + i * 80, c = k.de(['#f6f2e8', '#a9cfc0', '#f3cfc8', '#f3d9a0']); k.l([[x, y - 2], [x + 5, y + 8], [x - 2, y + 12]], 3.5, '#c9943c'); k.en(x, y + 38, 1, () => A.taza(k, 0, 0, 28, { col: c }), .25); }
  for (const s of [dx, dx + dw - 20]) k.f(rect(s, dy + 24, 20, 490), v, { lw: 5, s: .3 });
  A.mostrador(k, dx - 14, 690, dw + 28, Fl - 684, 3, v, { tapa: '#c69058', pomo: 'd', gt: 26 });
  for (let i = 0; i < 3; i++) { const X = dx + 2 + i * 206; k.f(rect(X - 4, 722, 190, 50), v, { lw: 5 }); k.f(rect(X + 8, 732, 166, 30), cla(v, .1), { lw: 2.5 }); k.f(eli(X + 91, 747, 9), '#d8a23f', { lw: 3 }); }
  A.pan(k, dx + 90, 690, 46); k.f(eli(dx + 330, 684, 92, 12), '#f4f3ec', { lw: 4 }); bizcocho(k, dx + 330, 682, 66); A.libros(k, dx + 520, 690, 84, { n: 4 });
  // reloj de pie / puerta derecha
  const px = 2262; A.ventana(k, px + 36, 274, 198, 210, { nx: 2, ny: 2, g: 4, marco: 0, alf: 0 });
  A.tablones(k, px, 236, 268, Fl - 236, 5, '#6f8f6a', { lw: 3 }); k.l(rect(px, 236, 268, Fl - 236).concat([[px, 236]]), 6); k.f(rect(px - 22, 206, 312, 32), ma, { lw: 5 }); k.f(rect(px - 22, 236, 22, Fl - 236), ma, { lw: 5 }); k.f(rect(px + 268, 236, 22, Fl - 236), ma, { lw: 5 });
  A.ventana(k, px + 44, 286, 180, 212, { nx: 2, ny: 2, g: 12, col: '#e9e0c6', alf: 0, lluvia: 26, vidrio: ['#8ea3b6', '#c5d6c6'], vista: (q, x, y, w, h) => { A.arbusto(q, x + 50, y + h, 190, 110, '#5a8f58', { lw: 3 }); A.arbusto(q, x + 160, y + h, 140, 80, '#4c7f55', { lw: 3, flor: ['#e8577a', '#fff'] }); } });
  k.f(rect(px, 590, 268, 24), cla('#6f8f6a', .15), { lw: 5 }); k.f(rect(px + 20, 650, 228, 26), osc('#6f8f6a', .12), { lw: 4 }); k.f(rect(px + 20, 850, 228, 26), osc('#6f8f6a', .12), { lw: 4 }); k.f(eli(px + 30, 560, 12), '#d8a23f', { lw: 4, sp: [4, 6] });
  // hierbas de las vigas
  A.colgante(k, 860, 118, 150, 'lavanda'); A.colgante(k, 1500, 118, 160, 'romero'); A.colgante(k, 1556, 118, 130, 'secas'); A.colgante(k, 120, 118, 120, 'romero'); A.colgante(k, 2210, 118, 120, 'lavanda');
  // alfombra
  k.con(cm.su((Fl - vy) * 1.55), () => { const p = eli(-170, 430, 620, 260, 0, TAU, 72); k.f(p, '#b8585a', { lw: 5 }); k.l(eli(-170, 430, 540, 220, 0, TAU, 72).concat([[370, 430]]), 10, '#f0dcae'); k.l(eli(-170, 430, 440, 170, 0, TAU, 72).concat([[270, 430]]), 10, '#7fa08a'); k.f(eli(-170, 430, 330, 120, 0, TAU, 72), '#c96e66', { lw: 2.5 }); });
  // mesita de té
  { const X = 2350, Y = 1128; k.sombraSuelo(X, Y, 180, 26, .34); k.f(suave([[X - 22, Y - 190], [X + 22, Y - 190], [X + 16, Y - 110], [X + 34, Y - 60], [X - 34, Y - 60], [X - 16, Y - 110]], true, 4), ma, { lw: 5, s: .3 }); for (const s of [-1, 1]) k.f(suave([[X, Y - 76], [X + s * 60, Y - 50], [X + s * 112, Y - 4], [X + s * 88, Y + 4], [X + s * 40, Y - 30], [X, Y - 44]], true, 4), ma, { lw: 5 }); const t = [[X - 186, Y - 212], [X + 186, Y - 212]]; for (let i = 8; i >= 0; i--) t.push([X - 190 + i * 47.5, Y - 124 + (i % 2 ? 22 : 0)]); k.f([t[0], t[1], ...suave(t.slice(2), false, 4)], '#fbf4e4', { lw: 5, s: .18, a: .16 }); for (let i = 0; i < 8; i++) { k.t(X - 150 + i * 44, Y - 196, X - 154 + i * 44, Y - 124, 2); A.flor(k, X - 168 + i * 47, Y - 138, 9, '#e8798f'); } k.f(eli(X, Y - 212, 188, 30), '#fffaf0', { lw: 5 }); A.tetera(k, X - 60, Y - 212, 112); A.taza(k, X + 52, Y - 198, 48, { platillo: 1 }); A.taza(k, X + 134, Y - 212, 46, { platillo: 1 }); }
  A.acabado(k, { vin: .42, luces: [[488, 400, 620, '#dff2ff', .26], [cx, 640, 560, '#ffb85c', .3], [1880, 330, 560, '#ffe0a0', .2]], calor: 'rgba(255,205,140,.2)' });
};
const bizcocho = (k, x, y, h) => { const w = h * 1.05; k.f(rr(x - w, y - h * .42, w * 2, h * .42, 10), '#dfa24e', { lw: 4.5, s: .2 }); k.f(rect(x - w, y - h * .56, w * 2, h * .15), '#fff6e4', { lw: 3.5 }); k.f(rect(x - w * .98, y - h * .5, w * 1.96, h * .07), '#c8344a', { lw: 0 }); k.f(rr(x - w, y - h * .94, w * 2, h * .4, 10), '#e2a955', { lw: 4.5, s: .2 }); k.f(suave([[x - w, y - h * .86], [x - w * .8, y - h], [x + w * .8, y - h], [x + w, y - h * .86], [x + w * .5, y - h * .8], [x, y - h * .84], [x - w * .5, y - h * .78]], true, 4), '#fffaf0', { lw: 3.5 }); for (let i = -2; i < 3; i++) k.f(suave([[x + i * w * .32 - 9, y - h * .99], [x + i * w * .32, y - h * 1.16], [x + i * w * .32 + 9, y - h * .99]], true, 3), '#d83a48', { lw: 3 }); };

// =================================================================== CAMPO DE CRÍQUET
E.cricket_ground = k => {
  const c = k.c; k.f(rect(-20, -20, W + 40, 820), ['#2f9fe0', '#7cc9ee', '#d6f1f4'], { lw: 0 });
  k.luz(2120, 90, 620, '#fff3c0', .7); k.f(eli(2120, 90, 62), '#fffbe2', { lw: 0 });
  for (const [x, y, w, h] of [[330, 250, 620, 170], [1010, 190, 440, 110], [1660, 290, 700, 190], [2330, 330, 520, 150], [1330, 380, 420, 90], [700, 400, 360, 80]]) A.nube(k, x, y, w, h);
  // árboles detrás
  for (let i = 0; i < 22; i++) { const x = i * 125 + k.R(-20, 20); A.follaje(k, [[x, 480, 72], [x + 42, 510, 56], [x - 42, 512, 58]], k.de(['#5d9a5a', '#4f8d5c', '#6fa658']), { lw: 4, det: .5 }); }
  // focos
  const foco = (x, y, h, s) => { k.f([[x - 13 * s, y], [x + 13 * s, y], [x + 7 * s, y - h], [x - 7 * s, y - h]], '#c5d0d6', { lw: 4, s: .35 }); for (let i = 0; i < 7; i++) { const a = y - h * i / 7, b = y - h * (i + 1) / 7; k.l([[x - 10 * s, a], [x + 10 * s, b]], 2.4); } k.f(rr(x - 92 * s, y - h - 84 * s, 184 * s, 92 * s, 8), '#6b7d88', { lw: 5, s: .12, sp: [6, 6] }); for (let j = 0; j < 3; j++) for (let i = 0; i < 6; i++) k.f(eli(x - 74 * s + i * 29.6 * s, y - h - 64 * s + j * 27 * s, 11 * s), '#fffbe0', { lw: 2.6 }); };
  foco(250, 420, 290, 1); foco(2310, 420, 290, 1); foco(820, 440, 210, .7); foco(1750, 440, 210, .7);
  // gradas en curva
  const t_ = x => (x - 1280) / 1280, base = x => 628 + 62 * t_(x) ** 2, esc = x => .78 + .62 * t_(x) ** 2, m = (x, y) => [x, base(x) + y * esc(x)];
  const cols = ['#e8533f', '#f6b53a', '#3f86d0', '#f4f1e6', '#47a86a', '#e87aa0', '#8a5fc0', '#36b3b8'];
  k.con(m, () => {
    for (const [a, b] of [[-20, 960], [1600, 2580]]) {
      const w = b - a;
      k.f(rect(a, -470, w, 120), '#3b4a63', { lw: 0 });
      // voladizo
      k.f([[a, -420], [b, -420], [b, -470], [a, -470]], '#f3efe2', { lw: 5 }); for (let x = a; x < b; x += 60) k.l([[x, -470], [x, -422]], 2.2); franja(k, a, -432, w, 12, '#3f86d0');
      // grada alta
      k.f(rect(a, -420, w, 210), '#4a5670', { lw: 4 });
      for (let j = 0; j < 9; j++) { const y = -232 - j * 17; k.f(rect(a, y - 2, w, 17), j % 2 ? '#8d98aa' : '#9ca7b6', { lw: 0 }); for (let x = a + 4; x < b - 8; x += 15) { if (Math.abs((x + j * 2) % 235) < 16) { k.f(rect(x, y, 15, 15), '#d9d5c6', { lw: 0 }); continue; } const q = A.ruido(x / 120, j * .7 + a) > .44 ? k.de(cols) : '#4f7fc0'; k.f(rr(x, y, 12, 14, 5), q, { lw: 1, st: 'rgba(40,20,50,.5)' }); franja(k, x + 2, y + 1, 5, 3, 'rgba(255,255,255,.4)'); } }
      k.f([[a, -420], [b, -420], [b, -345], [a, -368]], 'rgba(25,15,60,.42)', { lw: 0 });
      for (let x = a + 40; x < b; x += 205) k.f(rect(x, -422, 11, 216), '#e9eef0', { lw: 3.5, s: .4 });
      // pasillo
      k.f(rect(a, -214, w, 42), '#e9e4d4', { lw: 5, b: .3 }); for (let x = a + 24; x < b - 50; x += 92) k.f(rect(x, -204, 62, 21), k.de(['#3f86d0', '#e8533f', '#f6b53a', '#47a86a']), { lw: 2.5 });
      // grada baja
      k.f(rect(a, -172, w, 140), '#56627c', { lw: 4 });
      for (let j = 0; j < 7; j++) { const y = -52 - j * 18; k.f(rect(a, y - 2, w, 18), j % 2 ? '#a5afbc' : '#b3bcc6', { lw: 0 }); for (let x = a + 4; x < b - 8; x += 16) { if (Math.abs((x + j * 2) % 268) < 17) { k.f(rect(x, y, 16, 16), '#efeada', { lw: 0 }); continue; } const q = A.ruido(x / 90 + 9, j * .6 + a) > .42 ? k.de(cols) : '#f0a63a'; k.f(rr(x, y, 13, 15, 5), q, { lw: 1, st: 'rgba(40,20,50,.5)' }); franja(k, x + 2, y + 1, 5, 3, 'rgba(255,255,255,.4)'); } }
      franja(k, a, -172, w, 26, 'rgba(25,15,60,.34)');
      // valla y paneles de color (sin texto)
      k.f(rect(a, -36, w, 36), '#f4efe0', { lw: 5 }); for (let x = a + 6, i = 0; x < b; x += 118, i++) { const q = cols[(i * 3) % cols.length]; k.f(rect(x, -31, 110, 27), q, { lw: 3 }); i % 2 ? k.f(eli(x + 55, -17, 9), '#fff', { lw: 0 }) : k.f([[x + 20, -5], [x + 50, -30], [x + 70, -30], [x + 40, -5]], 'rgba(255,255,255,.55)', { lw: 0 }); }
    }
  });
  // PABELLÓN victoriano
  const X = 1280, yb = 642, lad = '#b5573f', bl = '#f7f1e0'; k.f(rect(X - 372, 262, 744, yb - 262), 'rgba(40,20,60,.25)', { lw: 0 });
  A.ladrillos(k, X - 340, 300, 680, yb - 300, lad, { bw: 40, bh: 15, lw: 1.3 }); k.l(rect(X - 340, 300, 680, yb - 300).concat([[X - 340, 300]]), 6);
  A.tejado(k, [X - 250, 198], [X + 250, 198], [X + 356, 302], [X - 356, 302], '#8a4a4a', { fil: 7, an: 26 }); k.f(rect(X - 254, 188, 508, 14), bl, { lw: 4 }); for (let x = X - 240; x < X + 250; x += 24) k.f([[x, 188], [x + 7, 172], [x + 14, 188]], bl, { lw: 2.5 });
  k.f(rect(X - 360, 296, 720, 18), bl, { lw: 5 });
  for (const s of [-1, 1]) { const x = X + s * 300; A.ladrillos(k, x - 68, 250, 136, yb - 250, cla(lad, .06), { bw: 34, bh: 15, lw: 1.3 }); k.l(rect(x - 68, 250, 136, yb - 250).concat([[x - 68, 250]]), 6); k.f(rect(x - 80, 236, 160, 20), bl, { lw: 5 }); k.f([[x - 84, 238], [x - 30, 120], [x + 30, 120], [x + 84, 238]], '#8a4a4a', { lw: 6, s: .36 }); for (let i = 1; i < 6; i++) k.l([[x - 30 - i * 9, 120 + i * 20], [x + 30 + i * 9, 120 + i * 20]], 2); k.f(rect(x - 34, 106, 68, 16), bl, { lw: 4 }); k.l([[x, 106], [x, 66]], 5); k.f(eli(x, 62, 9), '#e0b04c', { lw: 3.5 }); k.f(eli(x, 190, 24), '#fdf7e4', { lw: 5 }); k.l([[x, 190], [x, 174]], 3.5); k.l([[x, 190], [x + 11, 194]], 3.5); for (let j = 0; j < 3; j++) for (const o of [-30, 30]) A.ventana(k, x + o - 15, 276 + j * 112, 30, 62, { nx: 1, ny: 2, g: 5, col: bl, arco: 15, alf: 0 }); }
  for (let j = 0; j < 3; j++) { const y = 330 + j * 100; k.f(rect(X - 226, y, 452, 74), ['#3a3448', '#6a5a62'], { lw: 4 }); for (let i = 0; i < 7; i++) { const x = X - 208 + i * 62; k.f(rect(x, y + 12, 42, 62), ['#ffe7a8', '#9fc6d4'], { lw: 3 }); k.l([[x + 21, y + 12], [x + 21, y + 74]], 2.4); } for (let i = 0; i < 8; i++) { const x = X - 226 + i * 64.5; k.f(rect(x - 5, y - 4, 10, 82), bl, { lw: 3, s: .4 }); } { const p = []; for (let i = 0; i < 7; i++) p.push(...eli(X - 226 + 32 + i * 64.5, y + 14, 27, 13, Math.PI, TAU, 6)); k.f([[X - 230, y - 4], ...p, [X + 230, y - 4]], bl, { lw: 2.8 }); } k.f(rect(X - 232, y + 66, 464, 28), bl, { lw: 4 }); for (let i = 0; i < 38; i++) k.l([[X - 226 + i * 12.2, y + 70], [X - 226 + i * 12.2, y + 92]], 2); k.f(rect(X - 236, y + 62, 472, 8), cla(bl, .4), { lw: 3.4 }); }
  // marcador vacío
  k.con((x, y) => [x, y], () => { const x = 2010, y = 268; for (const q of [30, 250]) k.f(rect(x + q, y + 130, 16, 60), '#8a949c', { lw: 4 }); k.f(rr(x, y, 296, 146, 8), '#27415a', { lw: 6, sp: [8, 8] }); k.f(rect(x + 14, y + 14, 268, 118), '#16283c', { lw: 3.5 }); for (let j = 0; j < 3; j++) for (let i = 0; i < 6; i++) k.f(rect(x + 24 + i * 43, y + 24 + j * 35, 34, 27), (i + j * 2) % 5 ? '#2d4a63' : '#f6b53a', { lw: 2 }); });
  // CAMPO
  const hor = x => 628 + 62 * t_(x) ** 2, bd = []; for (let x = -20; x <= W + 20; x += 40) bd.push([x, hor(x)]);
  const campo = [...bd, [W + 20, H + 20], [-20, H + 20]]; k.f(campo, ['#67b34a', '#55a53f', '#4b9a3a'], { lw: 0 });
  k.clip(campo, () => {
    const vy = 430, N = 14; for (let i = -N; i < N; i += 2) k.f([[1280 + i * 62, vy + 190], [1280 + (i + 1) * 62, vy + 190], [1280 + (i + 1) * 330, H + 40], [1280 + i * 330, H + 40]], 'rgba(205,240,110,.3)', { lw: 0 });
    for (const [y, h] of [[700, 26], [772, 40], [880, 66], [1050, 110]]) k.f(rect(-20, y, W + 40, h), 'rgba(20,90,40,.1)', { lw: 0 });
    k.f([...bd, ...bd.slice().reverse().map(([x, y]) => [x, y + 30 + 16 * Math.abs(t_(x))])], 'rgba(20,40,60,.3)', { lw: 0 });
    for (let i = 0; i < 520; i++) { const y = 680 + Math.pow(k.r(), 1.1) * 400, x = k.R(W), s = (y - 560) / 500; if (Math.abs(x - 1280) < (y - 560) * .5) continue; k.t(x, y, x + k.R(-5, 5) * s, y - 15 * s, 2.2 * s, k.r() < .5 ? 'rgba(30,95,40,.45)' : 'rgba(215,245,130,.5)'); }
    for (let i = 0; i < 90; i++) { const y = k.R(1100, 1430), x = k.r() < .5 ? k.R(760) : k.R(1800, W); for (let j = -1; j < 2; j++) k.t(x + j * 7, y, x + j * 13, y - 20, 2.6, 'rgba(28,90,38,.4)'); }
  });
  // cuerda de límite
  { const r = bd.map(([x, y]) => [x, y + 44 + 30 * Math.abs(t_(x))]); k.l(r.map(([x, y]) => [x + 2, y + 8]), 9, 'rgba(20,50,30,.35)'); k.l(r, 13); k.l(r, 7, '#fffdf2'); for (let i = 2; i < r.length - 1; i += 3) { const [x, y] = r[i], s = .8 + .7 * Math.abs(t_(x)); k.f([[x - 26 * s, y + 5], [x - 20 * s, y - 15 * s], [x + 20 * s, y - 15 * s], [x + 26 * s, y + 5]], cols[i % 4], { lw: 3.6, b: .35 }); } }
  // pantallas blancas
  const pant = (x, y, w, h) => { k.sombraSuelo(x + 10, y + 4, w * .58, 12, .35); for (const s of [-1, 1]) k.f(eli(x + s * w * .36, y - 8, 15), '#3a3440', { lw: 5 }); k.f(rect(x - w * .48, y - 30, w * .96, 14), '#8a949c', { lw: 4 }); k.f(rect(x - w / 2, y - 26 - h, w, h), '#fdfcf4', { lw: 6, s: .05, a: .14 }); for (let i = 1; i < 9; i++) { const Y = y - 26 - h + h * i / 9; k.l([[x - w / 2, Y], [x + w / 2, Y]], 2.2, al('#5a6a80', .55)); franja(k, x - w / 2 + 4, Y - 6, w - 8, 5, 'rgba(120,140,170,.16)'); } for (const o of [-.17, .17]) k.l([[x + o * w, y - 26 - h], [x + o * w, y - 26]], 3.5); };
  pant(1280, 704, 330, 116);
  // pista (pitch)
  const pi = [[1206, 742], [1354, 742], [1700, H + 20], [860, H + 20]]; k.f([[1170, 738], [1390, 738], [1800, H + 20], [760, H + 20]], 'rgba(150,190,80,.45)', { lw: 0 });
  k.f(pi, ['#e2c68c', '#ead3a0', '#e3c892'], { lw: 4.5, st: '#6b5a2c', man: 16 }); const px = y => { const t = (y - 742) / (H + 20 - 742); return [1206 - 346 * t, 1354 + 346 * t]; };
  k.clip(pi, () => { k.f([[1246, 742], [1314, 742], [1440, H], [1120, H]], 'rgba(190,140,80,.16)', { lw: 0 }); for (let i = 0; i < 46; i++) { const y = k.R(770, 1430), [a, b] = px(y), x = k.R(a, b), s = (y - 600) / 500; k.t(x, y, x + k.R(-40, 40) * s, y + k.R(4, 14) * s, 2 * s, 'rgba(120,80,40,.42)'); } for (let i = 0; i < 14; i++) { const y = k.R(780, 1430), [a, b] = px(y); k.f(eli(k.R(a, b), y, k.R(18, 60), k.R(4, 10)), 'rgba(255,245,210,.32)', { lw: 0 }); } for (const [y, g] of [[784, 5], [804, 6], [1236, 13]]) { const [a, b] = px(y); k.f([[a + 12, y], [b - 12, y], [b - 8, y + g], [a + 8, y + g]], '#fffef4', { lw: 0 }); } });
  const palos = (x, y, h) => { k.sombraSuelo(x + h * .2, y + 2, h * .4, h * .05, .35); for (const i of [-1, 0, 1]) k.f(rr(x + i * h * .17 - h * .045, y - h, h * .09, h, h * .04), '#f0c27a', { lw: 4, s: .4 }); for (const i of [-.5, .5]) k.f(rr(x + i * h * .18 - h * .09, y - h * 1.05, h * .18, h * .06, 3), '#c8453a', { lw: 3 }); };
  palos(1280, 786, 74);
  // rodillo, cono, pelota y bate a los lados
  { const x = 420, y = 874; k.sombraSuelo(x + 30, y + 4, 170, 20, .35); k.l([[x + 40, y - 60], [x + 180, y - 96], [x + 214, y - 138]], 15, k.ink, 1); k.l([[x + 40, y - 60], [x + 180, y - 96], [x + 214, y - 138]], 7, '#3f6f4f', 1); k.l([[x + 196, y - 150], [x + 238, y - 128]], 17); k.l([[x + 196, y - 150], [x + 238, y - 128]], 8, '#c99250'); k.f(rr(x - 110, y - 124, 190, 124, 30), '#7f8d90', { lw: 6, s: 0, b: .3, l: 0 }); k.f(eli(x + 62, y - 62, 34, 62), '#a9b5b6', { lw: 6 }); k.f(eli(x + 62, y - 62, 18, 34), '#6d7a7e', { lw: 4 }); k.f(eli(x + 62, y - 62, 7, 10), '#3a3440', { lw: 0 }); k.t(x - 90, y - 102, x + 30, y - 106, 7, 'rgba(255,255,255,.55)'); k.t(x - 60, y - 40, x + 10, y - 40, 2.5); }
  { const x = 2150, y = 880; k.sombraSuelo(x + 20, y + 4, 150, 18, .35); k.f(rr(x - 120, y - 74, 240, 74, 18), '#c8453a', { lw: 6, s: .14, b: .3, man: 3 }); k.f(rect(x - 120, y - 60, 240, 12), '#fff3dc', { lw: 3 }); k.l([[x - 50, y - 74], [x - 36, y - 112], [x + 36, y - 112], [x + 50, y - 74]], 13, k.ink, 1); k.l([[x - 50, y - 74], [x - 36, y - 112], [x + 36, y - 112], [x + 50, y - 74]], 6, '#7a2a2a', 1); k.en(x + 138, y, 1, () => { k.f(rr(-20, -128, 40, 128, 12), '#ecc684', { lw: 5, s: .3, man: 2 }); k.l([[0, -124], [0, -14]], 2); k.f(rect(-7, -196, 14, 70), '#2f5d9a', { lw: 4.5 }); for (let i = 0; i < 5; i++) k.l([[-7, -186 + i * 12], [7, -182 + i * 12]], 2, '#fff'); }, .26); k.f(eli(x - 176, y - 16, 17), '#b92f34', { lw: 4.5, s: .3, sp: [6, 4] }); k.l([[x - 184, y - 30], [x - 176, y - 16], [x - 170, y - 2]], 2.4, '#fff', 1); }
  A.acabado(k, { vin: .3, col: '#0c2a30', luces: [[2120, 90, 1300, '#fff0b0', .3]], calor: 'rgba(255,240,170,.16)', suelo: .1 });
};

// =================================================================== PANADERÍA ALEMANA
E.german_bakery = k => {
  const Fl = 950, cm = camara(1280, 560), ma = '#9a5c30', mo = '#6d3c22';
  A.pared(k, 0, 0, W, Fl, '#f0d9a4', { grietas: 8 });
  A.suelo(k, cm, (Fl - 560) * 1.55, { X: 3000, u0: -520, u1: 825, tam: 236, cols: ['#f2e2c2', '#c97a50'], marmol: 2, st: '#4a2a20' });
  // techo de madera
  k.f([[-20, -20], [W + 20, -20], [W + 20, 84], [-20, 84]], '#c98f56', { lw: 4 }); for (let i = -18; i < 19; i++) k.l([[1280 + i * 108, -5], [1280 + i * 84, 82]], 2.2); for (const x of [-1200, -600, 0, 600, 1200]) { k.f([[1280 + x * 1.04 - 46, -5], [1280 + x * 1.04 + 46, -5], [1280 + x * .86 + 32, 88], [1280 + x * .86 - 32, 88]], mo, { lw: 5, s: .3 }); }
  A.tablon(k, 0, 76, W, 44, mo, { sp: [0, 16, .25] });
  // panel de madera del fondo
  A.tablones(k, 560, 120, 1440, 560, 24, '#b87642', { lw: 2.6 }); franja(k, 560, 120, 1440, 40, 'rgba(40,10,30,.28)');
  for (const x of [540, 1012, 1500, 1972]) { A.tablon(k, x, 120, 40, 580, mo, { dir: 'v', sp: [10, 4, .22] }); k.f(rect(x - 8, 120, 56, 30), cla(mo, .1), { lw: 4.5 }); k.f(rect(x + 10, 170, 20, 480), osc(mo, .15), { lw: 2 }); }
  // barra con bretzels
  k.f(rr(590, 186, 1372, 14, 7), '#d8a23f', { lw: 4.5, sp: [0, 14] }); for (let i = 0; i < 12; i++) { const x = 650 + i * 113 + (i > 3 ? 12 : 0) + (i > 7 ? 16 : 0); if ([1012, 1500].some(q => Math.abs(x - q - 20) < 52)) continue; k.l([[x, 200], [x + 6, 208], [x, 216]], 4, '#8a6a2a'); A.bretzel(k, x, 300, 92, { col: k.de(['#a3561f', '#b5652a', '#95501f']) }); }
  // estantes llenos de pan
  const P = [[A.pan, 118, 62], [A.hogaza, 112, 76], [A.molde, 108, 58], [A.hogaza, 100, 70], [A.pan, 126, 66]], Z = [[580, 432], [1052, 448], [1540, 432]];
  for (const [x, w] of Z) for (const [j, y] of [420, 526, 632].entries()) { A.estante(k, x + 4, y, w - 8, { col: '#a9673a', g: 16, rep: 0 }); if (j === 1 && x === 1052) { A.llenar(k, x + 16, y, w - 30, [[A.cruasan, 92, 48], [A.cruasan, 92, 50]], { sep: 10 }); } else if (j === 2) { k.f(rect(x + 20, y - 26, w - 44, 26), '#c98f50', { lw: 4 }); for (let q = 0; q < w - 60; q += 52) { A.bollo(k, x + 48 + q, y - 20, 40); } for (let q = 26; q < w - 90; q += 52) A.bollo(k, x + 48 + q, y - 46, 38); k.f(rect(x + 20, y - 22, w - 44, 22), '#b98243', { lw: 4.5 }); for (let q = 0; q < w - 60; q += 24) { k.l([[x + 24 + q, y - 20], [x + 36 + q, y - 2]], 2); k.l([[x + 36 + q, y - 20], [x + 24 + q, y - 2]], 2); } } else { const a = P.slice((x / 400 | 0) % 3 + j).concat(P); A.llenar(k, x + 14, y, w - 26, a, { sep: 6 }); } }
  // VENTANA con casas de entramado
  A.ventana(k, 96, 232, 356, 380, {
    nx: 2, ny: 3, g: 17, col: '#8a5230', vista: (q, x, y, w, h) => {
      A.nube(q, x + 110, y + 90, 180, 46); q.f(suave([[x - 20, y + 210], [x + 120, y + 150], [x + 260, y + 190], [x + 380, y + 140], [x + 380, y + 400], [x - 20, y + 400]]), '#8dbb76', { lw: 2.5 });
      for (const [a, b, s, c] of [[20, 400, 1, '#f6e8c8'], [160, 400, 1.15, '#f2d6a6'], [290, 400, 1, '#f5ead2']]) { const X = x + a, Y = y + b, w_ = 120 * s, h_ = 170 * s; q.f(rect(X, Y - h_, w_, h_), c, { lw: 3.5 }); for (const t of [0, .33, .66, .97]) q.l([[X + w_ * t, Y - h_], [X + w_ * t, Y]], 7, '#6b3d26'); for (const t of [.05, .5]) q.l([[X, Y - h_ + h_ * t], [X + w_, Y - h_ + h_ * t]], 7, '#6b3d26'); q.l([[X, Y - h_ * .5], [X + w_ * .33, Y - h_]], 6, '#6b3d26'); q.l([[X + w_, Y - h_ * .5], [X + w_ * .66, Y - h_]], 6, '#6b3d26'); q.f([[X - 12, Y - h_], [X + w_ / 2, Y - h_ - 92 * s], [X + w_ + 12, Y - h_]], '#c8583c', { lw: 4, s: .35 }); q.f(rect(X + w_ * .38, Y - h_ * .9, w_ * .24, h_ * .28), '#8fc3d8', { lw: 3 }); q.f(rect(X + w_ * .4, Y - h_ - 46 * s, w_ * .2, 24 * s), '#8fc3d8', { lw: 3 }); A.arbusto(q, X + w_ * .5, Y - h_ * .58, w_ * .34, 14, '#4c8a45', { lw: 2, flor: ['#e8434a'] }); }
    }
  });
  A.cortina(k, 66, 210, 120, 420, '#fbf3e0', 1, '#d8584a'); A.cortina(k, 362, 210, 120, 420, '#fbf3e0', -1, '#d8584a'); k.f(rr(44, 196, 460, 16, 8), mo, { lw: 5 });
  k.f(rect(110, 606, 330, 40), '#a9673a', { lw: 5, b: .3 }); k.clip(rect(60, 480, 430, 130), () => A.arbusto(k, 275, 612, 330, 74, '#4c8a45', { flor: ['#e8434a', '#f0708c', '#e8434a'] }));
  // zócalo de azulejo
  for (const [x, w] of [[0, 592], [1956, 604]]) { A.azulejos(k, x, 690, w, Fl - 690, Math.round(w / 65), 4, ['#f4ecd8', '#7fa3a0'], { dib: (q, a, b, r, i, j) => (i + j) % 2 || q.f(bulto(a, b, r * .55, r * .55, 4, .4, q.r), '#c97a50', { lw: 0 }) }); k.f(rect(x, 672, w, 22), '#4f7c7a', { lw: 4.5 }); }
  // HORNO de leña
  const hx = 2270; k.f(rect(hx - 232, 120, 480, Fl - 120), 'rgba(40,10,30,.22)', { lw: 0 }); A.ladrillos(k, hx - 210, 120, 520, Fl - 120, '#b8613f', { bw: 68, bh: 29 }); k.l([[hx - 210, 120], [hx - 210, Fl]], 7); A.tablon(k, hx - 234, 318, 540, 42, mo, { sp: [0, 14] });
  A.jarron(k, hx - 150, 318, 118); A.libros(k, hx - 50, 318, 96, { n: 5 }); A.anfora(k, hx + 52, 318, 130, { col: '#8d98a6', osc: '#3f5f9a' }); A.tarro(k, hx + 142, 318, 98); A.lata(k, hx + 216, 318, 84);
  k.f(arco(hx - 148, 452, 330, 300, 150), '#8a4630', { lw: 6 }); for (let i = 0; i < 13; i++) { const a = Math.PI + Math.PI * (i + .5) / 13; k.en(hx + 17 + Math.cos(a) * 172, 602 + Math.sin(a) * 158, 1, () => k.f(rect(-19, -24, 38, 48), i % 2 ? '#d07a50' : '#b8613f', { lw: 4 }), a + TAU / 4); }
  const bo = arco(hx - 130, 470, 294, 282, 132); k.f(bo, ['#3a1614', '#a33a16', '#f58a2c'], { lw: 6 }); k.clip(bo, () => { for (let i = 0; i < 9; i++) { const x = hx - 116 + i * 32, h = k.R(60, 130); k.f(suave([[x - 20, 756], [x - 14, 756 - h * .5], [x + 3, 756 - h], [x + 14, 756 - h * .45], [x + 22, 756]], true, 4), '#f6a02e', { lw: 0 }); k.f(suave([[x - 10, 756], [x - 6, 756 - h * .35], [x + 2, 756 - h * .62], [x + 10, 756 - h * .3], [x + 12, 756]], true, 4), '#ffe36e', { lw: 0 }); } A.hogaza(k, hx - 40, 744, 66, { col: '#c9813a' }); A.hogaza(k, hx + 72, 744, 72, { col: '#b86c2c' }); });
  k.f(rect(hx - 168, 746, 370, 30), '#8a8f98', { lw: 6, b: .3 }); k.f(arco(hx - 96, 812, 226, 130, 60), '#3a2020', { lw: 6 }); k.clip(arco(hx - 96, 812, 226, 130, 60), () => { for (let j = 0; j < 4; j++) for (let i = 0; i < 6; i++) { const x = hx - 80 + i * 42 + (j % 2) * 20, y = 930 - j * 34; k.f(eli(x, y, 20, 18), '#d9a66a', { lw: 4 }); k.l(eli(x, y, 11, 10), 2, '#8a5a30'); k.f(eli(x, y, 3), '#8a5a30', { lw: 0 }); } });
  k.luz(hx + 17, 660, 620, '#ff9a3c', .5);
  // pala de horno
  k.en(2100, Fl + 8, 1, () => { k.f(rect(-8, -520, 16, 520), '#c99250', { lw: 5, s: .4, sp: [14, 4] }); k.f(rr(-52, -672, 104, 172, 30), '#d9a866', { lw: 5.5, s: .2, man: 3, sp: [14, 4] }); }, -.045);
  // MOSTRADOR con vitrina
  const mx = 590, mw = 1370, my = 668; k.f(rect(mx - 30, Fl - 8, mw + 80, 30), 'rgba(40,10,30,.35)', { lw: 0 });
  A.mostrador(k, mx, my, mw, Fl - my + 8, 6, ma, { tapa: '#e2b27a', gt: 34, zoc: 32 });
  const vx0 = mx + 330, vw = 700; k.f(rect(vx0, my + 50, vw, 168), ['#fff0c4', '#d9b27a'], { lw: 6 }); k.f(rect(vx0 + 8, my + 128, vw - 16, 9), '#d5ecea', { lw: 3.5 });
  for (let i = 0; i < 5; i++) { const x = vx0 + 76 + i * 138; k.f(eli(x, my + 124, 62, 9), '#fbf8ee', { lw: 3.5 }); [() => A.bollo(k, x - 24, my + 122, 34), () => bizcocho(k, x, my + 122, 46), () => berlin(k, x, my + 122), () => bizcocho(k, x, my + 122, 44), () => berlin(k, x, my + 122)][i](); if (i === 0) A.bollo(k, x + 24, my + 122, 34), A.bollo(k, x, my + 104, 32); k.f(eli(x, my + 210, 64, 9), '#fbf8ee', { lw: 3.5 }); [() => strudel(k, x, my + 208), () => berlin(k, x, my + 208), () => A.cruasan(k, x, my + 208, 46), () => strudel(k, x, my + 208), () => A.cruasan(k, x, my + 208, 46)][i](); }
  for (let i = 0; i < 3; i++) { const x = vx0 + 60 + i * 235; k.f([[x, my + 218], [x + 110, my + 50], [x + 150, my + 50], [x + 40, my + 218]], 'rgba(255,255,255,.24)', { lw: 0 }); } for (const t of [0, .5, 1]) k.f(rect(vx0 + vw * t - 7, my + 46, 14, 176), mo, { lw: 4 });
  // encima del mostrador
  A.caja(k, 1800, my, 176); A.balanza(k, 1560, my, 156); A.cesta(k, 740, my, 190, 62, { fn: (q, x, y) => { for (let i = 0; i < 4; i++) A.pan(q, x - 62 + i * 42, y + 6 - (i % 2) * 14, 46); } });
  A.cesta(k, 960, my, 150, 58, { col: '#a9743a', fn: (q, x, y) => { for (let i = 0; i < 3; i++) A.bretzel(q, x - 44 + i * 44, y + 20, 74, { ns: 1 }); } });
  k.f(eli(1180, my - 4, 74, 10), '#fbf8ee', { lw: 4 }); bizcocho(k, 1180, my - 6, 56); { const p = [[1100, my - 4], ...eli(1180, my - 62, 80, 62, Math.PI, TAU, 16), [1260, my - 4]]; k.f(p, 'rgba(225,245,250,.3)', { lw: 4.5 }); k.f(eli(1180, my - 132, 11), '#d8a23f', { lw: 4 }); k.t(1124, my - 30, 1140, my - 96, 7, 'rgba(255,255,255,.7)', -8); }
  A.tarro(k, 1330, my, 96, { col: '#c8453a' }); A.tarro(k, 1404, my, 84, { col: '#d9a441' });
  // suelo: cestas, sacos, barril
  A.cesta(k, 172, 1068, 210, 176, { fn: (q, x, y) => { for (let i = 0; i < 8; i++) A.baguette(q, x - 70 + i * 20, y + 70, 250 + k.R(-20, 30), (i - 3.5) * .065); } });
  A.saco(k, 388, 1046, 176); A.saco(k, 514, 1020, 130, { col: '#cdb07f' });
  A.saco(k, 2460, 1062, 180); A.cesta(k, 2270, 1050, 190, 112, { col: '#a9743a', fn: (q, x, y) => { for (let i = 0; i < 4; i++) A.hogaza(q, x - 60 + i * 40, y + 20 - (i % 2) * 20, 66); } });
  // espiga decorativa y corona sobre panel derecho/izq
  for (const x of [700, 1276, 1830]) A.lampara(k, x, 250 - 84, 150, '#4f7c7a', { techo: 0, luz: .42 });
  k.velo([[140, 250], [420, 250], [900, 1130], [420, 1130]], '#fff0bc', .15, 'screen', .02);
  A.acabado(k, { vin: .44, luces: [[1280, 300, 1000, '#ffd890', .26]], calor: 'rgba(255,190,110,.2)' });
};
const berlin = (k, x, y) => { for (const [a, b] of [[-26, 0], [26, 0], [0, -20]]) { k.f(eli(x + a, y - 15 + b, 25, 16), '#d08a3c', { lw: 3.6, b: .3 }); k.f(eli(x + a, y - 21 + b, 20, 8), '#fffaf0', { lw: 0 }); k.f(eli(x + a, y - 24 + b, 4), '#c8344a', { lw: 1.5 }); } };
const strudel = (k, x, y) => { for (const a of [-28, 26]) { k.f(rr(x + a - 27, y - 34, 52, 34, 9), '#dfa95c', { lw: 3.8, s: .2 }); k.f(eli(x + a, y - 16, 15, 10), '#c98a3a', { lw: 2 }); k.l(eli(x + a, y - 16, 8, 5), 2); k.f(rect(x + a - 24, y - 36, 46, 7), '#fffaf0', { lw: 0 }); } };

// =================================================================== PRADERA ALPINA
E.alps_meadow = k => {
  k.f(rect(-20, -20, W + 40, 920), ['#2b8fdc', '#62bdf0', '#c5ecf6', '#eaf8ee'], { lw: 0 });
  k.luz(420, 120, 800, '#fff4c4', .6);
  for (const [x, y, w, h] of [[300, 210, 560, 130], [2230, 190, 640, 160], [1500, 130, 420, 90], [1000, 300, 340, 70]]) A.nube(k, x, y, w, h);
  // cordilleras
  for (const [a, b, c, d] of [[120, 330, -240, 560], [620, 290, 220, 1020], [1180, 320, 800, 1560], [1900, 280, 1480, 2280], [2400, 320, 2060, 2800]]) A.montana(k, [a, b], c, d, 720, '#a9c0da', { nieve: .62, lw: 3.5 });
  k.velo(rect(0, 420, W, 300), '#d9eef8', .1, 'source-over', .62);
  A.montana(k, [700, 200], 180, 1230, 760, '#7f97bb', { nieve: .56, n: 9 });
  A.montana(k, [1740, 120], 1160, 2370, 770, '#748db4', { nieve: .58, n: 10 }); // pico principal
  A.montana(k, [2390, 270], 1990, 2820, 770, '#7f97bb', { nieve: .5, n: 7 });
  A.nube(k, 1420, 540, 420, 60, '#ffffff', { sombra: '#cfe2ef' }); A.nube(k, 2080, 500, 380, 54, '#ffffff', { sombra: '#cfe2ef' }); A.nube(k, 420, 560, 420, 60, '#ffffff', { sombra: '#cfe2ef' });
  // colinas boscosas tras el lago
  const col = (p, c, o) => k.f([...suave(p, false, 8), [W + 30, 1500], [-30, 1500]], c, { lw: 4.5, ...o });
  col([[-30, 600], [300, 560], [700, 640], [1100, 690], [1500, 680], [1900, 610], [2300, 560], [2600, 590]], ['#6fae78', '#8cc47e']);
  const bosque = (x0, x1, yf, h, n, c) => { const L = []; for (let i = 0; i < n; i++) { const x = k.R(x0, x1); L.push([x, yf(x) + k.R(0, h * .8)]); } L.sort((a, b) => a[1] - b[1]); for (const [x, y] of L) A.abeto(k, x, y, h * k.R(.8, 1.2), k.de([c, cla(c, .08), osc(c, .08)]), 2.6); };
  bosque(-20, 760, x => 590 + x * .1, 76, 60, '#3f8068'); bosque(1680, 2580, x => 690 - (x - 1680) * .11, 76, 64, '#3f8068');
  // lago
  const la = suave([[560, 706], [1000, 690], [1600, 692], [2020, 704], [2120, 738], [1820, 800], [1280, 822], [760, 800], [480, 750]], true, 8);
  k.f(la, ['#3f9fd0', '#2f86c6', '#4fb6d8'], { lw: 5 }); k.clip(la, () => { k.f([[1400, 690], [1740, 800], [2000, 690]], 'rgba(235,246,255,.34)', { lw: 0 }); k.f([[560, 690], [720, 770], [930, 690]], 'rgba(235,246,255,.28)', { lw: 0 }); for (let i = 0; i < 50; i++) { const x = k.R(500, 2100), y = k.R(700, 815); k.t(x, y, x + k.R(30, 110), y, 2.6, k.r() < .6 ? 'rgba(255,255,255,.6)' : 'rgba(20,70,130,.35)'); } k.l(la.map(([a, b]) => [a, b + 7]), 6, 'rgba(20,60,110,.3)'); });
  { const x = 1180, y = 752; k.f([[x - 34, y - 10], [x + 36, y - 10], [x + 24, y + 6], [x - 24, y + 6]], '#c8583c', { lw: 3.5 }); k.l([[x, y - 10], [x, y - 84]], 3.5); k.f([[x + 3, y - 82], [x + 3, y - 16], [x + 40, y - 18]], '#fffaf0', { lw: 3.5 }); k.f([[x - 3, y - 72], [x - 3, y - 16], [x - 28, y - 18]], '#f6d9a0', { lw: 3.5 }); k.velo([[x - 30, y + 6], [x + 30, y + 6], [x + 20, y + 44], [x - 20, y + 44]], '#fff', .4, 'source-over', 0); }
  // pueblecito en la orilla
  for (const [x, y, s] of [[1910, 742, .3], [1990, 724, .26], [2068, 760, .33], [610, 748, .3], [700, 734, .25]]) chalet(k, x, y, s, { simple: 1 });
  { const x = 2150, y = 752; k.f(rect(x - 15, y - 84, 30, 84), '#f6ecd6', { lw: 3, s: .35 }); k.f([[x - 20, y - 84], [x, y - 150], [x + 20, y - 84]], '#a5483a', { lw: 3, s: .45 }); k.f(eli(x, y - 62, 7), '#fff8dc', { lw: 2 }); }
  // praderas
  col([[-30, 756], [240, 742], [560, 790], [1000, 838], [1500, 832], [1950, 780], [2300, 740], [2600, 742]], ['#8fce5c', '#6fb84a'], { man: 20 });
  for (let i = 0; i < 90; i++) { const x = k.R(W), y = k.R(850, 960); k.t(x, y, x + k.R(24, 80), y - k.R(-4, 6), 3, k.r() < .5 ? 'rgba(40,120,50,.3)' : 'rgba(225,250,140,.5)'); }
  bosque(-30, 90, () => 800, 210, 4, '#2f7358'); bosque(2470, 2590, () => 790, 220, 4, '#2f7358');
  chalet(k, 2120, 950, 1.12, { fx: -1 }); chalet(k, 420, 975, 1.42, {}); chalet(k, 1010, 888, .52, { simple: 0 });
  A.abeto(k, 775, 950, 250, '#2f7358'); A.abeto(k, 838, 962, 170, '#3a8062'); A.abeto(k, 1810, 930, 220, '#2f7358'); A.abeto(k, 2450, 980, 330, '#2f7358'); A.abeto(k, 2528, 1004, 230, '#3a8062'); A.abeto(k, 36, 1000, 320, '#2f7358');
  // camino
  const cam = [...suave([[1120, 868], [1200, 905], [1120, 960], [1180, 1040], [1120, 1150], [880, 1300], [560, 1470]], false), ...suave([[1500, 1470], [1480, 1300], [1420, 1150], [1340, 1040], [1240, 960], [1270, 905], [1160, 866]], false)];
  col([[-30, 962], [300, 990], [800, 972], [1280, 985], [1800, 968], [2200, 985], [2600, 1000]], ['#7cc84c', '#62b23f', '#4f9f38'], { lw: 4, man: 24 });
  k.f(cam, ['#ecd7a2', '#dcc088'], { lw: 4.5, st: '#6b5a2c', man: 12 }); k.clip(cam, () => { for (let i = 0; i < 46; i++) { const y = k.R(880, 1440), s = (y - 700) / 600, x = 1180 + k.R(-420, 320) * s; k.f(eli(x, y, 15 * s, 6 * s), k.de(['#cbb07a', '#f3e4bb', '#b99c68']), { lw: 1.8, st: '#7a6638' }); } for (let i = 0; i < 24; i++) { const y = k.R(1000, 1430); k.t(1000 + k.R(-300, 400), y, 1060 + k.R(-300, 400), y - 6, 2, 'rgba(110,80,40,.4)'); } });
  // valla
  for (const [a, b] of [[-20, 860], [1560, 2580]]) { const Y = x => 1040 + 14 * Math.sin(x / 260); for (const o of [-74, -40]) { const p = []; for (let x = a; x <= b; x += 60) p.push([x, Y(x) + o - 9]); const q = p.slice().reverse().map(([x, y]) => [x, y + 20]); k.f([...p, ...q], '#c08a52', { lw: 5 }); for (let i = 0; i < 8; i++) { const x = k.R(a, b - 120); k.t(x, Y(x) + o, x + k.R(50, 110), Y(x) + o + 1, 2); } } for (let x = a + 40; x < b; x += 150) { const y = Y(x); k.sombraSuelo(x + 14, y, 34, 7); k.f([[x - 14, y], [x - 14, y - 92], [x, y - 108], [x + 14, y - 92], [x + 14, y]], '#a9713f', { lw: 5, s: .35 }); k.t(x - 3, y - 84, x - 4, y - 20, 2.2); A.hierba(k, x, y + 6, 34, '#4f9a3c', 7); } }
  // hierba y flores (centro despejado)
  const FL = ['#ffffff', '#f6c93a', '#e8577a', '#8a6fd8', '#f08a3c', '#5f9af0']; const pts = []; for (let i = 0; i < 330; i++) { const y = 1000 + Math.pow(k.r(), .9) * 430, x = k.R(W), t = Math.abs(x - 1230) / 1230; if (t < .36 + (y - 1000) / 430 * .28) continue; pts.push([x, y]); } pts.sort((a, b) => a[1] - b[1]);
  for (const [x, y] of pts) { const s = .55 + (y - 1000) / 430 * .9; if (k.r() < .5) A.hierba(k, x, y, 42 * s, k.de(['#4f9a3c', '#5fac42', '#43893a']), 7, 2); else { const h = k.R(28, 52) * s, c = k.de(FL); k.l([[x, y], [x + k.R(-5, 5), y - h * .5], [x + k.R(-6, 6), y - h]], 3.4, '#2f6b2f', 1); k.f(suave([[x, y - h * .25], [x + 13 * s, y - h * .55], [x + 3 * s, y - h * .2]], true, 3), '#4f9a3c', { lw: 1.6 }); A.flor(k, x, y - h, 15 * s, c, { lw: 2.4 }); } }
  for (let i = 0; i < 150; i++) { const x = k.R(560, 1900), y = k.R(1000, 1430), s = (y - 800) / 500; k.t(x, y, x + k.R(-6, 6), y - 16 * s, 2.6 * s, k.r() < .5 ? 'rgba(40,110,45,.5)' : 'rgba(225,250,140,.55)'); }
  // manojos grandes en las esquinas inferiores
  for (const [x, y, h] of [[60, 1450, 190], [190, 1460, 150], [2500, 1450, 200], [2370, 1462, 150]]) A.hierba(k, x, y, h, '#3f8a38', 11, 4); for (const [x, y, r, c] of [[40, 1270, 34, '#e8577a'], [122, 1310, 30, '#fff'], [214, 1330, 27, '#f6c93a'], [2530, 1262, 34, '#8a6fd8'], [2450, 1306, 31, '#fff'], [2362, 1338, 26, '#e8577a']]) { k.l([[x, y], [x + 8, y + 80], [x + 2, 1450]], 8, k.ink, 1); k.l([[x, y], [x + 8, y + 80], [x + 2, 1450]], 4, '#4f9a3c', 1); A.flor(k, x, y, r, c, { lw: 4 }); }
  A.acabado(k, { vin: .26, col: '#0c2a40', luces: [[300, 60, 1500, '#fff2b8', .28]], calor: 'rgba(255,244,180,.16)', suelo: .08 });
};
function chalet(k, x, y, s, { fx = 1, simple = 0 } = {}) { k.en(x, y, s, () => { const g = k.g; k.g = s < .4 ? 1.5 : 1; const mad = '#a9683a', osk = '#6d3f25', lw = 5;
  k.f([[-190, 0], [230, 0], [330, 26], [-130, 26]], 'rgba(20,60,40,.3)', { lw: 0 });
  k.f(rect(-170, -92, 340, 92), '#f3ead6', { lw, s: .16, man: 3 }); if (!simple) { for (let i = 0; i < 16; i++) k.f(rr(-164 + k.R(300), -30 + k.R(18), 34, 16, 6), k.de(['#b8b4ac', '#cfc9bd', '#a5a29c']), { lw: 2.4 }); }
  const p = [[-182, -92], [-182, -196], [0, -318], [182, -196], [182, -92]]; k.f(p, mad, { lw }); k.clip(p, () => { for (let Y = -310; Y < -92; Y += 22) { k.l([[-190, Y], [190, Y]], 2.2, al('#2a1010', .7)); if (!simple) k.t(k.R(-170, 60), Y + 11, k.R(60, 170), Y + 12, 1.6, al('#2a1010', .5)); } k.f([[40, -330], [190, -330], [190, -90], [60, -90]], 'rgba(50,10,50,.14)', { lw: 0 }); k.f([[-190, -200], [0, -330], [190, -200], [190, -168], [0, -290], [-190, -168]], 'rgba(40,5,30,.36)', { lw: 0 }); });
  const V = (a, b, w, h) => { k.f(rect(a - w / 2, b, w, h), ['#bfe6f2', '#ffeeb8'], { lw: 4.5 }); k.l([[a, b], [a, b + h]], 3.5, '#fff6e0'); k.l([[a - w / 2, b + h / 2], [a + w / 2, b + h / 2]], 3.5, '#fff6e0'); k.l(rect(a - w / 2, b, w, h).concat([[a - w / 2, b]]), 4); for (const q of [-1, 1]) { k.f(rect(a + (q > 0 ? w / 2 + 3 : -w / 2 - 21), b - 3, 18, h + 6), '#c8453a', { lw: 3.6 }); if (!simple) for (let i = 1; i < 5; i++) k.l([[a + (q > 0 ? w / 2 + 6 : -w / 2 - 18), b + h * i / 5], [a + (q > 0 ? w / 2 + 18 : -w / 2 - 6), b + h * i / 5]], 1.8); } };
  V(-92, -182, 46, 56); V(92, -182, 46, 56); V(0, -268, 40, 46); V(-108, -70, 44, 44); V(108, -70, 44, 44);
  k.f(rect(-28, -76, 56, 76), osk, { lw: 4.5 }); k.f(rect(-19, -67, 38, 28), '#ffe9a8', { lw: 3 }); k.f(eli(18, -28, 4), '#e0b04c', { lw: 2 });
  k.f(rect(-200, -116, 400, 14), cla(mad, .14), { lw: 4.5 }); for (let X = -192; X < 196; X += 24) k.f(suave([[X, -116], [X + 16, -116], [X + 12, -132], [X + 16, -148], [X, -148], [X + 4, -132]], true, 2), cla(mad, .1), { lw: 2.6 }); k.f(rect(-200, -156, 400, 11), cla(mad, .2), { lw: 4 });
  if (!simple) A.arbusto(k, 0, -148, 360, 24, '#3f8a42', { lw: 2.6, flor: ['#e8434a', '#f0708c', '#fff'] }); else franja(k, -190, -166, 380, 12, '#e8434a');
  k.f(rect(78, -372, 40, 92), '#b9b2a8', { lw, s: .35 }); k.f(rect(70, -384, 56, 16), '#8a847c', { lw: 4.5 });
  for (const q of [-1, 1]) { k.f([[0, -362], [0, -326], [q * 232, -168], [q * 250, -196]], q > 0 ? '#7a4630' : '#94573a', { lw: 5.5 }); if (!simple) for (let i = 1; i < 9; i++) k.l([[q * i * 27, -362 + i * 18], [q * i * 26, -328 + i * 17.6]], 2.2); k.t(0, -356, q * 236, -194, 4, 'rgba(255,230,180,.55)'); }
  k.g = g; }, 0, fx); }

// =================================================================== MERCADO DE PARÍS
E.paris_market = k => {
  const vx = 1280, vy = 640, cm = camara(vx, vy), P = cm.p, Gr = 470, Xw = 1560, c1 = '#f0dcb0';
  k.f(rect(-20, -20, W + 40, 920), ['#7cc4e4', '#c5e6e6', '#fbe9bd', '#f9d79c'], { lw: 0 }); for (const [x, y, w, h] of [[1180, 170, 420, 90], [1420, 300, 360, 70], [1010, 330, 260, 56]]) A.nube(k, x, y, w, h, '#fffaf0', { sombra: '#f0d8b8' });
  // fondo: casas lejanas con cúpula
  for (let i = 0; i < 9; i++) { const x = 1050 + i * 54, h = 120 + (i * 53 % 60); k.f(rect(x, 700 - h, 56, h), '#e3cba0', { lw: 2.4, st: '#7a6a78' }); k.f([[x, 700 - h], [x + 9, 668 - h], [x + 47, 668 - h], [x + 56, 700 - h]], '#8fa3bd', { lw: 2.4, st: '#5a5a70' }); for (let j = 0; j < 3; j++) for (let q = 0; q < 3; q++) k.f(rect(x + 9 + q * 15, 712 - h + j * 30, 7, 15), '#a9b9c6', { lw: 0 }); }
  { const x = 1290, y = 560; k.f(rect(x - 60, y - 64, 120, 90), '#e9d6b0', { lw: 3, st: '#5a5a70', s: .3 }); for (let i = 0; i < 6; i++) k.f(rect(x - 52 + i * 19, y - 54, 9, 60), '#b9a98c', { lw: 1.5 }); k.f([...eli(x, y - 64, 62, 84, Math.PI, TAU, 16)], '#8fa9c0', { lw: 3, st: '#5a5a70', s: .35 }); for (const q of [-30, 0, 30]) k.l([[x + q * .2, y - 146], [x + q, y - 66]], 2, '#5a6a80'); k.f(rect(x - 12, y - 176, 24, 32), '#e9d6b0', { lw: 2.6, st: '#5a5a70' }); k.l([[x, y - 176], [x, y - 210]], 3, '#d8a84a'); }
  // suelo de adoquín
  const Yf = vy + Gr / 6; k.f(rect(0, Yf - 6, W, H), ['#dcc4a8', '#e3ccb0', '#d3b79c'], { lw: 0 });
  k.con(cm.su(Gr), () => { for (let u = -640, j = 0; u < 6000; j++) { const d = u < 800 ? 132 : u < 2500 ? 260 : 700, L = u < 800 ? 230 : 320; if (u < 2500) for (let x = -1600 + (j % 2) * L / 2; x < 1600; x += L) { const t = k.R(-.07, .07); k.f(rr(x + 5, u + 5, L - 10, d - 10, 20), t > 0 ? cla('#dcc2a4', t) : osc('#dcc2a4', -t), { lw: 2.3, st: al('#6a4a40', .62), man: u < 300 ? 2 : 0 }); } u += d; } });
  k.velo([[1000, 720], [1560, 720], [1900, 1440], [700, 1440]], '#fff0c0', .2, 'screen', .02);
  // fachadas
  for (const s of [-1, 1]) {
    const bl = [[0, 760, c1], [760, 860, '#f6e6c4'], [1620, 980, '#ecd3a2'], [2600, 1300, '#f3e0ba'], [3900, 1800, '#ead2a8'], [5700, 1900, '#efdcb6']].reverse();
    for (const [u0, L, c] of bl) {
      const z0 = u0 - (u0 ? 0 : 200), LL = L + (u0 ? 0 : 200), top = -1020 - (u0 % 170), lej = Math.min(.5, u0 / 9000), cc = mez(c, '#dfe3e0', lej);
      k.con(cm.iz(s * Xw), () => {
        // mansarda azul
        k.f([[z0 + 20, top - 330], [z0 + LL - 20, top - 330], [z0 + LL, top], [z0, top]], [mez('#4f6c98', '#b9cbe0', lej), mez('#6384b0', '#c9d8e8', lej)], { lw: 5 });
        for (let u = z0 + 40; u < z0 + LL; u += 62) k.l([[u, top - 328], [u, top]], 2, al('#1f2c4a', .5)); k.f(rect(z0, top - 346, LL, 22), mez('#3f5478', '#b9cbe0', lej), { lw: 4 });
        const n = Math.max(3, Math.round(LL / 235)), a = LL / n;
        for (let i = 0; i < n; i++) { const x = z0 + a * (i + .5); k.f(arco(x - 58, top - 240, 116, 236, 42), mez('#f6ead0', '#dfe3e0', lej), { lw: 4 }); k.f(arco(x - 36, top - 212, 72, 196, 30), ['#8fb4c8', '#d9ead8'], { lw: 3.4 }); k.l([[x, top - 212], [x, top - 16]], 3); }
        k.f(rect(z0, top, LL, Gr - top), [cla(cc, .1), osc(cc, .1)], { lw: 5, man: 10 }); if (u0 < 2600) for (let y = top + 90; y < 130; y += 74) k.l([[z0, y], [z0 + LL, y]], 2, al('#6a4a30', .34));
        A.moldura(k, z0 - 10, top - 14, LL + 20, 62, cla(cc, .15), { dent: u0 < 2600 ? 40 : 0 });
        for (let j = 0; j < 4; j++) { const y = top + 86 + j * 268, h = 190; if (y > -60) break; for (let i = 0; i < n; i++) { const x = z0 + a * (i + .5), w = 92; k.f(rect(x - w / 2 - 16, y - 16, w + 32, h + 20), cla(cc, .25), { lw: 3.5 }); k.f(rect(x - w / 2, y, w, h), ['#6f92ac', '#b9d3cc'], { lw: 3.6 }); k.f([[x - w / 2, y + h], [x, y], [x + w * .25, y], [x - w * .25, y + h]], 'rgba(255,255,255,.22)', { lw: 0 }); k.l([[x, y], [x, y + h]], 4); k.l([[x - w / 2, y + h * .33], [x + w / 2, y + h * .33]], 3); if (u0 < 3900) { for (const q of [-1, 1]) { const X = q > 0 ? x + w / 2 + 2 : x - w / 2 - 38; k.f(rect(X, y - 2, 36, h + 4), mez('#8fa9b8', '#dfe3e0', lej), { lw: 3.2 }); for (let t = 1; t < 9; t++) k.l([[X + 5, y + h * t / 9], [X + 31, y + h * t / 9]], 1.8, al('#2a3a4a', .6)); } k.f([[x - w * .7, y - 20], [x, y - 52], [x + w * .7, y - 20]], cla(cc, .2), { lw: 3.4 }); } const by = y + h - 64; for (let t = 0; t < 9; t++) k.l([[x - 66 + t * 16.5, by], [x - 66 + t * 16.5, y + h + 4]], 3); if (u0 < 1620) for (let t = 0; t < 4; t++) k.l(eli(x - 49 + t * 33, by + 32, 12, 18), 2.6); k.f(rect(x - 74, by - 6, 148, 10), '#2c2a36', { lw: 0 }); k.f(rect(x - 78, y + h + 2, 156, 12), '#2c2a36', { lw: 0 }); if ((i + j) % 2 === 0) { A.arbusto(k, x, by + 4, 130, 34, '#5a9a4e', { lw: 2.6, det: .5, flor: ['#e8577a', '#f6c93a', '#fff'] }); } } k.f(rect(z0, y + h + 22, LL, 16), cla(cc, .2), { lw: 3 }); }
        // bajos: tiendas
        const tc = ['#3f5f86', '#8f3b3f', '#3f6f5a', '#6b4a78'][((u0 / 760 | 0) + (s > 0 ? 2 : 0)) % 4]; k.f(rect(z0 + 20, 96, LL - 40, Gr - 96), mez(tc, '#b9c0c8', lej), { lw: 5 }); k.f(rect(z0 + 20, 96, LL - 40, 50), cla(tc, .12), { lw: 4 }); const m = Math.max(2, Math.round(LL / 300)); for (let i = 0; i < m; i++) { const x = z0 + 44 + i * (LL - 70) / m; k.f(rect(x, 172, (LL - 70) / m - 26, 190), ['#ffe9ae', '#a98a6a'], { lw: 4.5 }); k.f([[x + 20, 362], [x + 110, 172], [x + 150, 172], [x + 60, 362]], 'rgba(255,255,255,.25)', { lw: 0 }); k.f(rect(x, 382, (LL - 70) / m - 26, Gr - 400), osc(tc, .14), { lw: 3.5 }); }
      });
      // chimeneas
      if (u0 > 0) for (const t of [.25, .75]) { const z = 1 + (u0 + LL * t) / 1500, [x, y] = P(s * Xw, top - 340, z), e = 1 / z; k.g = Math.max(.55, e); k.f(rect(x - 60 * e, y - 130 * e, 120 * e, 150 * e), mez('#d9a27a', '#dfe3e0', lej), { lw: 5, s: .35 }); for (let i = 0; i < 4; i++) k.f(rect(x - 52 * e + i * 28 * e, y - 172 * e, 19 * e, 44 * e), mez('#c8683c', '#dfe3e0', lej), { lw: 4 }); k.f(rect(x - 68 * e, y - 138 * e, 136 * e, 16 * e), mez('#f0d8b0', '#dfe3e0', lej), { lw: 4 }); k.g = 1; }
    }
    k.con(cm.iz(s * Xw), () => k.velo(rect(-200, -1400, 7500, 1900), s < 0 ? '#3a2050' : '#ffe9a8', s < 0 ? .2 : .12));
  }
  k.velo(rect(960, 430, 640, 300), '#fbe9c8', .05, 'source-over', .5);
  // árboles de otoño y puestos, de lejos a cerca
  const OT = ['#e2872e', '#eda63a', '#d0592c', '#e8b73f'];
  const arb = (X, Z, c, H_ = 1130) => { const [x, y] = P(X, Gr, Z), e = 1 / Z; A.arbol(k, x, y, H_ * e, c, { luz: cla(c, .32), lw: Math.max(2.4, 5 * e), tronco: '#6b4a38', ancho: .34 }); };
  const puesto = (s, Z, col, col2, fn, o = {}) => {
    const d = .3, Xo = 1400, Xi = o.xi ?? 690, yA = -330, yB = -215, p = (X, Y, z) => P(s * X, Y, z), e = 1 / Z; k.g = Math.max(.6, Math.min(1.1, e));
    k.f([p(Xo, Gr, Z), p(Xi - 60, Gr, Z), p(Xi - 30, Gr, Z + d), p(Xo, Gr, Z + d)], 'rgba(60,20,60,.3)', { lw: 0 });
    for (const [X, z] of [[Xo, Z + d], [Xi, Z + d]]) { const a = p(X, yA, z), b = p(X, Gr, z); k.f(rect(a[0] - 8 * e, a[1], 16 * e, b[1] - a[1]), '#8a5a34', { lw: 4 }); }
    // trasera de tela con género
    k.f([p(Xo, yA, Z + d), p(Xi, yB + 30, Z + d), p(Xi, 190, Z + d), p(Xo, 190, Z + d)], ['#8a5a44', '#c08a62'], { lw: 4 }); o.tras?.(s, Z + d * .9, e);
    // mesa
    const T = 170; k.f([p(Xo, T, Z), p(Xi, T, Z), p(Xi, T, Z + d), p(Xo, T, Z + d)], '#b97a48', { lw: 5 });
    k.con(cm.fr(Z + d * .45), () => fn(k, s, T, Xi, Xo));
    const fal = [p(Xo, T, Z), p(Xi, T, Z), p(Xi, Gr - 24, Z), p(Xo, Gr - 24, Z)]; k.f([p(Xi, T, Z), p(Xi, T, Z + d), p(Xi, Gr - 24, Z + d), p(Xi, Gr - 24, Z)], osc(o.tela ?? '#a5483f', .28), { lw: 5 }); k.f(fal, o.tela ?? '#a5483f', { lw: 5.5, man: 3 });
    k.con(cm.fr(Z), () => { for (let x = Xi + 50; x < Xo; x += 74) { k.t(s * x, T + 20, s * (x + 9), Gr - 40, 4, al('#2a0a20', .5), 8); k.f([[s * x + 8, T + 10], [s * x + 30, T + 10], [s * x + 24, Gr - 34], [s * x + 12, Gr - 34]], 'rgba(255,235,200,.12)', { lw: 0 }); } const q = []; for (let x = Xi; x <= Xo; x += 47) q.push(...eli(s * (x + 23), T + 42, 23, 20, s > 0 ? Math.PI : 0, s > 0 ? 0 : Math.PI, 5)); k.f([[s * Xi, T - 4], [s * Xi, T + 42], ...q, [s * Xo, T - 4]], cla(o.tela ?? '#a5483f', .3), { lw: 4 }); k.f(rect(Math.min(s * Xi, s * Xo) - 8, T - 14, Xo - Xi + 16, 20), '#c98f56', { lw: 4.5 }); });
    // postes delanteros y toldo a rayas
    for (const X of [Xo, Xi]) { const a = p(X, X === Xi ? yB : yA, Z), b = p(X, Gr, Z); k.f(rect(a[0] - 11 * e, a[1], 22 * e, b[1] - a[1]), '#a06a3c', { lw: 5, s: .4 }); }
    const Xe = Xi - 80, z0 = Z - .03, z1 = Z + d + .03, N = 8; for (let i = 0; i < N; i++) { const a = z0 + (z1 - z0) * i / N, b = z0 + (z1 - z0) * (i + 1) / N; k.f([p(Xo + 40, yA - 90, a), p(Xo + 40, yA - 90, b), p(Xe, yB - 30, b), p(Xe, yB - 30, a)], i % 2 ? col2 : col, { lw: 3 }); }
    k.f([p(Xo + 40, yA - 90, z0), p(Xe, yB - 30, z0), p(Xe, yB - 30, z1), p(Xo + 40, yA - 90, z1)], null, { lw: 6 });
    k.f([p(Xo + 40, yA - 90, z0), p(Xe, yB - 30, z0), p(Xe, yB - 4, z0), p(Xo + 40, yB - 4, z0)], osc(col, .2), { lw: 4 });
    { const X = t => Xo + 40 + (Xe - Xo - 40) * t, Yt = t => yA - 90 + (yB - 30 - yA + 90) * t; for (let i = 1; i < 9; i += 2) k.f([p(X(i / 9), Yt(i / 9), z0), p(X((i + 1) / 9), Yt((i + 1) / 9), z0), p(X((i + 1) / 9), yB - 4, z0), p(X(i / 9), yB - 4, z0)], osc(col2, .14), { lw: 3.4 }); k.f([p(Xo + 40, yA - 90, z0), p(Xe, yB - 30, z0), p(Xe, yB - 14, z0), p(Xo + 40, yA - 66, z0)], cla(col, .12), { lw: 4 }); }
    k.con(cm.fr(z0), () => { const n = 9, w = (Xo + 40 - Xe) / n; for (let i = 0; i < n; i++) { const a = Xe + i * w, x0 = Math.min(s * a, s * (a + w)), t = yB - 34 - (yA * 0); k.f([[x0, t], [x0 + w, t], ...eli(x0 + w / 2, t + 48, w / 2, 24, 0, Math.PI, 6)], i % 2 ? col2 : col, { lw: 4.5 }); } k.f(rect(Math.min(s * Xe, s * (Xo + 40)), yB - 42, Xo + 40 - Xe, 14), cla(col, .1), { lw: 4 }); });
    k.g = 1;
  };
  k.con(cm.fr(4.4), () => { k.g = 1.3; k.sombraSuelo(0, Gr + 6, 330, 40); A.cuenco(k, 0, Gr, 170, { col: '#c9bda4' }); k.f(eli(0, Gr - 168, 134, 20), '#8fd0e4', { lw: 4 }); A.torno(k, 0, Gr - 160, 170, [[0, .12], [.3, .1], [.6, .2], [1, .24]], '#d9cdb4'); A.cuenco(k, 0, Gr - 300, 90, { col: '#d9cdb4' }); A.torno(k, 0, Gr - 385, 110, [[0, .05], [.3, .16], [.7, .1], [1, .2]], '#d9cdb4'); for (const q of [-1, 1]) for (let i = 0; i < 3; i++) k.l([[q * 4, Gr - 490], [q * (26 + i * 16), Gr - 530 + i * 14], [q * (48 + i * 18), Gr - 395], [q * (70 + i * 18), Gr - 180]], 6, 'rgba(235,250,255,.85)', 1); k.g = 1; });
  arb(-1060, 5.2, OT[1]); arb(1060, 5.2, OT[0]); arb(-1040, 4.1, OT[0]); arb(1040, 4.1, OT[3]);
  puesto(-1, 3.5, '#4f86b0', '#fbf3e0', (k, s, y) => { A.jarron(k, s * 860, y, 130); A.anfora(k, s * 1010, y, 170); A.libros(k, s * 1180, y, 120); }); puesto(1, 3.5, '#5a9a6a', '#fbf3e0', (k, s, y) => { A.reloj(k, s * 860, y, 150); A.jarron(k, s * 1040, y, 150); A.libros(k, s * 1200, y, 120); });
  arb(-1010, 3.05, OT[2]); arb(1010, 3.05, OT[1]);
  k.con(cm.fr(2.75), () => { A.caballete(k, -640, Gr, 430, 1, '#c8953a'); A.caballete(k, 640, Gr, 430, 3, '#8a5230'); });
  puesto(-1, 2.35, '#d0533f', '#fbf3e0', (k, s, y) => { A.anfora(k, s * 800, y, 190); gramofono(k, s * 1000, y, 220); A.jarron(k, s * 1180, y, 160, { col: '#e9c46a', az: '#a8402f' }); }, { tela: '#3f6f7a' });
  puesto(1, 2.35, '#e0a33a', '#fbf3e0', (k, s, y) => { globo(k, s * 810, y, 210); A.libros(k, s * 980, y, 140, { n: 6 }); A.tetera(k, s * 1180, y, 130); }, { tela: '#6b4a78' });
  arb(-1180, 1.98, OT[3], 1260); arb(1190, 1.98, OT[2], 1260);
  k.con(cm.fr(1.82), () => { A.caballete(k, -700, Gr, 470, 0, '#c8953a', { w: 290 }); A.caballete(k, 700, Gr, 470, 2, '#c8953a', { w: 230, hc: 260 }); });
  puesto(-1, 1.4, '#3f6fa8', '#fbf3e0', (k, s, y) => { A.cuadro(k, s * 830 - 75, y - 210, 150, 200, 2, '#c8953a'); A.jarron(k, s * 960, y, 190); A.reloj(k, s * 1100, y, 180); A.anfora(k, s * 1270, y, 220, { dib: 'z' }); A.taza(k, s * 740, y, 54, { platillo: 1 }); }, { tela: '#a5483f', tras: (s, z) => k.con(cm.fr(z), () => { A.cuadro(k, -1340, -190, 190, 150, 1); A.cuadro(k, -1120, -180, 130, 130, 5); A.cuadro(k, -960, -170, 150, 120, 4); }) });
  puesto(1, 1.4, '#3f8a62', '#fbf3e0', (k, s, y) => { lamp(k, s * 800, y, 220); candel(k, s * 920, y, 190); gramofono(k, s * 1070, y, 230, -1); A.libros(k, s * 1270, y, 150, { n: 6 }); }, { tela: '#c98a3a', tras: (s, z) => k.con(cm.fr(z), () => { A.cuadro(k, 1150, -190, 190, 150, 0); A.cuadro(k, 990, -180, 130, 130, 3); A.cuadro(k, 800, -170, 150, 120, 1); }) });
  // primer plano lateral: caballetes, cómoda y silla antiguas
  k.con(cm.fr(1.17), () => { A.caballete(k, -800, Gr, 520, 5, '#c8953a', { w: 330 }); comoda(k, 1010, Gr, 330); });
  k.con(cm.fr(1.1), () => { A.silla(k, 745, Gr + 6, 300, '#8a5230', { fx: 1, asiento: '#b8485a' }); k.sombraSuelo(-1140, Gr, 170, 24); A.cesta(k, -1140, Gr, 230, 130, { fn: (q, x, y, w) => { for (let i = 0; i < 6; i++) { const X = x - 80 + i * 32, h = 150 + (i % 3) * 30; q.en(X, y + 60, 1, () => { q.f(rr(-13, -h, 26, h, 8), ['#f3e6c8', '#d9c39a', '#fbf3e0'][i % 3], { lw: 4.5, s: .35 }); q.f(eli(0, -h, 13, 6), '#8a6a4a', { lw: 3 }); q.f(rect(-13, -h * .6, 26, 12), ['#c8453a', '#3f6fa8', '#5a9a6a'][i % 3], { lw: 2.5 }); }, (i - 2.5) * .1); } } }); });
  // hojas caídas y volando
  const hj = (x, y, r, a) => k.en(x, y, r / 20, () => { const c = k.de(OT); k.f(suave([[-20, 0], [-8, -11], [10, -9], [22, 0], [10, 9], [-8, 11]], true, 3), c, { lw: 2.6 }); k.l([[-28, 0], [18, 0]], 2, osc(c, .5)); }, a); k.tem = 1;
  for (let i = 0; i < 150; i++) { const y = 800 + Math.pow(k.r(), .8) * 600, t = k.r() < .5 ? -1 : 1, e = (y - 640) / 470, x = vx + t * k.R(420, 1350) * e; k.en(0, 0, 1, () => hj(x, y, 15 * Math.min(1.5, e), k.R(6))); }
  for (let i = 0; i < 26; i++) hj(k.R(500, 2100), k.R(180, 780), k.R(8, 16), k.R(6)); k.tem = 3.2;
  // rama en primer plano
  k.l([[-20, 60], [180, 96], [380, 70], [560, 110]], 30, k.ink, 1); k.l([[-20, 60], [180, 96], [380, 70], [560, 110]], 19, '#6b4a38', 1); A.follaje(k, [[60, 30, 130], [240, 20, 120], [400, 30, 104], [540, 70, 70], [130, 120, 84], [330, 110, 64]], OT[0], { luz: '#f8c65a', hoja: 1.3 });
  A.follaje(k, [[2500, 20, 150], [2350, 10, 110], [2540, 150, 90], [2230, 20, 70]], OT[2], { luz: '#f0924a', hoja: 1.3 });
  A.acabado(k, { vin: .4, col: '#2a1030', luces: [[1290, 520, 900, '#ffe6a0', .4]], calor: 'rgba(255,205,130,.2)' });
};
const gramofono = (k, x, y, h, fx = 1) => k.en(x, y, h / 100, () => { k.f(rr(-34, -24, 68, 24, 3), '#8a4a28', { lw: 5, s: .2 }); k.f(rect(-28, -18, 56, 11), cla('#8a4a28', .15), { lw: 2.5 }); k.f(eli(0, -27, 27, 5), '#2a2430', { lw: 4 }); k.l([[18, -28], [26, -46], [8, -52]], 9, k.ink, 1); k.l([[18, -28], [26, -46], [8, -52]], 4, '#d8a33c', 1); k.f(suave([[12, -48], [2, -58], [-16, -66], [-40, -98], [-4, -104], [26, -92], [20, -68], [16, -54]], true, 5), '#e0ae42', { lw: 5, s: .25 }); k.f(suave([[-42, -98], [-14, -108], [26, -94], [4, -84], [-26, -84]], true, 5), '#a8641e', { lw: 4.5 }); for (const q of [-28, -8, 12]) k.l([[6, -58], [q, -86]], 2); }, 0, fx);
const globo = (k, x, y, h) => { const s = h / 100; k.f(suave([[x - 26 * s, y], [x - 20 * s, y - 8 * s], [x + 20 * s, y - 8 * s], [x + 26 * s, y]], true, 4), '#8a4a28', { lw: 5 }); k.f(rect(x - 4 * s, y - 24 * s, 8 * s, 18 * s), '#8a4a28', { lw: 4 }); k.l(eli(x, y - 58 * s, 40 * s, 40 * s, -1.1, 2.1), 9); k.l(eli(x, y - 58 * s, 40 * s, 40 * s, -1.1, 2.1), 4, '#d8a33c'); const p = eli(x, y - 58 * s, 33 * s); k.f(p, '#5fa3b8', { lw: 5 }); k.clip(p, () => { k.f(bulto(x - 12 * s, y - 68 * s, 15 * s, 13 * s, 5, .3, k.r), '#e6c67a', { lw: 2.5 }); k.f(bulto(x + 15 * s, y - 50 * s, 12 * s, 17 * s, 5, .3, k.r), '#d9b25f', { lw: 2.5 }); k.f(bulto(x - 10 * s, y - 38 * s, 8 * s, 9 * s, 5, .3, k.r), '#e6c67a', { lw: 2.5 }); }); k.f(p, null, { lw: 5, s: .3 }); k.f(eli(x - 14 * s, y - 74 * s, 6 * s, 9 * s), 'rgba(255,255,255,.5)', { lw: 0 }); };
const lamp = (k, x, y, h) => { A.torno(k, x, y, h * .62, [[0, .05], [.3, .06], [.5, .2], [.75, .22], [.9, .1], [1, .24]], '#3f7f7a', { bandas: [[.5, .62, '#e0ae42', ['p', '#fff']]] }); const p = []; for (let i = 0; i < 6; i++) p.push(...eli(x + (i - 2.5) * h * .125, y - h * .56, h * .0625, h * .05, 0, Math.PI, 5).reverse()); k.f([[x - h * .375, y - h * .56], ...p, [x + h * .375, y - h * .56], [x + h * .17, y - h], [x - h * .17, y - h]], ['#ffe08a', '#e8824a'], { lw: 5, s: .2 }); for (let i = -2; i < 3; i++) k.l([[x + i * h * .06, y - h], [x + i * h * .125, y - h * .56]], 2.6); k.luz(x, y - h * .74, h * .8, '#ffd27a', .35); };
const candel = (k, x, y, h) => { A.torno(k, x, y, h * .7, [[0, .05], [.2, .05], [.3, .1], [.4, .05], [.8, .06], [.92, .2], [1, .24]], '#e0ae42'); for (const s of [-1, 1]) { k.l([[x, y - h * .5], [x + s * h * .2, y - h * .44], [x + s * h * .28, y - h * .64]], 11, k.ink, 1); k.l([[x, y - h * .5], [x + s * h * .2, y - h * .44], [x + s * h * .28, y - h * .64]], 5, '#e0ae42', 1); } for (const s of [-1, 0, 1]) { const Y = y - h * (s ? .64 : .7); k.f(rect(x + s * h * .28 - h * .07, Y - 5, h * .14, 9), '#e0ae42', { lw: 3.5 }); k.f(rect(x + s * h * .28 - h * .035, Y - h * .26, h * .07, h * .24), '#fdf5df', { lw: 3.5, s: .3 }); k.t(x + s * h * .28, Y - h * .26, x + s * h * .28, Y - h * .31, 2.5); } };
const comoda = (k, x, y, h) => { const w = h * 1.05, m = '#9a5a30'; k.sombraSuelo(x + 20, y, w * .6, 24, .36); for (const s of [-1, 1]) k.f(suave([[x + s * w * .42, y - h * .16], [x + s * w * .5, y - h * .12], [x + s * w * .46, y], [x + s * w * .4, y]], true, 4), osc(m, .2), { lw: 5 }); k.f(suave([[x - w * .48, y - h * .86], [x + w * .48, y - h * .86], [x + w * .52, y - h * .5], [x + w * .46, y - h * .1], [x, y - h * .06], [x - w * .46, y - h * .1], [x - w * .52, y - h * .5]], true, 5), m, { lw: 6, s: .12, man: 5 }); for (let i = 0; i < 3; i++) { const Y = y - h * (.82 - i * .235); k.f(rr(x - w * .43, Y, w * .86, h * .2, 9), cla(m, .09), { lw: 4.5 }); k.f(rr(x - w * .4, Y + h * .025, w * .8, h * .15, 8), cla(m, .16), { lw: 2.4 }); A.veta(k, x - w * .36, Y + 8, w * .72, h * .13, { n: 4 }); for (const s of [-1, 1]) { k.f(eli(x + s * w * .24, Y + h * .09, h * .034), '#e0ae42', { lw: 3.5 }); k.l(eli(x + s * w * .24, Y + h * .105, h * .046, h * .036, 0, Math.PI), 4, '#8a5a18'); } } k.f(rr(x - w * .54, y - h * .92, w * 1.08, h * .075, 8), '#efe3d2', { lw: 5.5, b: .35 }); k.t(x - w * .3, y - h * .89, x + w * .1, y - h * .875, 2, 'rgba(120,80,90,.5)'); A.jarron(k, x - w * .3, y - h * .92, 130); globo(k, x + w * .04, y - h * .92, 150); A.libros(k, x + w * .36, y - h * .92, 110, { n: 4 }); };

// ===================================================================
const [, , dir, ...noms] = process.argv; fs.mkdirSync(dir, { recursive: true });
for (const n of noms.length ? noms : Object.keys(E)) { const t = Date.now(), cv = createCanvas(W, H), c = cv.getContext('2d'); try { E[n](new K(c, 11 + n.length * 7)); } catch (e) { console.log('FALLO', n, e.stack.split('\n').slice(0, 5).join(' | ')); } fs.writeFileSync(`${dir}/${n}.jpg`, cv.toBuffer('image/jpeg', 92)); console.log(n, Date.now() - t, 'ms'); }
