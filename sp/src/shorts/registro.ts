// Generado por tools/registro.py
import {desaparece} from './N1';
import {desapareceG} from './N1g';
import {regresan} from './N2';
import SN1gt from './N1_gt.json'; import DN1gt from './N1_gt_dur.json'; import PN1gt from './N1_gt_pal.json'; import GN1gt from './N1_gt_geo.json'; import CN1gt from './N1_gt_cfg.json';
import SN1hn from './N1_hn.json'; import DN1hn from './N1_hn_dur.json'; import PN1hn from './N1_hn_pal.json'; import GN1hn from './N1_hn_geo.json'; import CN1hn from './N1_hn_cfg.json';
import SN1in from './N1_in.json'; import DN1in from './N1_in_dur.json'; import PN1in from './N1_in_pal.json'; import GN1in from './N1_in_geo.json'; import CN1in from './n1_in_cfg.json';
import SN1mx from './N1_mx.json'; import DN1mx from './N1_mx_dur.json'; import PN1mx from './N1_mx_pal.json'; import GN1mx from './N1_mx_geo.json'; import CN1mx from './N1_mx_cfg.json';
import SN1sv from './N1_sv.json'; import DN1sv from './N1_sv_dur.json'; import PN1sv from './N1_sv_pal.json'; import GN1sv from './N1_sv_geo.json'; import CN1sv from './N1_sv_cfg.json';
import SN2us from './N2_us.json'; import DN2us from './N2_us_dur.json'; import PN2us from './N2_us_pal.json'; import GN2us from './N2_us_geo.json'; import CN2us from './n2_us_cfg.json';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  'N1-gt': desapareceG('N1_gt', CN1gt, SN1gt, DN1gt, PN1gt, GN1gt),
  'N1-hn': desapareceG('N1_hn', CN1hn, SN1hn, DN1hn, PN1hn, GN1hn),
  'N1-in': desaparece('N1_in', CN1in, SN1in, DN1in, PN1in, GN1in),
  'N1-mx': desapareceG('N1_mx', CN1mx, SN1mx, DN1mx, PN1mx, GN1mx),
  'N1-sv': desapareceG('N1_sv', CN1sv, SN1sv, DN1sv, PN1sv, GN1sv),
  'N2-us': regresan('N2_us', CN2us, SN2us, DN2us, PN2us, GN2us),
};
