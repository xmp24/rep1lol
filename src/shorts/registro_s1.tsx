import {crearV} from './Vuelta';
import F from './s1_fichas.json';
import S_s1id from './s1id.json';
import D_s1id from './s1id_dur.json';
import P_s1id from './s1id_pal.json';
import S_s1us from './s1us.json';
import D_s1us from './s1us_dur.json';
import P_s1us from './s1us_pal.json';
import S_s1br from './s1br.json';
import D_s1br from './s1br_dur.json';
import P_s1br from './s1br_pal.json';
import S_s1ru from './s1ru.json';
import D_s1ru from './s1ru_dur.json';
import P_s1ru from './s1ru_pal.json';
import S_s1it from './s1it.json';
import D_s1it from './s1it_dur.json';
import P_s1it from './s1it_pal.json';
import S_s1de from './s1de.json';
import D_s1de from './s1de_dur.json';
import P_s1de from './s1de_pal.json';
import S_s1fr from './s1fr.json';
import D_s1fr from './s1fr_dur.json';
import P_s1fr from './s1fr_pal.json';
import S_s1tr from './s1tr.json';
import D_s1tr from './s1tr_dur.json';
import P_s1tr from './s1tr_pal.json';
import S_s1pk from './s1pk.json';
import D_s1pk from './s1pk_dur.json';
import P_s1pk from './s1pk_pal.json';
import S_s1gb from './s1gb.json';
import D_s1gb from './s1gb_dur.json';
import P_s1gb from './s1gb_pal.json';
import S_s1ca from './s1ca.json';
import D_s1ca from './s1ca_dur.json';
import P_s1ca from './s1ca_pal.json';
import S_s1au from './s1au.json';
import D_s1au from './s1au_dur.json';
import P_s1au from './s1au_pal.json';
import S_s1mx from './s1mx.json';
import D_s1mx from './s1mx_dur.json';
import P_s1mx from './s1mx_pal.json';
import S_s1gt from './s1gt.json';
import D_s1gt from './s1gt_dur.json';
import P_s1gt from './s1gt_pal.json';
import S_s1hn from './s1hn.json';
import D_s1hn from './s1hn_dur.json';
import P_s1hn from './s1hn_pal.json';
import S_s1sv from './s1sv.json';
import D_s1sv from './s1sv_dur.json';
import P_s1sv from './s1sv_pal.json';
import S_s1ni from './s1ni.json';
import D_s1ni from './s1ni_dur.json';
import P_s1ni from './s1ni_pal.json';
import S_s1cr from './s1cr.json';
import D_s1cr from './s1cr_dur.json';
import P_s1cr from './s1cr_pal.json';
import S_s1pa from './s1pa.json';
import D_s1pa from './s1pa_dur.json';
import P_s1pa from './s1pa_pal.json';
import S_s1cu from './s1cu.json';
import D_s1cu from './s1cu_dur.json';
import P_s1cu from './s1cu_pal.json';
import S_s1do from './s1do.json';
import D_s1do from './s1do_dur.json';
import P_s1do from './s1do_pal.json';
import S_s1co from './s1co.json';
import D_s1co from './s1co_dur.json';
import P_s1co from './s1co_pal.json';
import S_s1ve from './s1ve.json';
import D_s1ve from './s1ve_dur.json';
import P_s1ve from './s1ve_pal.json';
import S_s1ec from './s1ec.json';
import D_s1ec from './s1ec_dur.json';
import P_s1ec from './s1ec_pal.json';
import S_s1pe from './s1pe.json';
import D_s1pe from './s1pe_dur.json';
import P_s1pe from './s1pe_pal.json';
import S_s1bo from './s1bo.json';
import D_s1bo from './s1bo_dur.json';
import P_s1bo from './s1bo_pal.json';
import S_s1cl from './s1cl.json';
import D_s1cl from './s1cl_dur.json';
import P_s1cl from './s1cl_pal.json';
import S_s1ar from './s1ar.json';
import D_s1ar from './s1ar_dur.json';
import P_s1ar from './s1ar_pal.json';
import S_s1uy from './s1uy.json';
import D_s1uy from './s1uy_dur.json';
import P_s1uy from './s1uy_pal.json';
import S_s1py from './s1py.json';
import D_s1py from './s1py_dur.json';
import P_s1py from './s1py_pal.json';
import S_s1bres from './s1bres.json';
import D_s1bres from './s1bres_dur.json';
import P_s1bres from './s1bres_pal.json';
import S_s1es from './s1es.json';
import D_s1es from './s1es_dur.json';
import P_s1es from './s1es_pal.json';
const f = F as any;
export const S1 = {
  s1id: crearV('s1id', S_s1id, D_s1id, P_s1id, f.s1id),
  s1us: crearV('s1us', S_s1us, D_s1us, P_s1us, f.s1us),
  s1br: crearV('s1br', S_s1br, D_s1br, P_s1br, f.s1br),
  s1ru: crearV('s1ru', S_s1ru, D_s1ru, P_s1ru, f.s1ru),
  s1it: crearV('s1it', S_s1it, D_s1it, P_s1it, f.s1it),
  s1de: crearV('s1de', S_s1de, D_s1de, P_s1de, f.s1de),
  s1fr: crearV('s1fr', S_s1fr, D_s1fr, P_s1fr, f.s1fr),
  s1tr: crearV('s1tr', S_s1tr, D_s1tr, P_s1tr, f.s1tr),
  s1pk: crearV('s1pk', S_s1pk, D_s1pk, P_s1pk, f.s1pk),
  s1gb: crearV('s1gb', S_s1gb, D_s1gb, P_s1gb, f.s1gb),
  s1ca: crearV('s1ca', S_s1ca, D_s1ca, P_s1ca, f.s1ca),
  s1au: crearV('s1au', S_s1au, D_s1au, P_s1au, f.s1au),
  s1mx: crearV('s1mx', S_s1mx, D_s1mx, P_s1mx, f.s1mx),
  s1gt: crearV('s1gt', S_s1gt, D_s1gt, P_s1gt, f.s1gt),
  s1hn: crearV('s1hn', S_s1hn, D_s1hn, P_s1hn, f.s1hn),
  s1sv: crearV('s1sv', S_s1sv, D_s1sv, P_s1sv, f.s1sv),
  s1ni: crearV('s1ni', S_s1ni, D_s1ni, P_s1ni, f.s1ni),
  s1cr: crearV('s1cr', S_s1cr, D_s1cr, P_s1cr, f.s1cr),
  s1pa: crearV('s1pa', S_s1pa, D_s1pa, P_s1pa, f.s1pa),
  s1cu: crearV('s1cu', S_s1cu, D_s1cu, P_s1cu, f.s1cu),
  s1do: crearV('s1do', S_s1do, D_s1do, P_s1do, f.s1do),
  s1co: crearV('s1co', S_s1co, D_s1co, P_s1co, f.s1co),
  s1ve: crearV('s1ve', S_s1ve, D_s1ve, P_s1ve, f.s1ve),
  s1ec: crearV('s1ec', S_s1ec, D_s1ec, P_s1ec, f.s1ec),
  s1pe: crearV('s1pe', S_s1pe, D_s1pe, P_s1pe, f.s1pe),
  s1bo: crearV('s1bo', S_s1bo, D_s1bo, P_s1bo, f.s1bo),
  s1cl: crearV('s1cl', S_s1cl, D_s1cl, P_s1cl, f.s1cl),
  s1ar: crearV('s1ar', S_s1ar, D_s1ar, P_s1ar, f.s1ar),
  s1uy: crearV('s1uy', S_s1uy, D_s1uy, P_s1uy, f.s1uy),
  s1py: crearV('s1py', S_s1py, D_s1py, P_s1py, f.s1py),
  s1bres: crearV('s1bres', S_s1bres, D_s1bres, P_s1bres, f.s1bres),
  s1es: crearV('s1es', S_s1es, D_s1es, P_s1es, f.s1es),
};
