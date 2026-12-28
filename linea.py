import json,os
C=os.environ.get('C','w'); V=json.load(open('vo.json')); I=[]; T={}
def L(i,t,e): v=V[i]; I.append(dict(id=i,c=v['c'],t=round(t,3),d=v['d'],tx=v['tx'],e=e,r=0,a='')); T[i]=t; T[i+'f']=t+v['d']; return t+v['d']
if C=='w':
    t=L('w0',.06,'feliz')+.10
    for a,b,e in(('w1','w2','feliz'),('w3','w4','listo'),('w5','w6','alucina'),('w7','w8','susto'),('w9','w10','feliz'),('w11','w12','meh')): t=L(a,t,'feliz')+.06; t=L(b,t,e)+.16
    t=L('w13',t,'feliz')+.22; t=L('w14',t,'enfado')+.12; t=L('w15',t,'feliz')+.30
elif C=='z':
    t=L('z0',.06,'triste')+.08; t=L('z1',t,'feliz')+.12; t=L('z2',t,'miedo')+.10; t=L('z3',t,'susto')-.15; t=L('z4',t,'feliz')+.12; t=L('z5',t,'miedo')+.05; t=L('z6',t,'susto')+.05; t=L('z7',t,'feliz')+.08; t=L('z8',t,'miedo')+.03; t=L('z9',t,'miedo')+.22; t=L('z10',t,'meh')+.10; t=L('z11',t,'feliz')+.22; t=L('z12',t,'susto')+.95; t=L('z13',t,'meh')+.10; t=L('z14',t,'listo')+.10
elif C=='s':
    t=L('s0',.06,'feliz')+1.15; t=L('s1',t,'feliz')+.35; t=L('s2',t,'listo')+.10; t=L('s3',t,'enfado')+.08; t=L('s4',t,'feliz')+1.0; t=L('s5',t,'feliz')+.35; t=L('s6',t,'listo')+.06; t=L('s7',t,'listo')+.10; t=L('s8',t,'feliz')+.35; t=L('s9',t,'feliz')+.75; t=L('s10',t,'alucina')+.30; t=L('s11',t,'feliz')+.12; t=L('s12',t,'susto')+.10; t=L('s13',t,'feliz')+.10; t=L('s14',t,'enfado')+.30
FIN=round(t,2); IT=[l['t'] for l in I]; VO={i:dict(env=V[i]['env']) for i in V}; CH=[dict(t0=0,t1=FIN,c='',h='')]
if __name__=='__main__': print(C,FIN,[(l['id'],l['t']) for l in I])
