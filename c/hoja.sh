AS=${AS:-../ast} python3 comp.py hoja /tmp/$1.jpg $(python3 muestra.py $2 $3 $4) 2>&1 | grep -v cp:; python3 - $1 <<'E'
import cv2,sys
a=cv2.imread(f'/tmp/{sys.argv[1]}.jpg'); cv2.imwrite(f'/tmp/{sys.argv[1]}.jpg',cv2.resize(a,(1600,int(a.shape[0]*1600/a.shape[1])),interpolation=cv2.INTER_AREA),[1,85])
E
