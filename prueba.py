import sys
out,modo=sys.argv[1],sys.argv[2]; sys.argv=['mo.py','00','x','f','1']; exec(open('mo.py').read().split("if __name__=='__main__':")[0])
pinta(30.); L=[('US',-3.0,.9),('RU',-.35,1.25),('ES',2.05,.85),('TV',3.75,.55)]; G=[-1,0,1][int(modo)]
cam=((.35,-10.4,1.7),(.35,0,1.05),44) ; ROT=[0.,.42,.60][int(modo)]; EXS=[('feliz','plano','euforia','feliz'),('enfado','listo','pena','ilusion'),('susto','duda','ternura','miedo')][int(modo)]
if CA.__name__=='cara_v1': EXS=[{'pena':'verguenza','ilusion':'ternura'}.get(e,e) for e in EXS]

for c in QU:
    if c not in [l[0] for l in L] and c not in esc.PUBL: BO[c].location=(0,0,-60)
for (c,x,r),e in zip(L,EXS):
    o=BO[c]; ve2(o,True); th=math.atan2(cam[0][0]-x,0-cam[0][1]); o.location=(x,0,r); o.scale=(r,r,r); s=1 if c in('US','RU') else -1; o.rotation_euler=(0,0,th+ROT*s); K[c].pon(CA.EX[e],(.0 if modo=='0' else -.4*s,0),(.55,.1) if e in('euforia','feliz') and modo=='0' and c=='US' else 0.,0.)
camara(*cam); F=compone(None,cam); F=(np.clip(cv2.resize(F,(1920,1080),interpolation=3),0,1)*255).astype(np.uint8); cv2.imwrite(out,F)
