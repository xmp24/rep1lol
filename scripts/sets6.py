# sets6.py - every 3D set of World, 1,000 years
import importlib, os, numpy as np, sc_ch as C
import s6c, s30e
from s4k import R4
def _st(rng, S, V):
    K_ = s6c; K_.theme('mix'); T_ = s30e.skycity(rng, S, dict(K_.SUNNY, sn=(-60, 38, 4.2, (1, .9, .76)))); K_.N.ground(K_.lin('#8fa58a')); big = max(T_, key=lambda m: max(v.co.z for v in m.vertices)); K_.inst(big, K_.T(0, 620, 0, 0, 1.5)); k = [K_.tower(rng, 18, 16, f)[0].mesh(f'lo{f}') for f in (10, 16, 24, 32)]
    [K_.inst(T_[int(rng.integers(8))], K_.T(x, y, 0, rng.random(), rng.uniform(.30, .55))) for x, y in zip(rng.uniform(-900, 900, 46), rng.uniform(500, 2000, 46)) if abs(x) > 120]; [K_.inst(k[int(rng.integers(4))], K_.T(-420 + 30 * i, 180 + 34 * j, 0)) for i in range(29) for j in range(10) if abs(-420 + 30 * i) > 40 or j > 11]
    S['anim'] = S.get('anim', []) + [K_.Flock('b', 30, rng, (0, 160, 90), 60, 14, size=2.4)]; K_.K(S, 'a', (24, [(-90, -120, 60), (-60, -60, 110), (-20, 10, 190)], [(0, 620, 330), (0, 620, 420), (0, 620, 560)]))
R4['supertower'] = _st
R4['launch'] = lambda r, S, V: s6c.SP.launch(r, S, V)
R4['mars'] = lambda r, S, V: s6c.s30f.mars(r, S, 'b')
def build(sn): S = {}; n, _, v = sn.partition('+'); n = {'stars': 'stars_', 'volcano': 'volcano6'}.get(n, n); R4[n](np.random.default_rng(sum(map(ord, n))), S, v or 'a'); return S
def update(S, sn, t, D=9.): C.update(S, sn, t)
