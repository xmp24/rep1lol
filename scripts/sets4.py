# sets4.py - every 3D set. scene name 'x' or 'x+b' / 'x+c'
import importlib, os, numpy as np, sc_ch as C
from s4k import R4
for q in 'abcd':
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), f's4{q}.py')): importlib.import_module('s4' + q)
def build(sn): S = {}; n, _, v = sn.partition('+'); R4[n](np.random.default_rng(sum(map(ord, n))), S, v or 'a'); return S
def update(S, sn, t, D=9.): C.update(S, sn, t)
