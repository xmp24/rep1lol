# interp.py - fotograma intermedio (30->60 fps) con flujo optico denso en los dos sentidos y seleccion por consistencia (sin mezclar donde no coincide)
import cv2, numpy as np
_d = None
def dis():
    global _d
    if _d is None:
        _d = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); _d.setFinestScale(0); _d.setPatchSize(8); _d.setPatchStride(3); _d.setGradientDescentIterations(25); _d.setVariationalRefinementIterations(5)
    return _d
_g = {}
def grid(h, w):
    if (h, w) not in _g: _g[h, w] = np.dstack(np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)))
    return _g[h, w]
def flows(a, b):
    ga, gb = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.cvtColor(b, cv2.COLOR_BGR2GRAY); D = dis(); return D.calc(ga, gb, None), D.calc(gb, ga, None)
def mid(a, b):
    """a, b uint8 BGR -> middle frame"""
    h, w = a.shape[:2]; G = grid(h, w); f, r = flows(a, b); rm = lambda i, m: cv2.remap(i, m, None, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); rl = lambda i, m: cv2.remap(i, m, None, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    # motion at the middle instant, looked up on both sides
    fm = rl(f, G - f * .5); rmid = rl(r, G - r * .5); A = rm(a, G - fm * .5).astype(np.float32); B = rm(b, G - rmid * .5).astype(np.float32)   # each side with its own flow
    A2 = rm(a, G + rmid * .5).astype(np.float32); B2 = rm(b, G + fm * .5).astype(np.float32)
    eA = cv2.blur(np.abs(A - B2).sum(2), (5, 5)); eB = cv2.blur(np.abs(A2 - B).sum(2), (5, 5))   # photometric agreement of each motion hypothesis
    k = 1 / (1 + np.exp(np.clip((eA - eB) * .25, -30, 30)))[..., None]; return (k * (A + B2) / 2 + (1 - k) * (A2 + B) / 2).clip(0, 255).astype(np.uint8)
def at(a, b, t):
    """like mid, at any instant 0..1"""
    h, w = a.shape[:2]; G = grid(h, w); f, r = flows(a, b); rm = lambda i, m: cv2.remap(i, m, None, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); rl = lambda i, m: cv2.remap(i, m, None, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    fm = rl(f, G - f * t); rt = rl(r, G - r * (1 - t)); A = rm(a, G - fm * t).astype(np.float32); B = rm(b, G - rt * (1 - t)).astype(np.float32); A2 = rm(a, G + rt * t).astype(np.float32); B2 = rm(b, G + fm * (1 - t)).astype(np.float32)
    eA = cv2.blur(np.abs(A - B2).sum(2), (5, 5)); eB = cv2.blur(np.abs(A2 - B).sum(2), (5, 5)); k = 1 / (1 + np.exp(np.clip((eA - eB) * .25, -30, 30)))[..., None]; return (k * ((1 - t) * A + t * B2) + (1 - k) * ((1 - t) * A2 + t * B)).clip(0, 255).astype(np.uint8)
if __name__ == '__main__':
    import sys, time
    for p in sys.argv[1:]:
        c = cv2.VideoCapture(p); F = [c.read()[1] for _ in range(25)]; P, W = [], []; t = time.time(); n = 0
        for i in range(0, 24, 4):
            m = mid(F[i], F[i + 2]); n += 1; d = np.abs(m.astype(int) - F[i + 1]).max(2); P.append(cv2.PSNR(m, F[i + 1])); W.append((d > 40).mean() * 1e4)
        nm = p.split('/')[-1][:-4]; print(nm, 'PSNR', np.round(P, 1), 'px malos/10000', np.round(W, 1), 's', round((time.time() - t) / n, 2))
        q = cv2.dilate((d > 40).astype(np.uint8), None); y, x = np.unravel_index(cv2.blur(d.astype(np.float32), (160, 90)).argmax(), d.shape); y = min(max(y - 135, 0), 810); x = min(max(x - 240, 0), 1440); cv2.imwrite(f'/dev/shm/i30/ip_{nm}.png', np.hstack([z[y:y + 270, x:x + 480] for z in (F[i + 1], m)]))
