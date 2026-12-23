import React from 'react';
import {torre} from './Torre';
import F from './s2_fichas.json';
import A0 from './s2_us.json'; import B0 from './s2_us_dur.json'; import C0 from './s2_us_pal.json';
import A1 from './s2_id.json'; import B1 from './s2_id_dur.json'; import C1 from './s2_id_pal.json';
import A2 from './s2_pk.json'; import B2 from './s2_pk_dur.json'; import C2 from './s2_pk_pal.json';
import A3 from './s2_br.json'; import B3 from './s2_br_dur.json'; import C3 from './s2_br_pal.json';
import A4 from './s2_ru.json'; import B4 from './s2_ru_dur.json'; import C4 from './s2_ru_pal.json';
import A5 from './s2_it.json'; import B5 from './s2_it_dur.json'; import C5 from './s2_it_pal.json';
import A6 from './s2_de.json'; import B6 from './s2_de_dur.json'; import C6 from './s2_de_pal.json';
import A7 from './s2_tr.json'; import B7 from './s2_tr_dur.json'; import C7 from './s2_tr_pal.json';
import A8 from './s2_fr.json'; import B8 from './s2_fr_dur.json'; import C8 from './s2_fr_pal.json';
import A9 from './s2_gb.json'; import B9 from './s2_gb_dur.json'; import C9 from './s2_gb_pal.json';
import A10 from './s2_ca.json'; import B10 from './s2_ca_dur.json'; import C10 from './s2_ca_pal.json';
import A11 from './s2_au.json'; import B11 from './s2_au_dur.json'; import C11 from './s2_au_pal.json';
import A12 from './s2_mx.json'; import B12 from './s2_mx_dur.json'; import C12 from './s2_mx_pal.json';
import A13 from './s2_gt.json'; import B13 from './s2_gt_dur.json'; import C13 from './s2_gt_pal.json';
import A14 from './s2_hn.json'; import B14 from './s2_hn_dur.json'; import C14 from './s2_hn_pal.json';
import A15 from './s2_sv.json'; import B15 from './s2_sv_dur.json'; import C15 from './s2_sv_pal.json';
import A16 from './s2_ni.json'; import B16 from './s2_ni_dur.json'; import C16 from './s2_ni_pal.json';
import A17 from './s2_cr.json'; import B17 from './s2_cr_dur.json'; import C17 from './s2_cr_pal.json';
import A18 from './s2_pa.json'; import B18 from './s2_pa_dur.json'; import C18 from './s2_pa_pal.json';
import A19 from './s2_cu.json'; import B19 from './s2_cu_dur.json'; import C19 from './s2_cu_pal.json';
import A20 from './s2_do.json'; import B20 from './s2_do_dur.json'; import C20 from './s2_do_pal.json';
import A21 from './s2_co.json'; import B21 from './s2_co_dur.json'; import C21 from './s2_co_pal.json';
import A22 from './s2_ve.json'; import B22 from './s2_ve_dur.json'; import C22 from './s2_ve_pal.json';
import A23 from './s2_ec.json'; import B23 from './s2_ec_dur.json'; import C23 from './s2_ec_pal.json';
import A24 from './s2_pe.json'; import B24 from './s2_pe_dur.json'; import C24 from './s2_pe_pal.json';
import A25 from './s2_bo.json'; import B25 from './s2_bo_dur.json'; import C25 from './s2_bo_pal.json';
import A26 from './s2_cl.json'; import B26 from './s2_cl_dur.json'; import C26 from './s2_cl_pal.json';
import A27 from './s2_ar.json'; import B27 from './s2_ar_dur.json'; import C27 from './s2_ar_pal.json';
import A28 from './s2_uy.json'; import B28 from './s2_uy_dur.json'; import C28 from './s2_uy_pal.json';
import A29 from './s2_py.json'; import B29 from './s2_py_dur.json'; import C29 from './s2_py_pal.json';
import A30 from './s2_bre.json'; import B30 from './s2_bre_dur.json'; import C30 from './s2_bre_pal.json';
import {trozos} from './Trozos';
import F3 from './s3_fichas.json';
import T0 from './s3_us.json'; import U0 from './s3_us_dur.json'; import V0 from './s3_us_pal.json'; import W0 from './s3_us_geo.json';
import T1 from './s3_id.json'; import U1 from './s3_id_dur.json'; import V1 from './s3_id_pal.json'; import W1 from './s3_id_geo.json';
import T2 from './s3_pk.json'; import U2 from './s3_pk_dur.json'; import V2 from './s3_pk_pal.json'; import W2 from './s3_pk_geo.json';
import T3 from './s3_br.json'; import U3 from './s3_br_dur.json'; import V3 from './s3_br_pal.json'; import W3 from './s3_br_geo.json';
import T4 from './s3_ru.json'; import U4 from './s3_ru_dur.json'; import V4 from './s3_ru_pal.json'; import W4 from './s3_ru_geo.json';
import T5 from './s3_it.json'; import U5 from './s3_it_dur.json'; import V5 from './s3_it_pal.json'; import W5 from './s3_it_geo.json';
import T6 from './s3_de.json'; import U6 from './s3_de_dur.json'; import V6 from './s3_de_pal.json'; import W6 from './s3_de_geo.json';
import T7 from './s3_tr.json'; import U7 from './s3_tr_dur.json'; import V7 from './s3_tr_pal.json'; import W7 from './s3_tr_geo.json';
import T8 from './s3_fr.json'; import U8 from './s3_fr_dur.json'; import V8 from './s3_fr_pal.json'; import W8 from './s3_fr_geo.json';
import T9 from './s3_gb.json'; import U9 from './s3_gb_dur.json'; import V9 from './s3_gb_pal.json'; import W9 from './s3_gb_geo.json';
import T10 from './s3_ca.json'; import U10 from './s3_ca_dur.json'; import V10 from './s3_ca_pal.json'; import W10 from './s3_ca_geo.json';
import T11 from './s3_au.json'; import U11 from './s3_au_dur.json'; import V11 from './s3_au_pal.json'; import W11 from './s3_au_geo.json';
import T12 from './s3_mx.json'; import U12 from './s3_mx_dur.json'; import V12 from './s3_mx_pal.json'; import W12 from './s3_mx_geo.json';
import T13 from './s3_gt.json'; import U13 from './s3_gt_dur.json'; import V13 from './s3_gt_pal.json'; import W13 from './s3_gt_geo.json';
import T14 from './s3_hn.json'; import U14 from './s3_hn_dur.json'; import V14 from './s3_hn_pal.json'; import W14 from './s3_hn_geo.json';
import T15 from './s3_sv.json'; import U15 from './s3_sv_dur.json'; import V15 from './s3_sv_pal.json'; import W15 from './s3_sv_geo.json';
import T16 from './s3_ni.json'; import U16 from './s3_ni_dur.json'; import V16 from './s3_ni_pal.json'; import W16 from './s3_ni_geo.json';
import T17 from './s3_cr.json'; import U17 from './s3_cr_dur.json'; import V17 from './s3_cr_pal.json'; import W17 from './s3_cr_geo.json';
import T18 from './s3_pa.json'; import U18 from './s3_pa_dur.json'; import V18 from './s3_pa_pal.json'; import W18 from './s3_pa_geo.json';
import T19 from './s3_cu.json'; import U19 from './s3_cu_dur.json'; import V19 from './s3_cu_pal.json'; import W19 from './s3_cu_geo.json';
import T20 from './s3_do.json'; import U20 from './s3_do_dur.json'; import V20 from './s3_do_pal.json'; import W20 from './s3_do_geo.json';
import T21 from './s3_co.json'; import U21 from './s3_co_dur.json'; import V21 from './s3_co_pal.json'; import W21 from './s3_co_geo.json';
import T22 from './s3_ve.json'; import U22 from './s3_ve_dur.json'; import V22 from './s3_ve_pal.json'; import W22 from './s3_ve_geo.json';
import T23 from './s3_ec.json'; import U23 from './s3_ec_dur.json'; import V23 from './s3_ec_pal.json'; import W23 from './s3_ec_geo.json';
import T24 from './s3_pe.json'; import U24 from './s3_pe_dur.json'; import V24 from './s3_pe_pal.json'; import W24 from './s3_pe_geo.json';
import T25 from './s3_bo.json'; import U25 from './s3_bo_dur.json'; import V25 from './s3_bo_pal.json'; import W25 from './s3_bo_geo.json';
import T26 from './s3_cl.json'; import U26 from './s3_cl_dur.json'; import V26 from './s3_cl_pal.json'; import W26 from './s3_cl_geo.json';
import T27 from './s3_ar.json'; import U27 from './s3_ar_dur.json'; import V27 from './s3_ar_pal.json'; import W27 from './s3_ar_geo.json';
import T28 from './s3_uy.json'; import U28 from './s3_uy_dur.json'; import V28 from './s3_uy_pal.json'; import W28 from './s3_uy_geo.json';
import T29 from './s3_py.json'; import U29 from './s3_py_dur.json'; import V29 from './s3_py_pal.json'; import W29 from './s3_py_geo.json';
import T30 from './s3_bre.json'; import U30 from './s3_bre_dur.json'; import V30 from './s3_bre_pal.json'; import W30 from './s3_bre_geo.json';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  S2us: torre({SN: 's2_us', ...(F as any).s2_us, S: A0, D: B0, P: C0}),
  S2id: torre({SN: 's2_id', ...(F as any).s2_id, S: A1, D: B1, P: C1}),
  S2pk: torre({SN: 's2_pk', ...(F as any).s2_pk, S: A2, D: B2, P: C2}),
  S2br: torre({SN: 's2_br', ...(F as any).s2_br, S: A3, D: B3, P: C3}),
  S2ru: torre({SN: 's2_ru', ...(F as any).s2_ru, S: A4, D: B4, P: C4}),
  S2it: torre({SN: 's2_it', ...(F as any).s2_it, S: A5, D: B5, P: C5}),
  S2de: torre({SN: 's2_de', ...(F as any).s2_de, S: A6, D: B6, P: C6}),
  S2tr: torre({SN: 's2_tr', ...(F as any).s2_tr, S: A7, D: B7, P: C7}),
  S2fr: torre({SN: 's2_fr', ...(F as any).s2_fr, S: A8, D: B8, P: C8}),
  S2gb: torre({SN: 's2_gb', ...(F as any).s2_gb, S: A9, D: B9, P: C9}),
  S2ca: torre({SN: 's2_ca', ...(F as any).s2_ca, S: A10, D: B10, P: C10}),
  S2au: torre({SN: 's2_au', ...(F as any).s2_au, S: A11, D: B11, P: C11}),
  S2mx: torre({SN: 's2_mx', ...(F as any).s2_mx, S: A12, D: B12, P: C12}),
  S2gt: torre({SN: 's2_gt', ...(F as any).s2_gt, S: A13, D: B13, P: C13}),
  S2hn: torre({SN: 's2_hn', ...(F as any).s2_hn, S: A14, D: B14, P: C14}),
  S2sv: torre({SN: 's2_sv', ...(F as any).s2_sv, S: A15, D: B15, P: C15}),
  S2ni: torre({SN: 's2_ni', ...(F as any).s2_ni, S: A16, D: B16, P: C16}),
  S2cr: torre({SN: 's2_cr', ...(F as any).s2_cr, S: A17, D: B17, P: C17}),
  S2pa: torre({SN: 's2_pa', ...(F as any).s2_pa, S: A18, D: B18, P: C18}),
  S2cu: torre({SN: 's2_cu', ...(F as any).s2_cu, S: A19, D: B19, P: C19}),
  S2do: torre({SN: 's2_do', ...(F as any).s2_do, S: A20, D: B20, P: C20}),
  S2co: torre({SN: 's2_co', ...(F as any).s2_co, S: A21, D: B21, P: C21}),
  S2ve: torre({SN: 's2_ve', ...(F as any).s2_ve, S: A22, D: B22, P: C22}),
  S2ec: torre({SN: 's2_ec', ...(F as any).s2_ec, S: A23, D: B23, P: C23}),
  S2pe: torre({SN: 's2_pe', ...(F as any).s2_pe, S: A24, D: B24, P: C24}),
  S2bo: torre({SN: 's2_bo', ...(F as any).s2_bo, S: A25, D: B25, P: C25}),
  S2cl: torre({SN: 's2_cl', ...(F as any).s2_cl, S: A26, D: B26, P: C26}),
  S2ar: torre({SN: 's2_ar', ...(F as any).s2_ar, S: A27, D: B27, P: C27}),
  S2uy: torre({SN: 's2_uy', ...(F as any).s2_uy, S: A28, D: B28, P: C28}),
  S2py: torre({SN: 's2_py', ...(F as any).s2_py, S: A29, D: B29, P: C29}),
  S2bre: torre({SN: 's2_bre', ...(F as any).s2_bre, S: A30, D: B30, P: C30}),
  S3us: trozos({SN: 's3_us', ...(F3 as any).s3_us, S: T0, D: U0, P: V0, G: W0}),
  S3id: trozos({SN: 's3_id', ...(F3 as any).s3_id, S: T1, D: U1, P: V1, G: W1}),
  S3pk: trozos({SN: 's3_pk', ...(F3 as any).s3_pk, S: T2, D: U2, P: V2, G: W2}),
  S3br: trozos({SN: 's3_br', ...(F3 as any).s3_br, S: T3, D: U3, P: V3, G: W3}),
  S3ru: trozos({SN: 's3_ru', ...(F3 as any).s3_ru, S: T4, D: U4, P: V4, G: W4}),
  S3it: trozos({SN: 's3_it', ...(F3 as any).s3_it, S: T5, D: U5, P: V5, G: W5}),
  S3de: trozos({SN: 's3_de', ...(F3 as any).s3_de, S: T6, D: U6, P: V6, G: W6}),
  S3tr: trozos({SN: 's3_tr', ...(F3 as any).s3_tr, S: T7, D: U7, P: V7, G: W7}),
  S3fr: trozos({SN: 's3_fr', ...(F3 as any).s3_fr, S: T8, D: U8, P: V8, G: W8}),
  S3gb: trozos({SN: 's3_gb', ...(F3 as any).s3_gb, S: T9, D: U9, P: V9, G: W9}),
  S3ca: trozos({SN: 's3_ca', ...(F3 as any).s3_ca, S: T10, D: U10, P: V10, G: W10}),
  S3au: trozos({SN: 's3_au', ...(F3 as any).s3_au, S: T11, D: U11, P: V11, G: W11}),
  S3mx: trozos({SN: 's3_mx', ...(F3 as any).s3_mx, S: T12, D: U12, P: V12, G: W12}),
  S3gt: trozos({SN: 's3_gt', ...(F3 as any).s3_gt, S: T13, D: U13, P: V13, G: W13}),
  S3hn: trozos({SN: 's3_hn', ...(F3 as any).s3_hn, S: T14, D: U14, P: V14, G: W14}),
  S3sv: trozos({SN: 's3_sv', ...(F3 as any).s3_sv, S: T15, D: U15, P: V15, G: W15}),
  S3ni: trozos({SN: 's3_ni', ...(F3 as any).s3_ni, S: T16, D: U16, P: V16, G: W16}),
  S3cr: trozos({SN: 's3_cr', ...(F3 as any).s3_cr, S: T17, D: U17, P: V17, G: W17}),
  S3pa: trozos({SN: 's3_pa', ...(F3 as any).s3_pa, S: T18, D: U18, P: V18, G: W18}),
  S3cu: trozos({SN: 's3_cu', ...(F3 as any).s3_cu, S: T19, D: U19, P: V19, G: W19}),
  S3do: trozos({SN: 's3_do', ...(F3 as any).s3_do, S: T20, D: U20, P: V20, G: W20}),
  S3co: trozos({SN: 's3_co', ...(F3 as any).s3_co, S: T21, D: U21, P: V21, G: W21}),
  S3ve: trozos({SN: 's3_ve', ...(F3 as any).s3_ve, S: T22, D: U22, P: V22, G: W22}),
  S3ec: trozos({SN: 's3_ec', ...(F3 as any).s3_ec, S: T23, D: U23, P: V23, G: W23}),
  S3pe: trozos({SN: 's3_pe', ...(F3 as any).s3_pe, S: T24, D: U24, P: V24, G: W24}),
  S3bo: trozos({SN: 's3_bo', ...(F3 as any).s3_bo, S: T25, D: U25, P: V25, G: W25}),
  S3cl: trozos({SN: 's3_cl', ...(F3 as any).s3_cl, S: T26, D: U26, P: V26, G: W26}),
  S3ar: trozos({SN: 's3_ar', ...(F3 as any).s3_ar, S: T27, D: U27, P: V27, G: W27}),
  S3uy: trozos({SN: 's3_uy', ...(F3 as any).s3_uy, S: T28, D: U28, P: V28, G: W28}),
  S3py: trozos({SN: 's3_py', ...(F3 as any).s3_py, S: T29, D: U29, P: V29, G: W29}),
  S3bre: trozos({SN: 's3_bre', ...(F3 as any).s3_bre, S: T30, D: U30, P: V30, G: W30}),
};
