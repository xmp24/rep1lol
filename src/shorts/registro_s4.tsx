import {crearR} from './Rodear';
import F from './s4_fichas.json';
import S_s4us from './s4us.json';
import D_s4us from './s4us_dur.json';
import P_s4us from './s4us_pal.json';
import G_s4us from './rod_s4us.json';
import S_s4id from './s4id.json';
import D_s4id from './s4id_dur.json';
import P_s4id from './s4id_pal.json';
import G_s4id from './rod_s4id.json';
import S_s4br from './s4br.json';
import D_s4br from './s4br_dur.json';
import P_s4br from './s4br_pal.json';
import G_s4br from './rod_s4br.json';
import S_s4ru from './s4ru.json';
import D_s4ru from './s4ru_dur.json';
import P_s4ru from './s4ru_pal.json';
import G_s4ru from './rod_s4ru.json';
import S_s4it from './s4it.json';
import D_s4it from './s4it_dur.json';
import P_s4it from './s4it_pal.json';
import G_s4it from './rod_s4it.json';
import S_s4de from './s4de.json';
import D_s4de from './s4de_dur.json';
import P_s4de from './s4de_pal.json';
import G_s4de from './rod_s4de.json';
import S_s4fr from './s4fr.json';
import D_s4fr from './s4fr_dur.json';
import P_s4fr from './s4fr_pal.json';
import G_s4fr from './rod_s4fr.json';
import S_s4tr from './s4tr.json';
import D_s4tr from './s4tr_dur.json';
import P_s4tr from './s4tr_pal.json';
import G_s4tr from './rod_s4tr.json';
import S_s4pk from './s4pk.json';
import D_s4pk from './s4pk_dur.json';
import P_s4pk from './s4pk_pal.json';
import G_s4pk from './rod_s4pk.json';
import S_s4gb from './s4gb.json';
import D_s4gb from './s4gb_dur.json';
import P_s4gb from './s4gb_pal.json';
import G_s4gb from './rod_s4gb.json';
import S_s4ca from './s4ca.json';
import D_s4ca from './s4ca_dur.json';
import P_s4ca from './s4ca_pal.json';
import G_s4ca from './rod_s4ca.json';
import S_s4au from './s4au.json';
import D_s4au from './s4au_dur.json';
import P_s4au from './s4au_pal.json';
import G_s4au from './rod_s4au.json';
const f = F as any;
export const S4 = {
  s4us: crearR('s4us', S_s4us, D_s4us, P_s4us, G_s4us as any, f.s4us),
  s4id: crearR('s4id', S_s4id, D_s4id, P_s4id, G_s4id as any, f.s4id),
  s4br: crearR('s4br', S_s4br, D_s4br, P_s4br, G_s4br as any, f.s4br),
  s4ru: crearR('s4ru', S_s4ru, D_s4ru, P_s4ru, G_s4ru as any, f.s4ru),
  s4it: crearR('s4it', S_s4it, D_s4it, P_s4it, G_s4it as any, f.s4it),
  s4de: crearR('s4de', S_s4de, D_s4de, P_s4de, G_s4de as any, f.s4de),
  s4fr: crearR('s4fr', S_s4fr, D_s4fr, P_s4fr, G_s4fr as any, f.s4fr),
  s4tr: crearR('s4tr', S_s4tr, D_s4tr, P_s4tr, G_s4tr as any, f.s4tr),
  s4pk: crearR('s4pk', S_s4pk, D_s4pk, P_s4pk, G_s4pk as any, f.s4pk),
  s4gb: crearR('s4gb', S_s4gb, D_s4gb, P_s4gb, G_s4gb as any, f.s4gb),
  s4ca: crearR('s4ca', S_s4ca, D_s4ca, P_s4ca, G_s4ca as any, f.s4ca),
  s4au: crearR('s4au', S_s4au, D_s4au, P_s4au, G_s4au as any, f.s4au),
};
