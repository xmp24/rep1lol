import hashlib,json,re
from guion import G
V=dict(ste='c2733ece161747cc97af3c90e3c84673',jov='eb0d6a8031af48e6b419def7f9ac5662',jo2='86c0c042702843dbad916e916caac9ad',loc='9db728ef21cf4784880dbc3c12b51e5c',luc='f69bca092b674168a8d02d61ca20943c',de='86a132379c9e497785d53a4d1e05a2c1',col='de3042eb048a4d37baf2e61d10183e23',ind='1da86bba49dd4775a0d2f460cd2b4ce4',nic='955096f5cb2642dd98dbd5c0b2d3c9ab',mex='ec0718028a2445fb9be8e8bfb56a0150',ser='ad2a0e367c664e1a88208e0311ef97ee',sem='4e41be2d0c8d4c76b51198330fcac6ce',adr='d85aae3c4f4d4c70860997c27554f533',jam='08b4100b4c3747fe84ed8b57d26a95ba',por='73e1adcbbded457888ec1151a4e4dc70',kor='c57e2f9342954ccc9d676b25b676f92c',cor='fefad6f759714a7f823836f9b64d7af9',uru='98c283fc477f49e59341c6dcef7f816c',pab='1bd666ea8ada44c789e0fec21cf78f33',jav='b8623413606443d5b15cdb4c35ad3c9a')
Q=dict(IT='ste',cab='jov',MC='luc',tdf='loc',LU='de',JM='col',MV='ind',QA='nic',SV='mex',tuc='jo2',AM='ser',mis='jov',NL='sem',CH='de',CR='adr',IE='jam',SL='jav',PA='col',CZ='de',ent='jo2',AE='nic',lrj='loc',PT='por',KR='kor',IS='sem',GT='mex',CU='adr',GR='ste',sde='loc',lpa='jo2',NP='ind',mdz='loc',cba='cor',UY='uru',RO='ser',GB='jam',scr='jov',bue='loc',EC='col',ES='pab',OM='nic')
EM=dict(sorpresa='[surprised, shouting]',chulo='[confident, cocky]',grito='[shouting, excited]',enfado='[angry]',duda='[confused]',risa='[laughing, excited]',triste='[sad, dramatic]')
q=[i for i,g in enumerate(G) if g[0]!='N']; h=len(q)//2
for n,ids in enumerate([q]):
    vs=[]; L=[]
    for i in ids:
        v=Q[G[i][0]]
        if v not in vs: vs.append(v)
        L.append(f'<|speaker:{vs.index(v)}|>{EM[G[i][1]]} {G[i][2]}')
    tx='\n'.join(L); p=f'/home/claude/w/q{n}.txt'; open(p,'w').write(tx)
    print(len(tx),'sha256:'+hashlib.sha256(tx.encode()).hexdigest()+':'+p); print(json.dumps([V[v] for v in vs]))
    json.dump(ids,open(f'q{n}.json','w'))
