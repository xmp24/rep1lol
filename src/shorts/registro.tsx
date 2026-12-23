import React from 'react';
import {ORO} from './kit';
import {crearV} from './Vuelta';
import A from './s1in.json';
import B from './s1in_dur.json';
import C from './s1in_pal.json';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  s1in: crearV('s1in', A, B, C, {cod: 'in', W: 2933, lo0: 78, la0: 21.9, titulo: <>HOW MANY <ORO tam={120}>INDIAS</ORO><br />TO CIRCLE THE EARTH?</>, pide: 'YOUR COUNTRY? 👇', unidad: 'Indias', ecuador: 'equator', ancho: '2,933 km', resultado: ['13', '2', '3'],
    hitos: [[1, 'a1', 2], [2, 'a2', 2], [3, 'a2', 3], [4, 'a4', 0], [5, 'a4', 3], [6, 'a5', 1], [12, 'a7', 5], [13, 'a8', 1]], mide: 'a3', hueco: 'a10', aprieta: 'a11', final: 'a12', gira: 'a13', pregunta: 'a14',
    victimas: [{id: 'cd', lo: 23, la: -19, de: 'a4', a: 'a4', cara: 'miedo', R: 92}, {id: 'br', lo: -52, la: -20, de: 'a5', a: 'a6', cara: 'triste'}, {id: 'id', lo: 121, la: -19, de: 'a8', a: 'a9', cara: 'enfado', R: 118}],
    otros: [{cod: 'ru', W: 8104.6, txt: '×5', frase: 'a13', palabra: 0, hasta: ['a13', 3]}, {cod: 'lu', W: 57, txt: '×700', frase: 'a13', palabra: 3, hasta: ['a14', 0], franjas: ['#ed2939', '#ffffff', '#00a1de'], alto: 82}], etiquetas: [{t: 'BYE, AFRICA!', frase: 'a4', palabra: 2}]}),
};
