# sets5.py - every 3D set (new ones + the sets of the first minute)
import importlib, os, numpy as np, sc_ch as C
from s4k import R4
for q in ('s4a', 's5a', 's5b', 's5c', 's5d'):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), q + '.py')): importlib.import_module(q)
def build(sn): S = {}; n, _, v = sn.partition('+'); R4[n](np.random.default_rng(sum(map(ord, n))), S, v or 'a'); return S
def update(S, sn, t, D=9.): C.update(S, sn, t)
