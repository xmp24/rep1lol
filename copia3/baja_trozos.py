import sys,json,os,subprocess as S,tempfile,shutil,time
from concurrent.futures import ThreadPoolExecutor as X
tag=sys.argv[1];R=json.load(open(f't_{tag}.json'));P=f'/dev/shm/eua/{tag}';os.makedirs(P,exist_ok=True);U='https://github.com/jordi-videos-org/render';K=os.path.expanduser('~/.atlas/render_priv.pem')
def una(b):
    i=int(b.split('-')[-1]);o=f'{P}/{i:03d}.mp4'
    if os.path.exists(o):return
    W=tempfile.mkdtemp(dir='/dev/shm',prefix='eub')
    try:
        S.run('git init -q && git fetch -q --depth 1 %s %s && git archive FETCH_HEAD | tar x && rm -rf .git'%(U,b),shell=True,cwd=W,capture_output=True)
        if not os.path.exists(W+'/v.bin'):print('MAL',b);return
        S.run(f'openssl pkeyutl -decrypt -inkey {K} -in k.enc -out k && openssl enc -d -aes-256-cbc -pbkdf2 -pass file:k -in v.bin -out o',shell=True,cwd=W)
        n=int(S.run(['ffprobe','-v','error','-count_packets','-select_streams','v','-show_entries','stream=nb_read_packets','-of','csv=p=0',W+'/o'],capture_output=True,text=True).stdout or 0)
        if n!=R[i][1]-R[i][0]:print('CORTO',b,n);return
        shutil.move(W+'/o',o)
    finally:shutil.rmtree(W,ignore_errors=True)
t0=time.time();lim=float(sys.argv[2])
while time.time()-t0<lim:
    L=[l.split('heads/')[1] for l in S.run(['git','ls-remote',U,f'refs/heads/{tag}-*'],capture_output=True,text=True).stdout.splitlines()]
    L=[b for b in L if not os.path.exists(f'{P}/{int(b.split("-")[-1]):03d}.mp4')]
    with X(6) as e:list(e.map(una,L))
    k=len([f for f in os.listdir(P) if f.endswith('.mp4')])
    if k>=len(R):break
    time.sleep(6)
print(k,'/',len(R),round(time.time()-t0),'s',sum(os.path.getsize(P+'/'+f) for f in os.listdir(P))/1e6,'MB')
