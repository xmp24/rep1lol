// ShortN1-in, ShortN2-us… Para otro país: guion + voz + geo + cfg y una línea aquí.
import {desaparece} from './N1';
import {regresan} from './N2';
import S1 from './N1_in.json'; import D1 from './N1_in_dur.json'; import P1 from './N1_in_pal.json'; import G1 from './N1_in_geo.json'; import C1 from './n1_in_cfg.json';
import S2 from './N2_us.json'; import D2 from './N2_us_dur.json'; import P2 from './N2_us_pal.json'; import G2 from './N2_us_geo.json'; import C2 from './n2_us_cfg.json';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  'N1-in': desaparece('N1_in', C1, S1, D1, P1, G1),
  'N2-us': regresan('N2_us', C2, S2, D2, P2, G2),
};
