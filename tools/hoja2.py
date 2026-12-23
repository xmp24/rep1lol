import sys,glob,os
from PIL import Image,ImageDraw
F={}
for f in sorted(glob.glob(sys.argv[1]+'/*.jpeg')): F.setdefault(os.path.basename(f)[:-11],[]).append(f)
for k,v in F.items():
    a,b=280,498;C=7;h=Image.new('RGB',(a*C,b*((len(v)+C-1)//C)));d=ImageDraw.Draw(h)
    for i,f in enumerate(v): x,y=i%C*a,i//C*b;h.paste(Image.open(f).resize((a,b)),(x,y));d.text((x+4,y+3),str(int(f[-10:-5])/100),fill='#fff',stroke_width=2,stroke_fill='#000')
    h.save(f'{sys.argv[2]}/hoja_{k}.jpg',quality=86)
