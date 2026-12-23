// ShortN1_in, ShortN2_us… Para otro país: guion + voz + geo + cfg y una línea aquí.
import {desaparece} from './N1';
import S1 from './N1_in.json'; import D1 from './N1_in_dur.json'; import P1 from './N1_in_pal.json'; import G1 from './N1_in_geo.json'; import C1 from './n1_in_cfg.json';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  'N1-in': desaparece('N1_in', C1, S1, D1, P1, G1),
};
