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
};
