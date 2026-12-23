import json,glob,os,subprocess,numpy as np
from faster_whisper import WhisperModel
M=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4);o={}
for f in sorted(glob.glob('a/*.ogg')):
    s,_=M.transcribe(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy(),language='en',word_timestamps=True,beam_size=5,condition_on_previous_text=False);w=[[x.word,round(x.start,2),round(x.end,2)] for q in s for x in q.words];o[f[2:4]]=w;print(f[2:4],''.join(x[0] for x in w),flush=True)
json.dump(o,open('o/w.json','w'))
