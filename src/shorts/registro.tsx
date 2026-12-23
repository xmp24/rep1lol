import React from 'react';
import {ORO} from './kit';
import {crearV} from './Vuelta';
import A from './s1in.json';
import B from './s1in_dur.json';
import C from './s1in_pal.json';
import {crearR} from './Rodear';
import A4 from './s4in.json';
import B4 from './s4in_dur.json';
import C4 from './s4in_pal.json';
import G4 from './rod_in.json';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  s1in: crearV('s1in', A, B, C, {cod: 'in', W: 2933, lo0: 78, la0: 21.9, titulo: <>HOW MANY <ORO tam={120}>INDIAS</ORO><br />TO CIRCLE THE EARTH?</>, pide: 'YOUR COUNTRY? 👇', unidad: 'Indias', ecuador: 'equator', ancho: '2,933 km', resultado: ['13', '2', '3'],
    hitos: [[1, 'a1', 2], [2, 'a2', 2], [3, 'a2', 3], [4, 'a4', 0], [5, 'a4', 3], [6, 'a5', 1], [12, 'a7', 5], [13, 'a8', 1]], mide: 'a3', hueco: 'a10', aprieta: 'a11', final: 'a12', gira: 'a13', pregunta: 'a14',
    victimas: [{id: 'cd', lo: 23, la: -19, de: 'a4', a: 'a4', cara: 'miedo', R: 92}, {id: 'br', lo: -52, la: -20, de: 'a5', a: 'a6', cara: 'triste'}, {id: 'id', lo: 121, la: -19, de: 'a8', a: 'a9', cara: 'enfado', R: 118}],
    otros: [{cod: 'ru', W: 8104.6, txt: '×5', frase: 'a13', palabra: 0, hasta: ['a13', 3]}, {cod: 'lu', W: 57, txt: '×700', frase: 'a13', palabra: 3, hasta: ['a14', 0], franjas: ['#ed2939', '#ffffff', '#00a1de'], alto: 82}], etiquetas: [{t: 'BYE, AFRICA!', frase: 'a4', palabra: 2}]}),
  s4in: crearR('s4in', A4, B4, C4, G4 as any, {cod: 'in', titulo: <>HOW MANY COUNTRIES<br />TO SURROUND <ORO tam={116}>INDIA?</ORO></>, pide: 'WHO IS NEXT? 👇', intento: 'TRY', anillo: 'ring', cerrado: 'CLOSED!',
    intentos: [[{c: 'ru', n: 'RUSSIA', frase: 'a2', palabra: 0}], [{c: 'us', n: 'USA', frase: 'a4', palabra: 0}, {c: 'ca', n: 'CANADA', frase: 'a4', palabra: 2}],
      [{c: 'pk', n: 'PAKISTAN', frase: 'a6', palabra: 2}, {c: 'cn', n: 'CHINA', frase: 'a6', palabra: 3}, {c: 'np', n: 'NEPAL', frase: 'a6', palabra: 4}, {c: 'bt', n: 'BHUTAN', frase: 'a6', palabra: 5}, {c: 'bd', n: 'BANGLADESH', frase: 'a6', palabra: 6}, {c: 'mm', n: 'MYANMAR', frase: 'a6', palabra: 7}, {c: 'lu', n: 'LUXEMBOURG', frase: 'a9', palabra: 0}, {c: 'lk', n: 'SRI LANKA', frase: 'a11', palabra: 5, echa: 'lu', desde: [900, 2200], dur: 0.35}]],
    carteles: [[0, 'a2', 2], [1, 'a4', 4], [2, 'a7', 0]], zoom: 'a8', mete: 'a9', suelta: 'a11', cierra: 'a12', escapa: 'a13', pregunta: 'a14', caras: [['a1', 'miedo'], ['a3', 'risa'], ['a4', 'nervioso'], ['a5', 'chulo'], ['a6', 'duda'], ['a7', 'miedo'], ['a11', 'feliz'], ['a12', 'grito'], ['a13', 'feliz'], ['a14', 'nervioso']]}),
};
