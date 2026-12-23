# uso: instalar113.py N -> frases a public/shorts/sN (atempo para ~31 s), ASR Cartesia por frase (subtítulos y control)
import json,sys,subprocess,os,re,difflib
from pathlib import Path
N=sys.argv[1];W=Path('/home/claude/p120');L=W/'lines';os.chdir(W/'sp')
d=json.load(open(f'src/shorts/s{N}.json'));K=open(os.path.expanduser('~/.atlas/cartesia_key')).read().strip()
dur0={m['id']:float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',L/f"{N}_{m['id']}.wav"],capture_output=True,text=True).stdout) for m in d['msgs']}
ant=sum(m['antes'] for m in d['msgs'])+0.06*(len(d['msgs'])-1)+0.5
OBJ=float(os.environ.get('OBJ','31.5'));TEMPO=min(1.35,max(1.0,sum(dur0.values())/(OBJ-ant)))
if os.environ.get('TEMPO'): TEMPO=float(os.environ['TEMPO'])
pal={};dur={};norm=lambda s: re.sub(r"[^a-z0-9é' ]",' ',s.lower().replace('…',' ')).split();malas=[]
for m in d['msgs']:
    i=m['id'];o=Path(f'voces_originales/s{N}/{i}.wav');o.parent.mkdir(parents=True,exist_ok=True);subprocess.run(['cp',L/f'{N}_{i}.wav',o],check=True);o.with_suffix('.txt').write_text(m['voz'],'utf-8')
    w=Path(f'public/shorts/s{N}/{i}.wav');w.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',o,'-af',f'silenceremove=stop_periods=-1:stop_duration=0.25:stop_threshold=-42dB:stop_silence=0.12,atempo={TEMPO:.4f}','-ar','44100','-ac','1',w],check=True)
    dur[i]=round(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',w],capture_output=True,text=True).stdout),3)
    r=json.loads(subprocess.run(['curl','-s','https://api.cartesia.ai/stt','-H',f'X-API-Key: {K}','-H','Cartesia-Version: 2025-04-16','-F',f'file=@{w}','--form-string','model=ink-whisper','--form-string','language=id','--form-string','timestamp_granularities[]=word'],capture_output=True,text=True).stdout)
    ws=[max(0,x['start']) for x in r.get('words',[])] or [0.0];n=len(m['texto'].split(' '))
    if len(ws)==n: rr=ws
    else:  # el ASR junta o parte palabras (287, 1,5…): reparto por sílabas
        sl=[max(1,len(re.findall(r'(?:ai|au|oi|[aeiou])',x.lower())))+(.8 if x[-1] in '.!?,…' else 0) for x in m['texto'].split(' ')];rr=[(dur[i]-.05)*sum(sl[:k])/sum(sl) for k in range(n)]
    rr=[min(x,dur[i]-0.1) for x in rr];rr[0]=0.0;pal[i]=[round(float(x),2) for x in rr]
    q=difflib.SequenceMatcher(None,norm(m['texto']),norm(r.get('text',''))).ratio()
    if q<0.75: malas.append(i)
    print(('⚠ ' if q<0.75 else '  ')+i,dur[i],f'{q:.2f}','|',r.get('text'),'| esperado:',m['texto'])
json.dump(dur,open(f'src/shorts/s{N}_dur.json','w'),indent=1);json.dump(pal,open(f'src/shorts/s{N}_pal.json','w'),indent=1,ensure_ascii=False)
print(f'S{N} TEMPO {TEMPO:.3f} TOTAL',round(sum(m['antes']+dur[m['id']]+.06 for m in d['msgs'])-.06+.5,2),'MALAS',malas)
