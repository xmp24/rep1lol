// Generado por tools/registro.py
import {desaparece} from './N1';
import {desapareceG} from './N1g';
import {regresan} from './N2';
import SN1au from './N1_au.json'; import DN1au from './N1_au_dur.json'; import PN1au from './N1_au_pal.json'; import GN1au from './N1_au_geo.json'; import CN1au from './N1_au_cfg.json';
import SN1br from './N1_br.json'; import DN1br from './N1_br_dur.json'; import PN1br from './N1_br_pal.json'; import GN1br from './N1_br_geo.json'; import CN1br from './N1_br_cfg.json';
import SN1ca from './N1_ca.json'; import DN1ca from './N1_ca_dur.json'; import PN1ca from './N1_ca_pal.json'; import GN1ca from './N1_ca_geo.json'; import CN1ca from './N1_ca_cfg.json';
import SN1de from './N1_de.json'; import DN1de from './N1_de_dur.json'; import PN1de from './N1_de_pal.json'; import GN1de from './N1_de_geo.json'; import CN1de from './N1_de_cfg.json';
import SN1fr from './N1_fr.json'; import DN1fr from './N1_fr_dur.json'; import PN1fr from './N1_fr_pal.json'; import GN1fr from './N1_fr_geo.json'; import CN1fr from './N1_fr_cfg.json';
import SN1gb from './N1_gb.json'; import DN1gb from './N1_gb_dur.json'; import PN1gb from './N1_gb_pal.json'; import GN1gb from './N1_gb_geo.json'; import CN1gb from './N1_gb_cfg.json';
import SN1gt from './N1_gt.json'; import DN1gt from './N1_gt_dur.json'; import PN1gt from './N1_gt_pal.json'; import GN1gt from './N1_gt_geo.json'; import CN1gt from './N1_gt_cfg.json';
import SN1hn from './N1_hn.json'; import DN1hn from './N1_hn_dur.json'; import PN1hn from './N1_hn_pal.json'; import GN1hn from './N1_hn_geo.json'; import CN1hn from './N1_hn_cfg.json';
import SN1id from './N1_id.json'; import DN1id from './N1_id_dur.json'; import PN1id from './N1_id_pal.json'; import GN1id from './N1_id_geo.json'; import CN1id from './N1_id_cfg.json';
import SN1in from './N1_in.json'; import DN1in from './N1_in_dur.json'; import PN1in from './N1_in_pal.json'; import GN1in from './N1_in_geo.json'; import CN1in from './n1_in_cfg.json';
import SN1it from './N1_it.json'; import DN1it from './N1_it_dur.json'; import PN1it from './N1_it_pal.json'; import GN1it from './N1_it_geo.json'; import CN1it from './N1_it_cfg.json';
import SN1mx from './N1_mx.json'; import DN1mx from './N1_mx_dur.json'; import PN1mx from './N1_mx_pal.json'; import GN1mx from './N1_mx_geo.json'; import CN1mx from './N1_mx_cfg.json';
import SN1pk from './N1_pk.json'; import DN1pk from './N1_pk_dur.json'; import PN1pk from './N1_pk_pal.json'; import GN1pk from './N1_pk_geo.json'; import CN1pk from './N1_pk_cfg.json';
import SN1ru from './N1_ru.json'; import DN1ru from './N1_ru_dur.json'; import PN1ru from './N1_ru_pal.json'; import GN1ru from './N1_ru_geo.json'; import CN1ru from './N1_ru_cfg.json';
import SN1sv from './N1_sv.json'; import DN1sv from './N1_sv_dur.json'; import PN1sv from './N1_sv_pal.json'; import GN1sv from './N1_sv_geo.json'; import CN1sv from './N1_sv_cfg.json';
import SN1tr from './N1_tr.json'; import DN1tr from './N1_tr_dur.json'; import PN1tr from './N1_tr_pal.json'; import GN1tr from './N1_tr_geo.json'; import CN1tr from './N1_tr_cfg.json';
import SN1us from './N1_us.json'; import DN1us from './N1_us_dur.json'; import PN1us from './N1_us_pal.json'; import GN1us from './N1_us_geo.json'; import CN1us from './N1_us_cfg.json';
import SN2us from './N2_us.json'; import DN2us from './N2_us_dur.json'; import PN2us from './N2_us_pal.json'; import GN2us from './N2_us_geo.json'; import CN2us from './n2_us_cfg.json';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  'N1-au': desapareceG('N1_au', CN1au, SN1au, DN1au, PN1au, GN1au),
  'N1-br': desapareceG('N1_br', CN1br, SN1br, DN1br, PN1br, GN1br),
  'N1-ca': desapareceG('N1_ca', CN1ca, SN1ca, DN1ca, PN1ca, GN1ca),
  'N1-de': desapareceG('N1_de', CN1de, SN1de, DN1de, PN1de, GN1de),
  'N1-fr': desapareceG('N1_fr', CN1fr, SN1fr, DN1fr, PN1fr, GN1fr),
  'N1-gb': desapareceG('N1_gb', CN1gb, SN1gb, DN1gb, PN1gb, GN1gb),
  'N1-gt': desapareceG('N1_gt', CN1gt, SN1gt, DN1gt, PN1gt, GN1gt),
  'N1-hn': desapareceG('N1_hn', CN1hn, SN1hn, DN1hn, PN1hn, GN1hn),
  'N1-id': desapareceG('N1_id', CN1id, SN1id, DN1id, PN1id, GN1id),
  'N1-in': desaparece('N1_in', CN1in, SN1in, DN1in, PN1in, GN1in),
  'N1-it': desapareceG('N1_it', CN1it, SN1it, DN1it, PN1it, GN1it),
  'N1-mx': desapareceG('N1_mx', CN1mx, SN1mx, DN1mx, PN1mx, GN1mx),
  'N1-pk': desapareceG('N1_pk', CN1pk, SN1pk, DN1pk, PN1pk, GN1pk),
  'N1-ru': desapareceG('N1_ru', CN1ru, SN1ru, DN1ru, PN1ru, GN1ru),
  'N1-sv': desapareceG('N1_sv', CN1sv, SN1sv, DN1sv, PN1sv, GN1sv),
  'N1-tr': desapareceG('N1_tr', CN1tr, SN1tr, DN1tr, PN1tr, GN1tr),
  'N1-us': desapareceG('N1_us', CN1us, SN1us, DN1us, PN1us, GN1us),
  'N2-us': regresan('N2_us', CN2us, SN2us, DN2us, PN2us, GN2us),
};
