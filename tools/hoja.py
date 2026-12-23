# hoja.py N out.jpg [cols] : junta tmp/f/N_*.jpeg
import sys,glob
from PIL import Image,ImageDraw
n,o=sys.argv[1:3];F=sorted(glob.glob(f'/home/claude/p120/sp/tmp/f/{n}_*.jpeg'));c=int(sys.argv[3]) if len(sys.argv)>3 else 7;a,b=270,480
h=Image.new('RGB',(a*c,b*-(-len(F)//c)));d=ImageDraw.Draw(h)
for i,f in enumerate(F): h.paste(Image.open(f).resize((a,b)),(i%c*a,i//c*b));d.text((i%c*a+6,i//c*b+4),str(int(f[-10:-5])/100),fill='#fff',stroke_width=2,stroke_fill='#000')
h.save(o,quality=85)
