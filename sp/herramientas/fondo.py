# Fondo de mapa (mismo estilo que region.jpg) para que alrededor del mapa haya tierra y mar de verdad, sin mesa.
# uso: fondo.py merc OUT.jpg            -> mundo Mercator de los agujeros (caja x -3200..MW+3200, y -4600..MH+4600, a 1/3)
#      fondo.py laea OUT.jpg sN MARGEN   -> mapa LAEA del Short N con MARGEN km alrededor
import sys,json,math
import numpy as np
src=open('herramientas/mapa_laea.py').read(); src=src[:src.index('K,O0,A0,X0,X1,Y0,Y1')]
sys.argv=[sys.argv[0],'datos/paises_mapa.json','/tmp','/tmp']+sys.argv[1:]
modo,SALIDA=sys.argv[4],sys.argv[5]
exec(src)
if modo=='merc':
    K0=28.;MW,MH=9436,4436;q=3.;W=int((MW+6400)/q);H=int((MH+9200)/q)
    m66=math.degrees(math.log(math.tan(math.pi/4+math.radians(66)/2)))
    def inv(i,j):
        X=-3200+i*q;Y=-4600+j*q;lon=X/K0-132;md=m66-Y/K0;lat=math.degrees(2*math.atan(math.exp(math.radians(md)))-math.pi/2);return lon,lat
    ii,jj=np.meshgrid((np.arange(W//8)+.5)*8,(np.arange(H//8)+.5)*8)
    LON=(ii*q-3200)/K0-132;MD=m66-(jj*q-4600)/K0;LAT=np.degrees(2*np.arctan(np.exp(np.radians(MD)))-np.pi/2).astype(np.float32);LON=((LON+180)%360-180).astype(np.float32)
    P0=P;PP=[]
    for d in (-360,0,360):
        for c in P0: PP.append({'n':c['n'],'p':[[[[x+d,y] for x,y in r] for r in pol] for pol in c['p']]})
    P[:]=PP
    def pr(o,a):
        a=max(-85,min(85,a));return ((o+132)*K0+3200)/q,((m66-math.degrees(math.log(math.tan(math.pi/4+math.radians(a)/2))))*K0+4600)/q
    im=hacer(W,H,pr,LON,LAT,K0/q);im.save(SALIDA,quality=86);print(W,H)
else:
    N=sys.argv[6];MG=float(sys.argv[7]);c=json.load(open(f'src/shorts/{N}_cfg.json'));g=json.load(open(f'src/shorts/{N}_geo.json'))
    O0,A0=c['mapa']['C'];X0,X1,Y0,Y1=g['rect'];X0-=MG;X1+=MG;Y0-=MG;Y1+=MG
    K=3600/max(X1-X0,Y1-Y0)
    W=int((X1-X0)*K);H=int((Y1-Y0)*K);RT=6371.;q=8;f0=np.radians(A0)
    xx,yy=np.meshgrid(X0+(np.arange(W//q)+.5)*q/K,-(Y0+(np.arange(H//q)+.5)*q/K))
    r=np.maximum(np.hypot(xx,yy),1e-6);cc=2*np.arcsin(np.clip(r/(2*RT),0,1))
    LAT=np.degrees(np.arcsin(np.clip(np.cos(cc)*np.sin(f0)+yy*np.sin(cc)*np.cos(f0)/r,-1,1))).astype(np.float32)
    LON=(O0+np.degrees(np.arctan2(xx*np.sin(cc),r*np.cos(f0)*np.cos(cc)-yy*np.sin(f0)*np.sin(cc)))).astype(np.float32);LON=(LON+180)%360-180
    def pr(o,a):
        l,f=math.radians(o-O0),math.radians(max(-89.9,min(89.9,a)));d=1+math.sin(f0)*math.sin(f)+math.cos(f0)*math.cos(f)*math.cos(l)
        if d<.12: return None
        k=math.sqrt(2/d)*RT;return (k*math.cos(f)*math.sin(l)-X0)*K,(-k*(math.cos(f0)*math.sin(f)-math.sin(f0)*math.cos(f)*math.cos(l))-Y0)*K
    im=hacer(W,H,pr,LON,LAT,K*111);im.save(SALIDA,quality=86);print(W,H,K)
