set -x
E=https://eoimages.gsfc.nasa.gov/images/imagerecords
c(){ curl -sSL --retry 4 -A "Mozilla/5.0" -o $1 "$2"; ls -la $1; file $1; }
c d.jpg $E/73000/73751/world.topo.bathy.200407.3x21600x10800.jpg
c n.jpg $E/144000/144898/BlackMarble_2016_3km.jpg
c n2.jpg $E/79000/79765/dnb_land_ocean_ice.2012.13500x6750.jpg
c c.tif $E/57000/57747/cloud_combined_8192.tif
c c2.jpg $E/57000/57747/cloud_combined_2048.jpg
c e.png $E/73000/73934/gebco_08_rev_elev_21600x10800.png
c bt.jpg $E/73000/73751/world.topo.bathy.200407.3x5400x2700.jpg
python3 - <<'P'
import os; os.environ['OPENCV_IO_MAX_IMAGE_PIXELS']=str(2**40)
import cv2
def s(a,b,w,g=0,q=93):
    i=cv2.imread(a,0 if g else 1)
    if i is None or i.shape[1]<1500: print('NO',a); return 0
    if i.shape[1]>w: i=cv2.resize(i,(w,w//2),interpolation=cv2.INTER_AREA)
    cv2.imwrite('salida/'+b,i,[1,q]); print(b,i.shape,os.path.getsize('salida/'+b)); return 1
s('d.jpg','dia.jpg',21600); s('n.jpg','noche.jpg',8192,1) or s('n2.jpg','noche.jpg',8192,1); s('c.tif','nubes.jpg',8192,1) or s('c2.jpg','nubes.jpg',8192,1); s('e.png','alt.jpg',10800,1,95); s('d.jpg','dia_s.jpg',5400)
P
