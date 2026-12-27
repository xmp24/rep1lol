# graba.py HABLANTE parte total : clona la voz elegida, 3-5 tomas por frase, elige por transcripción y guarda tiempos de palabra
import sys,json,re,unicodedata,difflib,time,numpy as np,torch,soundfile as sf,librosa
from voces import V; from guion import G; from elegidas import EL; from qwen_tts import Qwen3TTSModel; from faster_whisper import WhisperModel
q,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T0=time.time()
TT={'¡Qué xopá! ¿Y a mí nadie me llama?':'¡Qué sopá! ¿Y a mí nadie me llama?','Tranquilos. En el país nuevo, el pisco es nacional.':'Tranquilos. En el país nuevo, el pisco es nacional.','Gente… eu no voy. ¡Ustedes hablan español!':'Gente… eu não vou. ¡Ustedes hablan español!'}
from num2words import num2words
fn=lambda s:re.sub(r'\d[\d.]*',lambda m:num2words(int(m.group().replace('.','')),lang='es'),s)
n=lambda s:re.sub(r'[^a-z0-9 ]',' ',''.join(c for c in unicodedata.normalize('NFD',fn(s).lower().replace('-','')) if unicodedata.category(c)!='Mn')).split()
LN=[(i,l['s']) for i,l in enumerate(G) if l.get('q')==q]; LN=LN[a::b] if b>1 else LN; LN+=[(900+['MX','AR','BR','CO','UY','PE','VE'].index(q),'¡Queremos!')] if q in('MX','AR','BR','CO','UY','PE','VE') and a==0 else []
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base",device_map="cpu",dtype=torch.float32); w=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8'); P=m.create_voice_clone_prompt(ref_audio=f'dis_v/{q}_{EL[q]}.wav',ref_text=V[q][1]); O={}
def toma(s,k):
    torch.manual_seed(1000*k+17); np.random.seed(k); y,sr=m.generate_voice_clone(text=s,language='Spanish',voice_clone_prompt=P,max_new_tokens=int(60+len(s)*2.2)); y=y[0]; x=librosa.resample(y.astype(np.float32),orig_sr=sr,target_sr=16000); sg,_=w.transcribe(np.pad(x,4800),language='es',beam_size=5,word_timestamps=True,condition_on_previous_text=False,initial_prompt='Latinoamérica: pupusas, baleadas, pochoclo, canchita, cotufas, arepa, chamo, parce, maje, mae, bo, po.'); W=[(z.word,z.start-.3,z.end-.3) for g in sg for z in g.words]; r=difflib.SequenceMatcher(None,''.join(n(s)),''.join(n(' '.join(z[0] for z in W)))).ratio(); e=np.abs(y); act=(e>e.max()*.03).sum()/sr; cps=len(s)/max(.2,act); pen=0 if 9<cps<26 or len(s)<9 else .25; pen+=.3*(len(y)/sr>3.2+len(s)/9); return r-pen,r,cps,y,sr,W
for i,s in LN:
    B=None
    for k in range(1,8):
        c=toma(TT.get(s,s),k); B=c if B is None or c[0]>B[0]+.015 else B
        if k>=2 and B[0]>.9: break
        if k>=3 and B[0]>.8: break
    sf.write(f'salida/{i:03d}.wav',B[3],B[4]); O[i]=dict(ok=round(B[0],3),cps=round(B[2],1),w=[(x,round(p,2),round(z,2)) for x,p,z in B[5]],k=k); print(i,round(B[0],2),round(B[2],1),k,s[:50],'|',''.join(z[0] for z in B[5])[:60],round(time.time()-T0),flush=True)
json.dump(O,open(f'salida/w_{q}{a}.json','w'),ensure_ascii=False)
