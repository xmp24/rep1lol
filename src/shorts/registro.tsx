import React from 'react';
import {ORO} from './kit';
import {S1} from './registro_s1';
import {crearR} from './Rodear';
import A4 from './s4in.json';
import B4 from './s4in_dur.json';
import C4 from './s4in_pal.json';
import G4 from './rod_in.json';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  ...S1,
  s4in: crearR('s4in', A4, B4, C4, G4 as any, {cod: 'in', titulo: <>HOW MANY COUNTRIES<br />TO SURROUND <ORO tam={116}>INDIA?</ORO></>, pide: 'WHO IS NEXT? 👇', intento: 'TRY', anillo: 'ring', cerrado: 'CLOSED!',
    intentos: [[{c: 'ru', n: 'RUSSIA', frase: 'a2', palabra: 0}], [{c: 'us', n: 'USA', frase: 'a4', palabra: 0}, {c: 'ca', n: 'CANADA', frase: 'a4', palabra: 2}],
      [{c: 'pk', n: 'PAKISTAN', frase: 'a6', palabra: 2}, {c: 'cn', n: 'CHINA', frase: 'a6', palabra: 3}, {c: 'np', n: 'NEPAL', frase: 'a6', palabra: 4}, {c: 'bt', n: 'BHUTAN', frase: 'a6', palabra: 5}, {c: 'bd', n: 'BANGLADESH', frase: 'a6', palabra: 6}, {c: 'mm', n: 'MYANMAR', frase: 'a6', palabra: 7}, {c: 'lu', n: 'LUXEMBOURG', frase: 'a9', palabra: 0}, {c: 'lk', n: 'SRI LANKA', frase: 'a11', palabra: 5, echa: 'lu', desde: [900, 2200], dur: 0.35}]],
    carteles: [[0, 'a2', 2], [1, 'a4', 4], [2, 'a7', 0]], zoom: 'a8', mete: 'a9', suelta: 'a11', cierra: 'a12', escapa: 'a13', pregunta: 'a14', caras: [['a1', 'miedo'], ['a3', 'risa'], ['a4', 'nervioso'], ['a5', 'chulo'], ['a6', 'duda'], ['a7', 'miedo'], ['a11', 'feliz'], ['a12', 'grito'], ['a13', 'feliz'], ['a14', 'nervioso']]}),
};
