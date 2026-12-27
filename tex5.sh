pip install -q requests >/dev/null
python3 - <<'P'
import requests,numpy as np,cv2,concurrent.futures as cf
S=requests.Session(); z=5; n=32; O=np.zeros((n*256,n*256),np.float32)
def t(x,y):
    for k in range(5):
        try:
            r=S.get(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png',timeout=30); i=cv2.imdecode(np.frombuffer(r.content,np.uint8),1).astype(np.float32); return x,y,i[:,:,2]*256+i[:,:,1]+i[:,:,0]/256-32768
        except Exception as e: pass
    print('fallo',x,y); return x,y,np.zeros((256,256),np.float32)
with cf.ThreadPoolExecutor(24) as p:
    for x,y,i in p.map(lambda a:t(*a),[(x,y) for x in range(n) for y in range(n)]): O[y*256:y*256+256,x*256:x*256+256]=i
W,H=8192,4096; la=np.radians(90-(np.arange(H)+.5)*180/H).clip(-1.483,1.483); my=(.5-np.log(np.tan(np.pi/4+la/2))/(2*np.pi))*n*256-.5; mx=np.arange(W,dtype=np.float32)
M=cv2.remap(O,np.tile(mx,(H,1)),np.tile(my.astype(np.float32)[:,None],(1,W)),cv2.INTER_LINEAR); print(M.min(),M.max()); cv2.imwrite('salida/alt.jpg',(M.clip(0,6375)/25).astype(np.uint8),[1,96])
P
ls -la salida
