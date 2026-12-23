# tts.py <voz> <emocion> <speed> <salida.wav> <texto>  (Cartesia sonic-3, indonesio)
import json,os,subprocess
K=None
def tts(voz,emo,sp,out,tx,vol=1.0):
    global K
    K=K or open(os.path.expanduser('~/.atlas/cartesia_key')).read().strip()
    b={'model_id':'sonic-3','transcript':tx,'voice':{'mode':'id','id':voz},'language':'id','output_format':{'container':'wav','encoding':'pcm_s16le','sample_rate':44100},'generation_config':{'speed':sp,'emotion':emo,'volume':vol}}
    for _ in range(3):
        r=subprocess.run(['curl','-s','-w','%{http_code}','-o',out,'https://api.cartesia.ai/tts/bytes','-H','X-API-Key: '+K,'-H','Cartesia-Version: 2025-04-16','-H','Content-Type: application/json','-d',json.dumps(b)],capture_output=True,text=True).stdout
        if r=='200': return True
    print('ERR',r,open(out,'rb').read()[:200]);return False
def stt(w,lang='id'):
    global K
    K=K or open(os.path.expanduser('~/.atlas/cartesia_key')).read().strip()
    return json.loads(subprocess.run(['curl','-s','https://api.cartesia.ai/stt','-H','X-API-Key: '+K,'-H','Cartesia-Version: 2025-04-16','-F',f'file=@{w}','--form-string','model=ink-whisper','--form-string','language='+lang,'--form-string','timestamp_granularities[]=word'],capture_output=True,text=True).stdout)
