import sys,glob
from PIL import Image,ImageDraw
f=sorted(glob.glob('/home/claude/p120/out/t/f/*.jpeg'));c=4;n=int(sys.argv[1]) if len(sys.argv)>1 else 28
for h in range(0,len(f),n):
    g=f[h:h+n];w,q=Image.open(g[0]).size;I=Image.new('RGB',(w*c,q*((len(g)+c-1)//c)))
    for i,x in enumerate(g): m=Image.open(x);ImageDraw.Draw(m).text((w-60,q-14),str(int(x[-10:-5])/100),fill='yellow');I.paste(m,((i%c)*w,(i//c)*q))
    I.save(f'/home/claude/p120/tmp/L{h//n}.jpg',quality=86)
print(len(f))
