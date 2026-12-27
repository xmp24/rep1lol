set -x
sudo apt-get install -y -qq aria2 >/dev/null 2>&1
E=https://eoimages.gsfc.nasa.gov/images/imagerecords; U="Mozilla/5.0 (X11; Linux x86_64) Chrome/130"
g(){ timeout ${3:-420} aria2c -q -x16 -s16 -k1M -U "$U" -o $1 "$2" || timeout 200 curl -sSL -A "$U" --max-time 190 -o $1 "$2"; ls -la $1; }
export OPENCV_IO_MAX_IMAGE_PIXELS=1099511627776
case $1 in
dia) g d.jpg $E/73000/73751/world.topo.bathy.200407.3x21600x10800.jpg; cp d.jpg salida/dia.jpg;;
noc) g n.jpg $E/144000/144898/BlackMarble_2016_3km.jpg 200; [ -s n.jpg ] || g n.jpg $E/79000/79765/dnb_land_ocean_ice.2012.13500x6750.jpg; python3 -c "
import cv2; i=cv2.imread('n.jpg',0); print(i.shape); cv2.imwrite('salida/noche.jpg',cv2.resize(i,(8192,4096),interpolation=cv2.INTER_AREA),[1,93])";;
nub) g c.tif $E/57000/57747/cloud_combined_8192.tif 200; g c2.jpg $E/57000/57747/cloud_combined_2048.jpg 60; python3 -c "
import cv2; i=cv2.imread('c.tif',0); i=cv2.imread('c2.jpg',0) if i is None else i; print(i.shape); cv2.imwrite('salida/nubes.jpg',i,[1,93])";;
alt) g e.png $E/73000/73934/gebco_08_rev_elev_21600x10800.png; python3 -c "
import cv2; i=cv2.imread('e.png',0); print(i.shape); cv2.imwrite('salida/alt.jpg',cv2.resize(i,(10800,5400),interpolation=cv2.INTER_AREA),[1,96])";;
alp) g c1.jpg $E/73000/73751/world.topo.bathy.200407.3x21600x21600.C1.jpg; python3 -c "
import cv2; k=240; i=cv2.imread('c1.jpg'); print(i.shape); cv2.imwrite('salida/alpes.jpg',i[36*k:52*k,0:22*k],[1,93])";;
roc) g a1.jpg $E/73000/73751/world.topo.bathy.200407.3x21600x21600.A1.jpg; python3 -c "
import cv2; k=240; i=cv2.imread('a1.jpg'); print(i.shape); cv2.imwrite('salida/rocosas.jpg',i[34*k:58*k,48*k:82*k],[1,92])";;
esac
