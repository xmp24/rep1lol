cat > gibs.py <<'P'
import sys,requests,numpy as np,cv2,concurrent.futures as cf
S=requests.Session()
def tile(l,d,m,z,y,x,ext):
    for k in range(6):
        try:
            r=S.get(f'https://gibs.earthdata.nasa.gov/wmts/epsg4326/best/{l}/default/{d}/{m}/{z}/{y}/{x}.{ext}',timeout=30)
            if r.status_code==200:
                i=cv2.imdecode(np.frombuffer(r.content,np.uint8),cv2.IMREAD_COLOR)
                if i is not None: return i
            e=r.status_code
        except Exception as ex: e=str(ex)[:60]
    print('fallo',l,z,y,x,e); return np.zeros((512,512,3),np.uint8)
def zona(l,d,m,z,lo0,lo1,la0,la1,ext='jpeg'):
    g=288/2**z; X0,X1=int((lo0+180)//g),int(-(-(lo1+180)//g)); Y0,Y1=int((90-la1)//g),int(-(-(90-la0)//g)); n=(Y1-Y0,X1-X0); O=np.zeros((n[0]*512,n[1]*512,3),np.uint8)
    with cf.ThreadPoolExecutor(24) as p:
        J={p.submit(tile,l,d,m,z,y,x,ext):(y-Y0,x-X0) for y in range(Y0,Y1) for x in range(X0,X1)}
        for j in cf.as_completed(J): a,b=J[j]; O[a*512:a*512+512,b*512:b*512+512]=j.result()
    k=512/g; a=int(round((90-la1-Y0*g)*k)); b=int(round((lo0+180-X0*g)*k)); return O[a:a+int(round((la1-la0)*k)),b:b+int(round((lo1-lo0)*k))]
W=sys.argv[1]; B='BlueMarble_ShadedRelief_Bathymetry'
if W=='dia': i=zona(B,'2004-08','500m',5,-180,180,-90,90); print(i.shape,i.mean()); cv2.imwrite('salida/dia.jpg',i,[1,93])
if W=='noc':
    i=zona('VIIRS_Black_Marble','2016-01-01','500m',4,-180,180,-90,90,'png'); 
    if i.mean()<1: i=zona('VIIRS_CityLights_2012','2012-01-01','500m',4,-180,180,-90,90)
    print(i.shape,i.mean()); cv2.imwrite('salida/noche.jpg',cv2.resize(cv2.cvtColor(i,6),(8192,4096),interpolation=cv2.INTER_AREA),[1,93])
if W=='alp': i=zona(B,'2004-08','500m',7,0,22,38,54); print(i.shape,i.mean()); cv2.imwrite('salida/alpes.jpg',i,[1,93])
if W=='roc': i=zona(B,'2004-08','500m',7,-132,-98,32,56); print(i.shape,i.mean()); cv2.imwrite('salida/rocosas.jpg',i,[1,92])
P
pip install -q requests >/dev/null; python3 gibs.py $1; ls -la salida
