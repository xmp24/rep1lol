import sys,cv2; F=sys.argv[2:]; sys.argv=['x','x']; import comp,time
for f in F: z=time.time(); im=comp.cuadro(int(f)); cv2.imwrite(f'/tmp/u{f}.jpg',im,[1,92]); print(f,time.time()-z)
