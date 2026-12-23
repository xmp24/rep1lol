import sys;sys.path.insert(0,'/home/claude')
import texto_vueltas as T
from PIL import Image,ImageFont,ImageFilter
import os
L='/home/claude/m4/lilita.ttf';T.FT=L;F=ImageFont.truetype(L,300);O='/mnt/user-data/outputs/'
def one(src,dst,a,b,maxw=1500,x=None,y=44,cap=205,pila=None):
    im=Image.open('/home/claude/cur/minis/'+src+'.png').convert('RGB');w,h=im.size;t=w*9/16
    if h>t: z=int((h-t)/2);im=im.crop((0,z,w,int(z+t)))
    im=im.resize((1920,1080),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2)).convert('RGBA');im.convert('RGB').save(dst.replace('.jpg','_SIN_TEXTO.jpg'),quality=94,subsampling=0)
    wa,wb=[F.getbbox(q)[2]-F.getbbox(q)[0] for q in(a,b)];g=52;k=min((maxw-g)/(wa+wb),cap/210);A,pa=T.line(a,wa*k,True,arc=.03);C,pb=T.line(b,wb*k,False,arc=.03);ha,hb=A.height-2*pa,C.height-2*pb;tot=wa*k+g+wb*k
    X=int((1920-tot)/2) if x is None else x;asc=[-F.getbbox(q,anchor='ls')[1]*k for q in(a,b)];des=[F.getbbox(q,anchor='ls')[3]*k for q in(a,b)]
    base=y+max(asc);ls=[(A,pa,X,base+des[0]-ha),(C,pb,int(X+wa*k+g),base+des[1]-hb)]
    if pila:
        A,pa=T.line(a,pila[0],True,arc=.03);C,pb=T.line(b,pila[1],False,arc=.03);ls=[(A,pa,x,y),(C,pb,x,y+A.height-2*pa+pila[2])]
    for _ in(0,1):
        for l,p,q,r in ls: im.alpha_composite(l,(max(0,q-p),max(0,int(r-p))),(max(0,p-q),max(0,int(p-r))))
    im.convert('RGB').save(dst,quality=94,subsampling=0)
P=O+'138_curioso_paraguay/';C=O+'139_curioso_camion/';G=O+'140_curioso_apagon/'
one('CU1',P+'miniatura_1.jpg','¿Y SI','AVANZA?');one('CU2',P+'miniatura_2.jpg','¿QUIÉN LA','MOVIÓ?',maxw=1300,x=60)
one('CU3',C+'miniatura_1.jpg','¡NO','FRENA!',x=60,y=60,pila=(400,740,46));one('CU4',C+'miniatura_2.jpg','¿LLEGA','VIVO?',maxw=1250,x=380,y=40,cap=185)
one('CU5',G+'miniatura_1.jpg','SE','CONTAGIA');one('CU6',G+'miniatura_2.jpg','ÚLTIMA','LUZ',maxw=1100,x=60,cap=190)
q=Image.new('RGB',(1280*1,1080))
for i,f in enumerate([P+'miniatura_1.jpg',P+'miniatura_2.jpg',C+'miniatura_1.jpg',C+'miniatura_2.jpg',G+'miniatura_1.jpg',G+'miniatura_2.jpg']): q.paste(Image.open(f).resize((640,360)),(i%2*640,i//2*360))
q.save('/tmp/minis.jpg',quality=88)
