# compone pistas latinas propias (MIDI + FluidR3) -> /dev/shm/esp/mus/<n>.flac
import mido,random,subprocess as S,sys,os
T=480;O='/dev/shm/esp/mus/'
class P:
    def __init__(s,bpm,seed):s.bpm=bpm;s.ev=[];s.r=random.Random(seed);s.pr={}
    def prog(s,ch,p,vol=100,pan=64):s.pr[ch]=(p,vol,pan)
    def n(s,ch,t,d,k,v=80):
        if isinstance(k,(list,tuple)):
            for i,q in enumerate(k):s.n(ch,t+i*.006,d,q,v)
            return
        v=max(20,min(120,int(v+s.r.randint(-6,6))));j=s.r.uniform(-.006,.006);a=max(0,int((t+j)*T));s.ev+= [(a,1,ch,k,v),(a+max(30,int(d*T)),0,ch,k,0)]
    def save(s,f,gain=.55):
        m=mido.MidiFile(ticks_per_beat=T);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(s.bpm)))
        for c,(p,v,a) in s.pr.items():tr.append(mido.Message('program_change',channel=c,program=p));tr.append(mido.Message('control_change',channel=c,control=7,value=v));tr.append(mido.Message('control_change',channel=c,control=10,value=a));tr.append(mido.Message('control_change',channel=c,control=91,value=40))
        t=0
        for a,o,c,k,v in sorted(s.ev):tr.append(mido.Message('note_on' if o else 'note_off',channel=c,note=k,velocity=v,time=a-t));t=a
        m.save(O+f+'.mid');S.run(['fluidsynth','-ni','-g',str(gain),'-r','48000','-F',O+f+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',O+f+'.mid'],check=True,capture_output=True);S.run(['ffmpeg','-v','error','-y','-i',O+f+'.wav',O+f+'.flac'],check=True);os.remove(O+f+'.wav')
def ac(n,oc=4):
    R=dict(C=0,Db=1,D=2,Eb=3,E=4,F=5,Gb=6,G=7,Ab=8,A=9,Bb=10,B=11);r=n[:2] if len(n)>1 and n[1]=='b' else n[0];q=n[len(r):];I={'':[0,4,7],'m':[0,3,7],'7':[0,4,7,10],'m7':[0,3,7,10],'M7':[0,4,7,11],'dim':[0,3,6]}[q];b=R[r]+12*(oc+1);return b,[b+i for i in I]
def mel(p,ch,prog,esc,rit,bar,t0,cen,v=84,third=0,tono=0,leg=.9):
    """melodia por motivos: el motivo se repite transportado al acorde de cada compas"""
    S_=sorted(12*o+n for o in range(2,9) for n in esc);mot=[[p.r.choice([-2,-1,1,1,2,0]) for _ in r] for r in rit];x=cen
    for b,ch_ in enumerate(prog):
        r=rit[b%len(rit)];m=mot[b%len(mot)];_,C=ac(ch_);C={c%12 for c in C};t=t0+b*bar
        for i,(a,d) in enumerate(r):
            if i==0 or a==int(a) and p.r.random()<.55:K=[q for q in S_ if q%12 in C and abs(q-cen)<12];x=min(K,key=lambda q:abs(q-x-m[i])+.3*abs(q-cen))
            else:
                j=min(range(len(S_)),key=lambda q:abs(S_[q]-x));x=S_[max(0,min(len(S_)-1,j+m[i]))]
                if abs(x-cen)>13:x+=(-12 if x>cen else 12)
            p.n(ch,t+a,d*leg,x+tono,v+(6 if i==0 else 0))
            if third:
                j=min(range(len(S_)),key=lambda q:abs(S_[q]-x));p.n(ch,t+a,d*leg,S_[j-2]+tono,v-10)
MA=[0,2,4,5,7,9,11]
def esc(r,modo='M'):
    I={'M':MA,'m':[0,2,3,5,7,8,11],'mn':[0,2,3,5,7,8,10],'f':[0,1,4,5,7,8,10]}[modo];return sorted((r+i)%12 for i in I)
D=9
def cumbia(f,bpm,seed,prA,prB,e,lead=21,cen=74):
    p=P(bpm,seed);p.prog(0,lead,92,70);p.prog(1,32,104,64);p.prog(2,24,70,40);p.prog(3,11,60,90);p.prog(D,0,96);t=0
    for sec,pr in enumerate([prA,prA,prB,prA]*3):
        for b,c in enumerate(pr):
            B,C=ac(c,2);x=t+b*4;p.n(1,x,1.3,B,96);p.n(1,x+2,.45,B+7,88);p.n(1,x+3,.8,B+(12 if b%2 else 4 if len(c)<2 else 3),88)
            _,G=ac(c,4)
            for a in(1,3):p.n(2,x+a,.35,G,64);p.n(2,x+a+.5,.2,G,50)
            for a in range(4):p.n(D,x+a,.1,70,70);p.n(D,x+a+.5,.1,70,46);p.n(D,x+a+.75,.1,70,52);p.n(D,x+a,.1,74 if a%2==0 else 73,58)
            for a,k,v in((0,36,80),(2,36,74),(1,63,66),(1.5,63,58),(2.5,64,62),(3,62,70),(3.5,63,60)):p.n(D,x+a,.1,k,v)
        rit=[[(0,.5),(.5,.5),(1,1),(2.5,.5),(3,1)],[(0,1.5),(2,.5),(2.5,.5),(3,1)],[(.5,.5),(1,.5),(1.5,.5),(2,1),(3,.5),(3.5,.5)],[(0,2),(3,.5),(3.5,.5)]]
        if sec%4!=3 or sec>8:mel(p,0,pr,e,rit,4,t,cen,82,third=sec%4==2)
        else:mel(p,3,pr,e,rit,4,t,cen+5,74)
        t+=4*len(pr)
    p.save(f)
def salsa(f,bpm,seed,prA,prB,e,mer=0):
    p=P(bpm,seed);p.prog(0,56,84,76);p.prog(1,32,104);p.prog(2,0,88,46);p.prog(3,57,70,90);p.prog(D,0,92);t=0
    for sec,pr in enumerate([prA,prA,prB,prA]*4):
        for b,c in enumerate(pr):
            B,C=ac(c,2);_,G=ac(c,4);x=t+b*4;nx=ac(pr[(b+1)%len(pr)],2)[0]
            if mer:
                for a in range(4):p.n(1,x+a,.6,B+(7 if a%2 else 0),92);p.n(D,x+a,.1,36,70)
                for a in range(8):p.n(D,x+a/2,.08,73,60+(14 if a%2==0 else 0));p.n(D,x+a/2+.25,.06,73,40)
                for a in(1.5,1.75,3,3.5):p.n(D,x+a,.1,47,70)
            else:
                p.n(1,x+1.5,1.2,B+7,90);p.n(1,x+3,1.4,nx,96)
                for a in((0,1.5,3) if b%2==0 else (1,2)):p.n(D,x+a,.1,75,74)
                for a in range(8):p.n(D,x+a/2,.08,70,44+(8 if a%2 else 0))
                for a,k,v in((1,62,70),(3,63,74),(3.5,63,70),(0,64,44),(2,64,46)):p.n(D,x+a,.1,k,v)
                for a in(0,1,2,3):p.n(D,x+a,.1,56 if sec%4==2 else 77,44)
            o=[G[0],G[1],G[2],G[1]+12]
            for i,a in enumerate((0,.5,1.5,2,2.5,3.5) if b%2==0 else(.5,1,1.5,2.5,3,3.5)):q=o[(i*2+b)%4];p.n(2,x+a,.35,[q,q+12],72)
        rit=[[(0,.5),(1,.5),(1.5,1),(3,.5),(3.5,.5)],[(0,1.5),(2,.5),(2.5,1.2)]]if sec%2 else[[(1.5,.5),(2,.5),(2.5,.5),(3.5,.5)],[(0,.5),(.5,.5),(1.5,1.5)]]
        if sec%4:mel(p,0,pr,e,rit,4,t,72,76,leg=.7)
        if sec%4==2:mel(p,3,pr,e,rit,4,t,64,66,leg=.6)
        t+=4*len(pr)
    p.save(f)
def mariachi(f,bpm,seed,prA,prB,e):
    p=P(bpm,seed);p.prog(0,56,86,72);p.prog(1,32,104);p.prog(2,24,92,44);p.prog(3,48,62,90);p.prog(D,0,70);t=0
    for sec,pr in enumerate([prA,prB,prA,prB]*4):
        for b,c in enumerate(pr):
            B,_=ac(c,2);_,G=ac(c,4);x=t+b*2;p.n(1,x,.7,B,98);p.n(1,x+1,.7,B-5 if b%2 else B+7,90)
            for a in(.5,1.5):p.n(2,x+a,.3,G,80)
            p.n(D,x+.5,.1,70,40);p.n(D,x+1.5,.1,70,40)
            if sec%4==3:p.n(3,x,1.9,[g+12 for g in G[:3]],54)
        rit=[[(0,.5),(.5,.5),(1,.5),(1.5,.5)],[(0,1),(1,.9)],[(0,.75),(.75,.25),(1,1)],[(0,1.9)]]
        mel(p,0 if sec%4!=1 else 3,pr,e,rit,2,t,74,82,third=1,leg=.8);t+=2*len(pr)
    p.save(f)
def flamenco(f,bpm,seed):
    p=P(bpm,seed);p.prog(0,24,104,70);p.prog(1,32,86);p.prog(2,24,86,44);p.prog(D,0,84);t=0;e=esc(4,'f')
    for sec,pr in enumerate([['Am','G','F','E']*2,['E','F','E','F','G','F','E','E'],['Am','G','F','E','Dm','Am','F','E']]*5):
        for b,c in enumerate(pr):
            B,_=ac(c,2);_,G=ac(c,3);x=t+b*3;p.n(1,x,1.3,B,90);p.n(1,x+2,.8,B+7,76)
            for a in(0,.5,1,2,2.5):p.n(2,x+a,.4,G+[G[0]+12],70 if a%1 else 82)
            for a,v in((1,78),(1.5,60),(2,80)):p.n(D,x+a,.1,39,v)
            for a in(0,.25,.5,2.5,2.75):p.n(D,x+a,.06,76,48)
            if b%4==3:p.n(D,x,.1,36,84)
        mel(p,0,pr,e,[[(0,.5),(.5,.25),(.75,.25),(1,.5),(1.5,.5),(2,1)],[(0,.5),(.5,.5),(1,.5),(1.5,.25),(1.75,.25),(2,.5),(2.5,.5)],[(0,1),(1,.5),(1.5,.5),(2,1)],[(0,.33),(.33,.33),(.66,.34),(1,1.8)]],3,t,71,86);t+=3*len(pr)
    p.save(f)
def tango(f,bpm,seed):
    p=P(bpm,seed);p.prog(0,23,96,72);p.prog(1,32,104);p.prog(2,0,86,46);p.prog(3,40,74,88);p.prog(4,48,50,64);t=0;e=esc(2,'m')
    for sec,pr in enumerate([['Dm','Dm','A7','A7','A7','A7','Dm','Dm'],['Gm','Gm','Dm','Dm','E7','A7','Dm','A7'],['Dm','D7','Gm','Gm','A7','A7','Dm','Dm']]*4):
        for b,c in enumerate(pr):
            B,_=ac(c,2);_,G=ac(c,3);x=t+b*4
            for a in range(4):p.n(1,x+a,.35,B if a%2==0 else B+7,92);p.n(2,x+a,.25,G,80 if a in(0,2) else 62)
            p.n(1,x+3.5,.3,B-1,80);p.n(2,x+3.5,.2,G,70)
            if sec%3==1:p.n(4,x,3.8,[g+12 for g in G[:3]],50)
        mel(p,0 if sec%2==0 else 3,pr,e,[[(0,.5),(.5,.25),(.75,.25),(1,1),(2.5,.5),(3,.5),(3.5,.5)],[(0,2),(2,.5),(2.5,.5),(3,1)],[(.5,.5),(1,.5),(1.5,.5),(2,1),(3,1)],[(0,3.5)]],4,t,70,84);t+=4*len(pr)
    p.save(f)
def bossa(f,bpm,seed):
    p=P(bpm,seed);p.prog(0,73,84,74);p.prog(1,32,96);p.prog(2,24,92,44);p.prog(3,11,66,90);p.prog(D,0,64);t=0;e=esc(0)
    for sec,pr in enumerate([['CM7','Am7','Dm7','G7']*2,['FM7','Em7','Dm7','G7','CM7','A7','Dm7','G7']]*5):
        for b,c in enumerate(pr):
            B,_=ac(c,2);_,G=ac(c,4);x=t+b*4;p.n(1,x,1.3,B,84);p.n(1,x+1.5,.5,B+7,72);p.n(1,x+2,1.3,B+7,80);p.n(1,x+3.5,.5,B,70)
            for a in((0,1,2.5,3.5) if b%2==0 else(.5,1.5,2.5)):p.n(2,x+a,.5,G,62)
            for a in range(8):p.n(D,x+a/2,.1,42,34)
            for a in((0,1.5,3) if b%2==0 else(1,2.5)):p.n(D,x+a,.1,37,54)
        mel(p,0 if sec%2==0 else 3,pr,e,[[(0,1.5),(1.5,.5),(2.5,1.5)],[(.5,.5),(1,.5),(1.5,1),(3,1)],[(0,2.5),(3,.5),(3.5,.5)],[(0,3)]],4,t,76,76);t+=4*len(pr)
    p.save(f)
def drama(f,bpm,seed):
    p=P(bpm,seed);p.prog(0,40,92,76);p.prog(1,43,92);p.prog(2,0,88,46);p.prog(3,48,84,64);p.prog(4,47,90);t=0;e=esc(9,'m')
    for sec,pr in enumerate([['Am','F','Dm','E7']*2,['Dm','Am','E7','Am','F','Dm','E7','E7']]*3):
        for b,c in enumerate(pr):
            B,_=ac(c,2);_,G=ac(c,3);x=t+b*4;p.n(1,x,3.8,B,80);p.n(3,x,3.9,[g+12 for g in G[:3]],66)
            for i in range(8):p.n(2,x+i/2,.6,[G[0],G[1],G[2],G[0]+12,G[1]+12,G[0]+12,G[2],G[1]][i],62)
            if b%4==0:p.n(4,x,1,B,92);p.n(4,x+3.5,.3,B,70)
        mel(p,0,pr,e,[[(0,2),(2,1),(3,1)],[(0,3),(3,.5),(3.5,.5)]],4,t,76,86,leg=1);t+=4*len(pr)
    p.save(f)
cumbia('cumbia1',96,5,['Am','Am','E7','E7','E7','E7','Am','Am'],['Dm','Dm','Am','Am','E7','E7','Am','A7'],esc(9,'m'))
cumbia('cumbia2',104,12,['C','C','G7','G7','G7','G7','C','C'],['F','F','C','C','G7','G7','C','C7'],esc(0),lead=22,cen=76)
cumbia('joropo',118,23,['Dm','Gm','A7','Dm']*2,['F','C','A7','Dm']*2,esc(2,'m'),lead=46,cen=74)
salsa('salsa',186,7,['Dm','G7','C','A7'],['F','G7','Em','A7'],esc(0))
salsa('merengue',150,9,['Am','E7','E7','Am'],['Dm','Am','E7','Am'],esc(9,'m'),mer=1)
mariachi('mariachi',116,3,['D','D','A7','A7','A7','A7','D','D'],['G','G','D','D','A7','A7','D','D'],esc(2))
mariachi('mariachi2',128,31,['G','G','D7','D7','D7','D7','G','G'],['C','C','G','G','D7','D7','G','G'],esc(7))
flamenco('flamenco',126,4);tango('tango',118,6);bossa('bossa',132,8);drama('drama',84,2)
