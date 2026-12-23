import sys,json,re,unicodedata,difflib,subprocess,numpy as np
from faster_whisper import WhisperModel
K,f,g,o=sys.argv[1:5];nz=lambda s:''.join(c for c in unicodedata.normalize('NFKD',s.lower()) if c.isalnum())
s,_=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=4).transcribe(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy(),language='es',beam_size=3);t=' '.join(x.text.strip() for x in s);q=' '.join(m['texto'] for m in json.load(open(g))['msgs'])
open(o,'a').write(json.dumps({'k':K,'asr_mezcla':t,'parecido':round(difflib.SequenceMatcher(None,nz(t),nz(q),autojunk=False).ratio(),3)},ensure_ascii=False)+'\n')
