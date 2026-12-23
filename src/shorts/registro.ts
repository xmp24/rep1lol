import {torre} from './Torre';
import S2 from './s2_in.json'; import D2 from './s2_in_dur.json'; import P2 from './s2_in_pal.json';
import {trozos} from './Trozos';
import S3 from './s3_in.json'; import D3 from './s3_in_dur.json'; import P3 from './s3_in_pal.json'; import G3 from './s3_in_geo.json';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  S2in: torre({SN: 's2_in', iso: 'in', nombre: 'INDIA', gent: 'Indians', pop: 1476625576, alt: 1.6085, lon: 79, lat: 22, col: ['#ff9933', '#ffffff', '#2f9e44'], txt: '', rival: 'cn', S: S2, D: D2, P: P2, meta: 'venus', w: {eiffel: 4, everest: 3, karman: 1, iss: 4, max: 4, target: 4, nMeta: 16}}),
  S3in: trozos({SN: 's3_in', iso: 'in', nombre: 'INDIA', casa: 'as', col: '#e07b1e', S: S3, D: D3, P: P3, G: G3, conts: [
    {k: 'sa', linea: 'sa', nombre: 'S. AMERICA', rompe: 2, nLinea: 'sa', nW: 5, dichos: [['co', 'sa', 3], ['ve', 'sa', 4]]},
    {k: 'na', linea: 'na', nombre: 'N. AMERICA', rompe: 1, nLinea: 'na', nW: 9, dichos: [['mx', 'na', 2], ['pa', 'na', 8]]},
    {k: 'as', linea: 'as', nombre: 'ASIA', rompe: 1, nLinea: 'as', nW: 5, dichos: [['tm', 'as', 2], ['lb', 'as', 4]]},
    {k: 'af', linea: 'af', nombre: 'AFRICA', rompe: 1, nLinea: 'af', nW: 5, dichos: [['sn', 'af', 2], ['ga', 'af', 4]]},
    {k: 'eu', linea: 'eu', nombre: 'EUROPE', rompe: 3, nLinea: 'eu3', nW: 0, dichos: [['de', 'eu2', 0], ['fr', 'eu2', 1], ['it', 'eu2', 2], ['pl', 'eu2', 3], ['gr', 'eu2', 4]]},
    {k: 'oc', linea: 'oc', nombre: 'OCEANIA', rompe: 0, nLinea: 'oc', nW: 1}]}),
};
