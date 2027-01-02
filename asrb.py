# transcribe ficheros enteros en GitHub: asrb.py TAG salida.json fich...   (idioma por sufijo _en/_es o /en/ /es/)
import subprocess as S,tempfile,os,sys,json,time
tag=sys.argv[1];out=sys.argv[2];I=sys.argv[3:];n=min(16,len(I));R='https://github.com/jordi-videos-org/render'
A='''import json,sys,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('medium',device='cpu',compute_type='int8');o={}
for f,g,l in json.load(open('q.json'))[int(sys.argv[1])::NN]:
    y=np.fromfile(g,np.int16).astype(np.float32)/32768;y=np.concatenate([np.zeros(8000,np.float32),y,np.zeros(8000,np.float32)])
    s,_=m.transcribe(y,word_timestamps=True,beam_size=5,condition_on_previous_text=False,language=l)
    o[f]=[[round(w.start-.5,3),round(w.end-.5,3),w.word,round(w.probability,2)] for x in s for w in x.words]
json.dump(o,open('o.json','w'))
'''.replace('NN',str(n))
Y=f'''name: l2asr
on: {{push: {{branches: ["l2asr-*"]}}}}
permissions: {{contents: write}}
jobs:
  a:
    runs-on: ubuntu-latest
    strategy: {{fail-fast: false, matrix: {{x: {list(range(n))}}}}}
    steps:
      - uses: actions/checkout@v4
      - run: |
          pip install -q faster-whisper; python3 asr.py ${{{{ matrix.x }}}}; mkdir o; mv o.json o/f${{{{ matrix.x }}}}.json; cd o; git init -q -b o; git add -A; git -c user.name=atlas -c user.email=atlas@users.noreply.github.com commit -qm o
          git push -q -f "https://x-access-token:${{{{ github.token }}}}@github.com/${{{{ github.repository }}}}" o:refs/heads/l2r-{tag}-${{{{ matrix.x }}}}
'''
with tempfile.TemporaryDirectory(dir='/dev/shm') as W:
    os.makedirs(W+'/.github/workflows');open(W+'/asr.py','w').write(A);open(W+'/.github/workflows/a.yml','w').write(Y);Q=[]
    for j,k in enumerate(I):Q.append([k,f'{j}.raw','es' if ('_es' in k or '/es' in k) else 'en']);S.run(['ffmpeg','-v','error','-y','-i',k,'-ac','1','-ar','16000','-f','s16le',f'{W}/{j}.raw'],check=True)
    json.dump(Q,open(W+'/q.json','w'))
    for a in (['init','-q','-b',f'l2asr-{tag}'],['add','-A'],['-c','user.name=atlas','-c','user.email=atlas@users.noreply.github.com','commit','-qm','x'],['push','-q','-f',R,f'l2asr-{tag}']):S.run(['git',*a],cwd=W,check=True,timeout=180)
F=list(range(n));t0=time.time();O={}
while F and time.time()-t0<1500:
    time.sleep(8)
    for b in list(F):
        with tempfile.TemporaryDirectory(dir='/dev/shm') as W:
            S.run(['git','init','-q'],cwd=W)
            if S.run(['git','fetch','-q','--depth','1',R,f'l2r-{tag}-{b}'],cwd=W,capture_output=True).returncode==0:
                O.update(json.loads(S.run(['git','show',f'FETCH_HEAD:f{b}.json'],cwd=W,capture_output=True,text=True).stdout));F.remove(b)
o=json.load(open(out)) if os.path.exists(out) else {};o.update(O);json.dump(o,open(out,'w'));print('faltan',F,len(O),round(time.time()-t0))
