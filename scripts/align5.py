# align5.py : asr/<lang><take>.json (words) + guion -> f/al.json {lang: {row: [take, w0, w1, sim, text]}} ; LaBSE similarity + monotone DP
import json, os, re, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import guion
from sentence_transformers import SentenceTransformer
M = SentenceTransformer('sentence-transformers/LaBSE', device='cpu'); R = guion.rows(); ids = [r[0] for r in R]; EN = [r[2] if isinstance(r[2], str) else ' '.join(r[2]) for r in R]; dur = json.load(open(H + '/dur5.json')); ix = {k: i for i, k in enumerate(ids)}
E = M.encode(EN, normalize_embeddings=True, batch_size=32); BL = dict(es=dict(A=('h01', 'q012'), B=('q013', 'q041'), C=('q042', 'r11'), D=('q071', 'q098'), E=('r18', 'q113'))); DF = dict(A=('h01', 'r05'), B=('q019', 'q050'), C=('q051', 'q079'), D=('q080', 'q113')); O = {}
for L in [q for q in (os.environ.get('ARGS') or 'es pt fr it id hi ru ar').split() if os.path.exists(f'{H}/asr/{q}A.json')]:
    O[L] = {}
    for T, (a, b) in BL.get(L, DF).items():
        W = json.load(open(f'{H}/asr/{L}{T}.json')); i0, i1 = ix[a], ix[b] + 1; n = i1 - i0
        cut = [0] + [j for j in range(1, len(W)) if re.search(r'[.?!,:;…।؟،]$', W[j - 1][0]) or W[j][3] > .1] + [len(W)]
        def sub(a, b):   # long units without punctuation: cut at the widest gaps
            if b - a < 4 or W[b - 1][2] - W[a][1] < 6: return [a]
            c = max(range(a + 1, b), key=lambda j: W[j][1] - W[j - 1][2] - .02 * abs(j - (a + b) / 2) / (b - a)); return sub(a, c) + sub(c, b)
        cut = [x for a_, b_ in zip(cut, cut[1:]) for x in sub(a_, b_)] + [len(W)]; U = list(zip(cut, cut[1:])); m = len(U); tot = W[-1][2] - W[0][1]; ed = np.array([dur[k] if not isinstance(dur[k], list) else dur[k][0] for k in ids[i0:i1]]); ed = ed / ed.sum() * tot
        S, tx = [], []
        for u in range(m):
            for v in range(u + 1, min(m, u + 45) + 1):
                d = W[U[v - 1][1] - 1][2] - W[U[u][0]][1]; pz = min(.5, W[U[v - 1][1]][3]) if U[v - 1][1] < len(W) else .5
                if d > 21 and v > u + 1: break
                S.append((u, v, d, pz)); tx.append(' '.join(w[0] for w in W[U[u][0]:U[v - 1][1]]))
        X = M.encode(tx, normalize_embeddings=True, batch_size=128); sim = E[i0:i1] @ X.T; dd = np.array([s[2] for s in S]); G = -1e9 * np.ones((n + 1, m + 1)); G[0, 0] = 0; P = {}
        for r in range(n):
            sc = sim[r] - .22 * np.abs(np.log((dd + .3) / (ed[r] + .3))) + .28 * np.array([s[3] for s in S])
            for q, (u, v, d, _) in enumerate(S):
                if G[r, u] > -1e8 and G[r, u] + sc[q] > G[r + 1, v]: G[r + 1, v] = G[r, u] + sc[q]; P[r + 1, v] = (u, q)
        v = m
        for r in range(n, 0, -1): u, q = P[r, v]; O[L][ids[i0 + r - 1]] = [T, U[u][0], U[v - 1][1], round(float(sim[r - 1][q]), 3), tx[q]]; v = u
    s = [x[3] for x in O[L].values()]; print(L, len(O[L]), 'sim media', round(np.mean(s), 3), 'min', min(s), flush=True)
os.makedirs('f', exist_ok=True); json.dump(O, open('f/al.json', 'w'), ensure_ascii=False)
