# sets8.py - every new 3D set of Indonesia, 1.000 tahun (larga)
import numpy as np, sc_ch as C
import s8a, s8b, s8c, s6c
from s4k import R4
TR = {'THE INTERNET': '700 BAHASA = 1', '(BEFORE THE NIGHT)': '(KAMUS EDISI 1)'}; _t = s6c.text_mb
s6c.text_mb = lambda s, *a, **k: _t(TR.get(s, s), *a, **k)
def build(sn): S = {}; n, _, v = sn.partition('+'); R4[n](np.random.default_rng(sum(map(ord, n))), S, v or 'a'); return S
def update(S, sn, t, D=9.): C.update(S, sn, t)
