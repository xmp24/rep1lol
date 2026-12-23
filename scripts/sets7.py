# sets7.py - every 3D set of USA, 1,000 years (long)
import numpy as np, sc_ch as C
import s7a, s7b, s7c
from s4k import R4
AL = dict(kitchen='kitchen7', shelves='shelves7')
def build(sn): S = {}; n, _, v = sn.partition('+'); n = AL.get(n, n); R4[n](np.random.default_rng(sum(map(ord, n))), S, v or 'a'); return S
def update(S, sn, t, D=9.): C.update(S, sn, t)
