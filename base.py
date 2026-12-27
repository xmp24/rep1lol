import os; os.environ['OPENCV_IO_MAX_IMAGE_PIXELS']=str(2**40)
import sys,requests,numpy as np,cv2,json,time,concurrent.futures as cf
S=requests.Session(); S.headers['User-Agent']='Mozilla/5.0 map-bake'
a=requests.adapters.HTTPAdapter(pool_connections=32,pool_maxsize=32); S.mount('https://',a)
def baja(u,f=1):
    e=''
    for k in range(7):
        try:
            r=S.get(u,timeout=30)
            if r.status_code==200:
                i=cv2.imdecode(np.frombuffer(r.content,np.uint8),f)
                if i is not None: return i
            e=r.status_code
        except Exception as ex: e=str(ex)[:50]
        time.sleep(.4*k)
    print('FALLO',u,e); return None
def gibs(lo0,lo1,la0,la1,z,W,H):
    g=288/2**z; X0,X1=int((lo0+180)//g),int(-(-(lo1+180)//g)); Y0,Y1=int((90-la1)//g),int(-(-(90-la0)//g)); O=np.zeros(((Y1-Y0)*512,(X1-X0)*512,3),np.uint8)
    def t(p): return p,baja(f'https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/BlueMarble_ShadedRelief_Bathymetry/default/2004-08/500m/{z}/{p[0]}/{p[1]}.jpeg')
    with cf.ThreadPoolExecutor(24) as P:
        for (y,x),i in P.map(t,[(y,x) for y in range(Y0,Y1) for x in range(X0,X1)]):
            if i is not None: O[(y-Y0)*512:(y-Y0+1)*512,(x-X0)*512:(x-X0+1)*512]=i
    k=512/g; a,b=(90-la1-Y0*g)*k,(lo0+180-X0*g)*k; C=O[int(round(a)):int(round(a+(la1-la0)*k)),int(round(b)):int(round(b+(lo1-lo0)*k))]; return C if C.shape[1]==W and C.shape[0]==H else cv2.resize(C,(W,H),interpolation=cv2.INTER_AREA if C.shape[1]>W else cv2.INTER_CUBIC)
def merc(url,z,lo0,lo1,la0,la1,W,H,alt=False):
    n=2**z; my=lambda la:(.5-np.log(np.tan(np.pi/4+np.radians(np.clip(la,-85.05,85.05))/2))/(2*np.pi))*n; mx=lambda lo:(lo+180)/360*n; X0,X1=int(mx(lo0)),int(np.ceil(mx(lo1))); Y0,Y1=int(my(la1)),min(n,int(np.ceil(my(la0)))); O=np.zeros(((Y1-Y0)*256,(X1-X0)*256),np.float32) if alt else np.zeros(((Y1-Y0)*256,(X1-X0)*256,3),np.uint8)
    def t(p):
        i=baja(url.format(z=z,x=p[1]%n,y=p[0]))
        if i is not None and alt: i=i.astype(np.float32); i=i[:,:,2]*256+i[:,:,1]+i[:,:,0]/256-32768
        return p,i
    with cf.ThreadPoolExecutor(20) as P:
        for (y,x),i in P.map(t,[(y,x) for y in range(Y0,Y1) for x in range(X0,X1)]):
            if i is not None: O[(y-Y0)*256:(y-Y0+1)*256,(x-X0)*256:(x-X0+1)*256]=i
    # filas por trozos: remap solo admite 32767
    la=la1-(np.arange(H)+.5)*(la1-la0)/H; lo=lo0+(np.arange(W)+.5)*(lo1-lo0)/W; ys=((my(la)-Y0)*256-.5).astype(np.float32); xs=((mx(lo)-X0)*256-.5).astype(np.float32); s=O.shape[1]/W
    if s>1.4: O=cv2.GaussianBlur(O,(0,0),.36*s)
    return cv2.remap(O,np.tile(xs,(H,1)),np.tile(ys[:,None],(1,W)),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
ALT='https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'; S2='https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg'
NE='https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/'
def polis(f):
    for t in range(12):
        try: G=S.get(NE+f,timeout=120).json(); break
        except Exception as e: print('reintento',f,str(e)[:60]); time.sleep(4+t*3)
    o=[]
    for q in G['features']:
        g=q['geometry']
        if g is None: continue
        for p in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]): o.append([np.array(r)[:,:2] for r in p])
    return o
TI=polis('ne_10m_land.geojson')+polis('ne_10m_minor_islands.geojson'); LG=polis('ne_10m_lakes.geojson')
def mascara(lo0,la1,k,W,H,y0=0):
    """tierra 0-255 con antialias; tramo de H filas desde y0"""
    m=np.zeros((H,W),np.uint8); Q=16
    for L_,v in((TI,255),(LG,0)):
        for p in L_:
            r=p[0]; 
            if r[:,0].max()<lo0 or r[:,0].min()>lo0+W/k or (la1-r[:,1].min())*k<y0-4 or (la1-r[:,1].max())*k>y0+H+4: continue
            if v==0 and (np.ptp(r[:,0])*np.ptp(r[:,1])*k*k<40): continue
            P=[np.round(np.stack([(s[:,0]-lo0)*k-.5,(la1-s[:,1])*k-.5-y0],1)*Q).clip(-2e8,2e8).astype(np.int32) for s in p]; cv2.fillPoly(m,P,v,cv2.LINE_AA,4)
    return m
RP=np.array([0,45,130,300,900,2000,3200,4400,5600,7000,11000],float); RC=np.array([[62,208,250],[34,188,247],[20,160,238],[14,128,226],[11,104,212],[9,80,190],[7,60,160],[6,42,126],[5,28,96],[4,18,72],[2,8,44]],float)[:,::-1]
def pinta(bm,al,ti):
    """bm BGR u8, al metros, ti tierra"""
    f=bm.astype(np.float32); d=np.maximum(-al,0); mar=np.stack([np.interp(d,RP,RC[:,k]) for k in range(3)],-1).astype(np.float32); L=cv2.cvtColor(bm,cv2.COLOR_BGR2GRAY).astype(np.float32); 
    lo=cv2.GaussianBlur(cv2.resize(L,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),5); lo=cv2.resize(lo,(L.shape[1],L.shape[0]),interpolation=cv2.INTER_LINEAR); mar*=np.clip(1+(L-lo)/(lo+22)*.55,.72,1.4)[...,None]
    g=(.114*f[...,0]+.587*f[...,1]+.299*f[...,2])[...,None]; nieve=np.clip((g-150)/60,0,1); t=g+(f-g)*(1.32*(1-nieve)+nieve); t=255*np.clip(t/255,0,1)**.86*np.array([.90,1.02,1.0]); t=t*(1-nieve)+np.clip(g*1.06,0,250)*nieve
    a=ti.astype(np.float32)[...,None]/255; return np.clip(mar*(1-a)+t*a,0,255).astype(np.uint8)
def guarda_alt(a,f): cv2.imwrite(f,np.clip(a+12000,0,65535).astype(np.uint16),[cv2.IMWRITE_PNG_COMPRESSION,7]); print(f,a.shape,a.min(),a.max(),os.path.getsize(f)/1e6)
W=sys.argv[1]
if W=='alt':
    A=merc(ALT,6,-180,180,-90,90,12288,6144,True); A[-280:]=np.maximum(A[-280:],2500); guarda_alt(A[:,:6144],'salida/altW.png'); guarda_alt(A[:,6144:],'salida/altE.png')
elif W in('W','E'):
    lo0=-180 if W=='W' else 0; k=40960/360; n=20480; B=gibs(lo0,lo0+180,-90,90,6,n,n); print('bm',B.mean()); A=merc(ALT,6,lo0,lo0+180,-90,90,8192,8192,True); print('alt ok')
    for y in range(0,n,1024):
        ys=(np.arange(y,y+1024)+.5)*8192/n-.5; a=cv2.remap(A,np.tile(((np.arange(n)+.5)*8192/n-.5).astype(np.float32),(1024,1)),np.tile(ys.astype(np.float32)[:,None],(1,n)),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); B[y:y+1024]=pinta(B[y:y+1024],a,mascara(lo0,90,k,n,1024,y))
    cv2.imwrite(f'salida/base{W}.jpg',B,[1,91]); print(os.path.getsize(f'salida/base{W}.jpg')/1e6)
else:
    lo0,lo1,la0,la1,k,src,zt,za,ka=json.loads(sys.argv[2]); w,h=int(round((lo1-lo0)*k)),int(round((la1-la0)*k)); wa,ha=int((lo1-lo0)*ka),int((la1-la0)*ka); A=merc(ALT,za,lo0,lo1,la0,la1,wa,ha,True)
    B=gibs(lo0,lo1,la0,la1,7,w,h) if src=='bm' or 1 else None
    if src=='s2':
        s=merc(S2,zt,lo0,lo1,la0,la1,w,h); print('s2',s.mean()); q=lambda i:cv2.resize(cv2.GaussianBlur(cv2.resize(i,(w//16,h//16),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),w/16/7),(w,h),interpolation=cv2.INTER_LINEAR); B=np.clip(s*np.clip((q(B)+8)/(q(s)+8),.55,1.7)*1.05,0,255).astype(np.uint8)
    B=pinta(B,cv2.resize(A,(w,h),interpolation=cv2.INTER_CUBIC),mascara(lo0,la1,k,w,h)); cv2.imwrite(f'salida/{W}.jpg',B,[1,92]); guarda_alt(A,f'salida/{W}_a.png'); json.dump([lo0,lo1,la0,la1],open(f'salida/{W}.json','w')); print(B.shape,B.mean(),os.path.getsize(f'salida/{W}.jpg')/1e6)
