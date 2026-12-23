import React from 'react';
import {S1} from './registro_s1';
import {S4} from './registro_s4';
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {...S1, ...S4};
