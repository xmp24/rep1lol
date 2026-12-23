# hojas.py CARPETA out.jpg : una fila por short
import sys,glob,os
from PIL import Image,ImageDraw
F={}
for f in sorted(glob.glob(sys.argv[1]+'/*.jpeg')): F.setdefault(os.path.basename(f)[:-11],[]).append(f)
c=max(map(len,F.values()));a,b=190,338;h=Image.new('RGB',(a*c,b*len(F)));d=ImageDraw.Draw(h)
for r,(k,v) in enumerate(F.items()):
    for i,f in enumerate(v): h.paste(Image.open(f).resize((a,b)),(i*a,r*b));d.text((i*a+4,r*b+3),k+' '+str(int(f[-10:-5])/100),fill='#fff',stroke_width=2,stroke_fill='#000')
h.save(sys.argv[2],quality=86);print(h.size)
