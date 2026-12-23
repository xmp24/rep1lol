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
};
