# final4.py V NAME [silent]: downloads the raw clips of a video, draws the titles, joins, muxes the mix, checks. Writes f/NAME.mp4, f/hoja.jpg, f/OK
import sys, os, json, subprocess as sp, concurrent.futures as cf, re, math
HERE = os.path.dirname(os.path.abspath(__file__)); V, NAME = sys.argv[1:3]; PART = sys.argv[3] if len(sys.argv) > 3 else '';   # 'i/n' = only draws those shots -> seg/ ; 'join/n' = joins ready segments
SH = json.load(open(HERE + '/shots4.json')); ids = [k for _, k in json.load(open(HERE + '/voz4.json'))['v'][V]]; U = os.environ.get('URL', '')
run = lambda *a, **k: sp.run(a, check=True, **k); cnt = lambda f: int(sp.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(','))
R = {}
if U:
    for l in sp.run(['git', 'ls-remote', U, 'refs/heads/ocraw-*'], capture_output=True, text=True, check=True).stdout.split('\n'):
        m = re.search(r'ocraw-(\w+?)_(\d+)$', l); m and R.setdefault(m[1], []).append(int(m[2]))
def get(k):
    P = sorted(R[k])
    for p in P: d = f'cl/{k}_{p}'; os.makedirs(d); run('git', 'init', '-q', d); run('git', '-C', d, 'fetch', '-q', '--depth', '1', U, f'refs/heads/ocraw-{k}_{p}'); open(f'cl/{k}_{p}.mp4', 'wb').write(sp.run(['git', '-C', d, 'show', f'FETCH_HEAD:{k}_{p}.mp4'], capture_output=True, check=True).stdout); sp.run(['rm', '-rf', d])
    open(f'cl/{k}.txt', 'w').writelines(f"file '{k}_{p}.mp4'\n" for p in P); run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'cl/{k}.txt', '-c', 'copy', f'cl/{k}.mp4'); [os.remove(f'cl/{k}_{p}.mp4') for p in P]
ALL = list(ids); J = PART.startswith('join')
if PART and not J: i, n = map(int, PART.split('/')); ids = json.load(open(HERE + '/partes.json'))[V][i]
if not J:
    for k in ids: os.path.exists(f'cl/{k}.mp4') or get(k)
T = []
for k in ids: N = SH[k][3] - SH[k][2]; n = max(1, round(N / 150)); T += [(k, i, N * i // n // 2 * 2, N if i == n - 1 else N * (i + 1) // n // 2 * 2) for i in range(n)]
os.makedirs('sg', exist_ok=True)
if J:
    for i in range(int(PART.split('/')[1])): d = f'g{i}'; run('git', 'init', '-q', d); run('git', '-C', d, 'fetch', '-q', '--depth', '1', U, f'refs/heads/ocseg-{V}-{i}'); run('git', '-C', d, 'checkout', '-q', 'FETCH_HEAD'); [os.replace(f'{d}/{f}', f'sg/{f}') for f in os.listdir(d) if f.endswith('.mp4')]
else:
  with cf.ThreadPoolExecutor(os.cpu_count()) as ex: list(ex.map(lambda t: run(sys.executable, HERE + '/comp4.py', t[0], f'cl/{t[0]}.mp4', f'sg/{t[0]}.{t[1]:02d}.mp4', str(t[2]), str(t[3])), T))
for k, i, a, b in T: assert cnt(f'sg/{k}.{i:02d}.mp4') == b - a, (k, i)
if PART and not J: print('segmentos', len(T), n == len(json.load(open(HERE + '/partes.json'))[V])); sys.exit()
open('l.txt', 'w').writelines(f"file 'sg/{k}.{i:02d}.mp4'\n" for k, i, _, _ in T); run(sys.executable, HERE + '/mix4.py', V); tot = SH[ids[-1]][3]; o = f'f/{NAME}.mp4'
run('ffmpeg', '-v', 'error', '-y', '-fflags', '+genpts', '-f', 'concat', '-safe', '0', '-i', 'l.txt', '-i', f'mix_{V}.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-video_track_timescale', '60000', '-movflags', '+faststart', o)
n = cnt(o); pts = [l.strip(',') for l in sp.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'frame=pts_time', '-of', 'csv=p=0', o], capture_output=True, text=True).stdout.split()]; f = [round(float(x) * 60) for x in pts]; bad = sum(b - a != 1 for a, b in zip(f, f[1:])); q = sp.run(['ffmpeg', '-nostats', '-i', o, '-vf', 'scale=640:-1,blackdetect=d=0.05:pix_th=0.06,freezedetect=n=0.0004:d=0.35', '-af', 'ebur128=peak=true,silencedetect=n=-38dB:d=0.6', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('QA fotogramas', n, 'esperados', tot, '| fuera de orden', bad, '| negros', q.count('black_start'), '| congelados', re.findall(r'freeze_start: ([\d.]+)', q), '| silencios', re.findall(r'silence_start: ([\d.]+)', q), '|', ' '.join(re.findall(r'(?:I|Peak): +(-?[\d.]+)', q)[-2:]), '| MB', os.path.getsize(o) // 2 ** 20)
g = [(SH[k][2] + (SH[k][3] - SH[k][2]) * u) / 60 for k in ids for u in (.12, .5, .9)]; os.makedirs('h', exist_ok=True)
for i, t in enumerate(g): run('ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', o, '-frames:v', '1', '-vf', 'scale=640:-1', f'h/{i:03d}.png')
run('ffmpeg', '-v', 'error', '-y', '-i', 'h/%03d.png', '-vf', f'tile=6x{math.ceil(len(g) / 6)}', '-frames:v', '1', '-q:v', '4', 'f/hoja.jpg')
if n == tot and bad == 0: open('f/OK', 'w').write('ok')
