import {torre} from './Torre';
import S2 from './s2_in.json'; import D2 from './s2_in_dur.json'; import P2 from './s2_in_pal.json';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  S2in: torre({SN: 's2_in', iso: 'in', nombre: 'INDIA', gent: 'Indians', pop: 1476625576, alt: 1.6085, lon: 79, lat: 22, col: ['#ff9933', '#ffffff', '#2f9e44'], txt: '', rival: 'cn', S: S2, D: D2, P: P2, meta: 'venus', w: {eiffel: 4, everest: 3, karman: 1, iss: 4, max: 4, target: 4, nMeta: 16}}),
};
