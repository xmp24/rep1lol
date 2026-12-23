import sys
from PIL import Image
o=sys.argv[1];I=[Image.open(f).convert('RGB') for f in sys.argv[2:]];w=900;I=[i.resize((w,int(i.height*w/i.width))) for i in I];c=2;h=max(i.height for i in I);S=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for k,i in enumerate(I): S.paste(i,(k%c*w,k//c*h))
S.save(o,quality=78);print(S.size)
