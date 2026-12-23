# hoja.py CARPETA PREFIJO out.jpg [cols] [ancho]
import sys,glob
from PIL import Image,ImageDraw
d0,n,o=sys.argv[1:4];F=sorted(glob.glob(f'{d0}/{n}_*.jpeg'));c=int(sys.argv[4]) if len(sys.argv)>4 else 8;a=int(sys.argv[5]) if len(sys.argv)>5 else 240;b=a*16//9
h=Image.new('RGB',(a*c,b*-(-len(F)//c)));d=ImageDraw.Draw(h)
for i,f in enumerate(F): h.paste(Image.open(f).resize((a,b)),(i%c*a,i//c*b));d.text((i%c*a+6,i//c*b+4),str(int(f[-10:-5])/100),fill='#fff',stroke_width=2,stroke_fill='#000')
h.save(o,quality=84)
