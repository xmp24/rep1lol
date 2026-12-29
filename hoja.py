import sys,glob; from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/*.jpg')); n=int(sys.argv[3]); w,h=Image.open(F[0]).size; H=Image.new('RGB',(n*w,-(-len(F)//n)*h))
for i,f in enumerate(F): im=Image.open(f); ImageDraw.Draw(im).text((6,4),f"{int(f[-9:-4])/30:.1f}",fill=(255,0,0)); H.paste(im,(i%n*w,i//n*h))
H.save(sys.argv[2],quality=88)
