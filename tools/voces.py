# voces.py N [ids] -> takes y lines/N_id.wav. Varias tomas por frase; elige por ASR y ritmo (sílabas/s).
# Para pasar a otra voz (Bagas): dejar sus wav en lines/N_id.wav y relanzar instalar.py; todo lo demás se recoloca solo.
import sys,json,os,subprocess,re,difflib;sys.path.insert(0,'/home/claude/p120/tools');from tts import *
N=sys.argv[1];W='/home/claude/p120';ids=sys.argv[2:];G='04b567df-2923-4b0c-896b-4b7df0a07e1a';OB=float(os.environ.get('SIL','6.3'))
EMO={'grito':'excited','nervioso':'surprised','risa':'excited','feliz':'excited','miedo':'scared','decidido':'confident','enfado':'angry','pasota':'calm','duda':'surprised','chulo':'proud','triste':'disappointed','neutral':'enthusiastic'}
NUM=[('287','dua ratus delapan puluh tujuh'),('47.000 km','empat puluh tujuh ribu kilometer'),('1 orang','satu orang'),('1,5','satu setengah'),('1.5','satu setengah'),('2600','dua ribu enam ratus'),('2.600','dua ribu enam ratus'),('brazil','brasil'),('columbia','kolombia'),('samudera','samudra'),('kemana','ke mana'),('loh','lho'),('lo ','lho '),('ngomong','ngomong'),('kalo','kalau')]
def nz(s):
    s=s.lower().replace('…',' ')
    for a,b in NUM: s=s.replace(a,b)
    s=re.sub(r'(.)\1\1+',r'\1',s); return re.sub(r'[^a-z ]',' ',s).split()
norm2=lambda s:' '.join(nz(s))
sil=lambda s:len(re.findall(r'(?:ai|au|oi|[aeiou])',norm2(s)))
d=json.load(open(f'{W}/sp/src/shorts/s{N}.json'));RP=f'{W}/lines/rep_{N}.json';rep=json.load(open(RP)) if os.path.exists(RP) else {}
for m in d['msgs']:
    if ids and m['id'] not in ids: continue
    tx=m['voz'].replace('…',',').replace('?!','?').replace('panaaas','panaas').replace('Tolooong','Toloong');e=m.get('emo') or EMO[m['cara']];best=None;sp=m.get('vel',1.0)
    for k in range(6):
        r=f"{W}/takes/{N}_{m['id']}_{k}.wav";ee=e if k<4 else 'excited'
        if not tts(G,ee,round(sp,2),r,tx): continue
        l=f"{W}/takes/tmp{N}.wav";subprocess.run(['ffmpeg','-v','error','-y','-i',r,'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=stop_periods=-1:stop_duration=0.25:stop_threshold=-42dB:stop_silence=0.16,highpass=f=70,loudnorm=I=-16:TP=-1.5','-ar','44100','-ac','1',l],check=True)
        dd=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',l],capture_output=True,text=True).stdout);tt=stt(l).get('text','')
        q=difflib.SequenceMatcher(None,norm2(tx).replace(' ',''),norm2(tt).replace(' ','')).ratio();v=sil(tx)/max(.2,dd-.1);sc=q*2-min(1,abs(v-OB)/4)
        if best is None or sc>best[0]: best=(sc,q,v,dd,tt,ee,sp);os.replace(l,f"{W}/lines/{N}_{m['id']}.wav")
        if q>=.93 and abs(v-OB)<1.1: break
        sp=max(.75,min(1.35,sp*(OB/v)**.7))
    for k in range(6):
        try: os.remove(f"{W}/takes/{N}_{m['id']}_{k}.wav")
        except OSError: pass
    rep[m['id']]=dict(asr=round(best[1],2),sil_s=round(best[2],1),dur=round(best[3],2),oye=best[4]);json.dump(rep,open(RP,'w'),ensure_ascii=False,indent=1)
    print('⚠' if best[1]<.9 else ' ',N,m['id'],'%.2f %.1f sil/s %.2fs'%best[1:4],best[4],'|',tx)
