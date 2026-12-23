# final8.py V NAME [silent]: downloads the raw clips of a video, draws the titles, joins, muxes the mix, checks. Writes f/NAME.mp4, f/hoja.jpg, f/OK
import shutil, sys, os, json, subprocess as sp, concurrent.futures as cf, re, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); from guion import SRC; V, NAME = sys.argv[1:3]; PART = sys.argv[3] if len(sys.argv) > 3 else '';   # 'i/n' = only draws those shots -> seg/ ; 'join/n' = joins ready segments
SH = json.load(open(HERE + '/shots4.json')); ids = [k for _, k in json.load(open(HERE + '/voz4.json'))['v'][V]]; U = os.environ.get('URL', '')
run = lambda *a, **k: sp.run(a, check=True, **k); cnt = lambda f: int(sp.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(','))
R = {}
if U:
    for l in sp.run(['git', 'ls-remote', U, 'refs/heads/ilraw-*', 'refs/heads/s4raw-*'], capture_output=True, text=True, check=True).stdout.split('\n'):
        m = re.search(r'heads/(ilraw|s4raw)-(\w+?)_(\d+)$', l)
        if m and (m[1] == 'ilraw' or SH.get(m[2], 'm')[0] == 'm'): R.setdefault(m[2], {}).setdefault(m[1], []).append(int(m[3]))
def hook(k):   # clip of the hook = piece of another shot: start second, speed; any fraction of frame comes from optical flow
    import cv2; from interp import at
    q, s, v = SRC[k]; n = (SH[k][3] - SH[k][2]) // 2 + 1; r = f'cl/{q}.mp4'
    if not os.path.exists(r): get(q)
    c = cv2.VideoCapture(r); F = []
    while True:
        ok, x = c.read()
        if not ok: break
        F.append(x)
    m = len(F) - 1; v = min(v, m / (n - 1)); a = min(s * 30, m - v * (n - 1)); print('HOOK', k, q, 'inicio', round(a / 30, 2), 'vel', round(v, 3), 'de', m, flush=True)
    p = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', f'cl/{k}.mp4'], stdin=sp.PIPE)
    for i in range(n): t = max(0., a + i * v); j = int(t + 1e-6); u = t - j; p.stdin.write((F[min(j, m)] if u < .02 or j >= m else at(F[j], F[j + 1], u)).tobytes())
    p.stdin.close(); assert p.wait() == 0
def get(k):
    if k in SRC: return hook(k)
    PX = 'ilraw' if 'ilraw' in R[k] else 's4raw'; P = sorted(R[k][PX])
    for p in P: d = f'cl/{k}_{p}'; os.makedirs(d); run('git', 'init', '-q', d); run('git', '-C', d, 'fetch', '-q', '--depth', '1', U, f'refs/heads/{PX}-{k}_{p}'); open(f'cl/{k}_{p}.mp4', 'wb').write(sp.run(['git', '-C', d, 'show', f'FETCH_HEAD:{k}_{p}.mp4'], capture_output=True, check=True).stdout); sp.run(['rm', '-rf', d])
    open(f'cl/{k}.txt', 'w').writelines(f"file '{k}_{p}.mp4'\n" for p in P); run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'cl/{k}.txt', '-c', 'copy', f'cl/{k}.mp4'); [os.remove(f'cl/{k}_{p}.mp4') for p in P]
ALL = list(ids); J = PART.startswith('join')
if PART and not J: i, n = map(int, PART.split('/')); ids = json.load(open(HERE + '/partes.json'))[V][i]
if not J:
    for k in ids: os.path.exists(f'cl/{k}.mp4') or get(k)
T = []
for k in ids: N = SH[k][3] - SH[k][2]; n = max(1, round(N / 150)); T += [(k, i, N * i // n // 2 * 2, N if i == n - 1 else N * (i + 1) // n // 2 * 2) for i in range(n)]
os.makedirs('sg', exist_ok=True)
if J:
    for i in range(int(PART.split('/')[1])): d = f'g{i}'; run('git', 'init', '-q', d); run('git', '-C', d, 'fetch', '-q', '--depth', '1', U, f'refs/heads/ilseg-{V}-{i}'); run('git', '-C', d, 'checkout', '-q', 'FETCH_HEAD'); [os.replace(f'{d}/{f}', f'sg/{f}') for f in os.listdir(d) if f.endswith('.mp4')]
else:
  with cf.ThreadPoolExecutor(os.cpu_count()) as ex: list(ex.map(lambda t: run(sys.executable, HERE + '/comp8.py', t[0], f'cl/{t[0]}.mp4', f'sg/{t[0]}.{t[1]:02d}.mp4', str(t[2]), str(t[3])), T))
for k, i, a, b in T: assert cnt(f'sg/{k}.{i:02d}.mp4') == b - a, (k, i)
if PART and not J: print('segmentos', len(T), n == len(json.load(open(HERE + '/partes.json'))[V])); sys.exit()
open('l.txt', 'w').writelines(f"file 'sg/{k}.{i:02d}.mp4'\n" for k, i, _, _ in T); run(sys.executable, HERE + '/saca2.py', 'mix8b', 'id', f'mix_{V}.m4a', '320'); tot = SH[ids[-1]][3]; o = f'f/{NAME}.mp4'
run('ffmpeg', '-v', 'error', '-y', '-fflags', '+genpts', '-f', 'concat', '-safe', '0', '-i', 'l.txt', '-i', f'mix_{V}.m4a', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'copy', '-video_track_timescale', '60000', '-movflags', '+faststart', o)
n = cnt(o); pts = [l.strip(',') for l in sp.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'frame=pts_time', '-of', 'csv=p=0', o], capture_output=True, text=True).stdout.split()]; f = [round(float(x) * 60) for x in pts]; bad = sum(b - a != 1 for a, b in zip(f, f[1:])); q = sp.run(['ffmpeg', '-nostats', '-i', o, '-vf', 'scale=640:-1,blackdetect=d=0.05:pix_th=0.06,freezedetect=n=0.0004:d=0.35', '-af', 'ebur128=peak=true,silencedetect=n=-38dB:d=0.6', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('QA fotogramas', n, 'esperados', tot, '| fuera de orden', bad, '| negros', q.count('black_start'), '| congelados', re.findall(r'freeze_start: ([\d.]+)', q), '| silencios', re.findall(r'silence_start: ([\d.]+)', q), '|', ' '.join(re.findall(r'(?:I|Peak): +(-?[\d.]+)', q)[-2:]), '| MB', os.path.getsize(o) // 2 ** 20)
g = [(SH[k][2] + (SH[k][3] - SH[k][2]) * u) / 60 for k in ids for u in (.12, .5, .9)]; os.makedirs('h', exist_ok=True)
for i, t in enumerate(g): run('ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', o, '-frames:v', '1', '-vf', 'scale=640:-1', f'h/{i:03d}.png')
run('ffmpeg', '-v', 'error', '-y', '-i', 'h/%03d.png', '-vf', f'tile=6x{math.ceil(len(g) / 6)}', '-frames:v', '1', '-q:v', '4', 'f/hoja.jpg')
if n == tot and bad == 0: open('f/OK', 'w').write('ok')
