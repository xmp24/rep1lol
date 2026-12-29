"""guion_n.txt + voces → tl_n.json: cinco escenas nuevas en base de tiempo propia (empiezan donde empezaba la vieja)"""
import json,os,re
import tl
src=open('tl.py').read().replace("'lineas.json'","'lineas_n.json'").replace("'guion.txt'","'_g.txt'")
g=open('guion_n.txt').read(); K=re.findall(r'^=(\w+)\|(\d+)$',g,re.M); O=[]
for l in g.split('\n'):
    if l[:1]=='=': l=l.split('|')[0]+'|0'
    if l[:1]=='@': l='US E|x|y'      # sólo marca que hay frase; q sale de lineas_n
    O.append(l)
open('_g.txt','w').write('\n'.join(O)); ns={'__name__':'x'}; exec(src,ns); ns['RAD']['DE']=.80; E=ns['hace'](); V=json.load(open('tl.json')); t_v={s['k']:s['t0'] for s in V}
N=[]
for s,(n,k) in zip(E,K):
    d=t_v[k]-s['t0']; f=lambda x:round(x+d,3)
    s=dict(s,k=k,n={'vias':'estacion','canon':'canon2','mercado':'cocina'}.get(n,n)); s['t1']=round(round(f(s['t1'])*30)/30,3); s['t0']=t_v[k]
    s['L']=[[f(l[0])]+l[1:] for l in s['L']]; s['M']=[[f(m[0])]+m[1:] for m in s['M']]; s['C']=[[f(c[0]),c[1]] for c in s['C']]; s['V']=[[f(v[0]),v[1]] for v in s['V']]; s['X']=[[f(v[0]),v[1]] for v in s['X']]
    if 'tit' in s: s['tit'][2]=f(s['tit'][2])
    if k=='18': s['V'].append([round(s['t0']-9,3),'limpia']); s['t1']=round(round((s['t1']-.35)*30)/30,3)
    N.append(s)
# marcador por escena: su punto en la hora nueva; los posteriores, lejos
MA=json.load(open('marcador.json')); PT={'04':'World, two.','10':'World four, USA... ONE!','13':'World four, USA two!','21':'World FIVE,'}
for s in N:
    k=s['k']; fin=next(x['t1'] for x in V if x['k']==k); M=[[a,b] for a,b in MA if a<s['t0']]; r=MA[len(M):]
    if k in PT: a=next(l[0] for l in s['L'] if l[5].startswith(PT[k]))+.25; M.append([round(a,3),r[0][1]]); r=r[1:]
    json.dump(M+[[a+5000,b] for a,b in r],open(f'marcador_{k}.json','w'))
json.dump(N,open('tl_n.json','w')); 
for s in N: print(s['k'],s['n'],s['t0'],round(s['t1']-s['t0'],2),'planos',len(s['C']),s['Q']); [print('   ',i,round(c[0]-s['t0'],2),c[1]) for i,c in enumerate(s['C'])]
# plano rehecho de Tuvalu (08)
s=json.loads(json.dumps(next(x for x in V if x['k']=='08'))); D=json.load(open('voz/dur.json')); A=344.3; ln=next(l for l in s['L'] if l[4]=='120'); B=round(round((A+.62+D['x5']+.28)*30)/30,3)
i=s['L'].index(ln); s['L'][i:i+1]=[[ln[0],D['120a'],'TV','ternura','120a','I saw'],[A+.62,D['x5'],'TV','ternura','x5','A billion people carried you away. And you got up.']]; s['C']=[c for c in s['C'] if c[0]<A+.1]+[[B+.5,['w']]]; json.dump([s],open('tl_08.json','w')); print('08:',round(A*30),round(B*30))
