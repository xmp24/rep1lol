import json,numpy as np,soundfile as sf,copy
O=json.load(open('../dbrob/tl.json'));I=O['I'];E=json.load(open('L_en.json'));SR=48000;W='/home/claude/tts/w/'
N=[];VO={};SPD={};t=I[0]['t'];mp={}
G=[round(b['t']-a['t']-a['d'],3) for a,b in zip(I,I[1:])]
def lim(x):
    n=len(x)//240;e=np.sqrt((x[:n*240].reshape(n,240)**2).mean(1));on=np.where(e>max(np.percentile(e,95)*.05,1e-3))[0];return x[max(0,on[0]*240-1200):on[-1]*240+3000]
AU={}
import subprocess
def vel(x,v): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={v}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).astype(float)
for k,(l,e) in enumerate(zip(I,E)):
    n=dict(l);n['id']=e['id'];n['tx']=e['tx'];n['to']=e['t'];n['t']=round(t,3)
    if l['mudo']: d=1.0
    else:
        x=lim(vel(sf.read(W+e['id']+'.wav')[0],1.165 if l['c']=='N' else 1.09));f=SR//60;m=len(x)//f;en=np.sqrt((x[:m*f].reshape(m,f)**2).mean(1));en=(en/(np.percentile(en,95)+1e-9)).clip(0,1);VO[e['id']]=dict(c=l['c'],env=[round(float(v),2) for v in en]);d=round(len(x)/SR,2);r=np.sqrt((x[np.abs(x)>.01]**2).mean());AU[e['id']]=x*.11/r
    n['d']=d;mp[l['id']]=n;N.append(n);t+=d+(G[k] if k<len(G) else 0)
def org(T): return max([l for l in I if l['t']<=T+.3],key=lambda l:l['t'])
RB=[]
for z in O['RB']: l=org(z['t']);n=mp[l['id']];z=dict(z);z['t']=round(n['t']+n['d']-.1,2);RB.append(z)
TD=[]
for z in O['TD']: l=org(z['t']);n=mp[l['id']];z=dict(z);z['t']=round(n['t']+n['d']-.2,2);TD.append(z)
DT=['10 KILOS EVERY YEAR','TEXAS WAS MEXICAN','STOLEN IN 1911','8 MILLION OBJECTS','THE DOORMATS ARE DANISH','LONDON, 1863','MIRRORS TO STEAL THE SUN','30 MILLILITERS','322 METERS','CROOKED ON PURPOSE','4 MILLION LOST ITEMS','IMPORTED SAND','ALMOST 100 YEARS FIGHTING','CARS FROM THE FIFTIES','HUNDREDS OF MILLIONS','ALMOST NO FORESTS','3,000 KINDS OF POTATO','“NO KANGAROOS HERE”','TOMATL AND XOCOLATL','CHINESE INVENTIONS','ZERO COMES FROM INDIA']
DA=[]
for z,s in zip(O['DA'],DT): l=org(z['t']);n=mp[l['id']];DA.append(dict(t=round(n['t']+n['d']*.55,3),s=s,f=round(n['t']+n['d']+.35,2)))
HT=['','THE MATE','TEXAS','THE CHEESE','THE MONA LISA','UNITED KINGDOM','THE ALLEN KEY','THE SAUNA','FOOTBALL','THE SUN','THE SUNBED','THE COFFEE','A MOUNTAIN','THE TOWER','THE VATICAN','JAPAN','THE GEESE','SAND','THE BAKLAVA','THE DESSERT','THE CARS','CRICKET','A FOREST','PERU','THE KANGAROO','MEXICO AGAIN','CHINA','INDIA','THE CHAOS','THE BANK','EVERYTHING BACK','']
CH=[]
for k,(r,h) in enumerate(zip(O['CH'],HT)):
    z=dict(r);z['h']=h;i=next(i for i,l in enumerate(I) if l['r']==k);z['t0']=round(N[i]['t']-(I[i]['t']-r['t0']),2)
    if 'tt' in r: l=I[5];z['tt']=round(N[5]['t']+N[5]['d']*(r['tt']-l['t'])/l['d'],3)
    if 'cae' in r: l=org(r['cae']);z['cae']=round(mp[l['id']]['t']+(r['cae']-l['t']),2)
    CH.append(z)
for a,b in zip(CH,CH[1:]): a['t1']=b['t0']
FIN=round(N[-1]['t']+N[-1]['d']+(O['FIN']-I[-1]['t']-I[-1]['d']),2);CH[-1]['t1']=round(FIN-.05,2)
FX=[];n=0
for i,c in enumerate(CH):
    if i: FX.append((['Swoosh_01.wav','Swoosh_04.wav'][i%2],c['t0']-.12,.12))
for i,z in enumerate(RB): FX+=[(['TOONBoing_BounceCartoony_01.wav','TOONBoing_BounceCartoony_02.wav','TOONBoing_BounceCartoony_03.wav'][i%3],z['t'],.12),('k_pepSound1.wav',z['t']+z['d']*.95,.10)]
for z in TD: FX.append(('WhooshSmall_02.wav',z['t'],.14))
for z in DA: FX.append(('k_pepSound2.wav',z['t'],.09))
json.dump(dict(I=N,CH=CH,RB=RB,TD=TD,DA=DA,FX=FX,FIN=FIN),open('tl.json','w'),ensure_ascii=False);json.dump(VO,open('vo_es.json','w'));np.savez('au.npz',**AU);print(FIN,O['FIN'],CH[0],CH[3])
