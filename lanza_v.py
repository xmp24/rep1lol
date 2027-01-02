# lanza.py TAG [N maquinas] [F0-F1,...]
import sys,json,os,subprocess as S,tempfile,shutil
tag=sys.argv[1];N=int(sys.argv[2]) if len(sys.argv)>2 else 150;H='/home/claude/usa2/';J=json.load(open(H+'linea.json'));T=round(J['dur']*60)
if len(sys.argv)>3:R=[tuple(map(int,r.split('-'))) for r in sys.argv[3].split(',')]
else:k=-(-T//N);R=[(a,min(T,a+k)) for a in range(0,T,k)]
W=tempfile.mkdtemp(dir='/dev/shm');os.makedirs(W+'/.github/workflows');os.makedirs(W+'/banderas')
S.run(['node',H+'subset.mjs',W],check=True,cwd=H)
for f in os.listdir(H):
    if f.endswith('.mjs') and f not in('esc_a.mjs','esc_b.mjs','esc_c.mjs','escena_v1.mjs','logo.mjs','logo2.mjs','mini.mjs','geo.mjs','hazmapa.mjs') or f in('mapa.json','linea.json','ajustes.json','job.sh','render_pub.pem') or (f.endswith('.json') and f.startswith('dat')):shutil.copy(H+f,W)
shutil.copytree(H+'fonts',W+'/fonts');shutil.copytree(H+'anim',W+'/anim');shutil.copytree(H+'fondos',W+'/fondos')
y=open('/home/claude/rec/hide/.github/workflows/cur.yml').read().replace('pip install -q numpy opencv-python-headless shapely pillow; ','').replace('  r:\n','  r:\n    name: us2\n');open(W+'/.github/workflows/cur.yml','w').write(y)
json.dump([{'x':f'AN={os.environ.get("AN","1920")} CRF={os.environ.get("CRF","22")} bash job.sh {a} {b}','o':f'{tag}-{i:03d}'} for i,(a,b) in enumerate(R)],open(W+'/lote.json','w'),separators=(',',':'))
json.dump(R,open(H+f't_{tag}.json','w'))
q=lambda *a:S.run(['git',*a],cwd=W,capture_output=True,text=True)
q('init','-q','-b','glob-'+tag);q('add','-A','-f');q('-c','user.name=atlas','-c','user.email=atlas@users.noreply.github.com','commit','-qm','x');r=q('push','-q','-f','https://github.com/jordi-videos-org/render','glob-'+tag);print('push',r.returncode,[l for l in r.stderr.splitlines() if 'reject' in l or 'fatal' in l]);print(len(R),'trozos',T,'fotogramas',S.run(['du','-sh',W],capture_output=True,text=True).stdout.split()[0]);shutil.rmtree(W)
