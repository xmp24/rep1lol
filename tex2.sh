E=https://eoimages.gsfc.nasa.gov/images/imagerecords
curl -sSL --retry 4 -A "Mozilla/5.0" -o c1.jpg $E/73000/73751/world.topo.bathy.200407.3x21600x21600.C1.jpg; ls -la c1.jpg
curl -sSL --retry 4 -A "Mozilla/5.0" -o a1.jpg $E/73000/73751/world.topo.bathy.200407.3x21600x21600.A1.jpg; ls -la a1.jpg
for i in dc9c2710ad5e4d87946814ac53360be2 82bf28f356a34e0f9dbd4cef309cf5db 15e1b02e16c04ec4a5d692bd3445ac5b; do curl -sSL -o salida/$i.mp3 https://platform.r2.fish.audio/tasks/2026-12-27/$i.mp3; done; ls -la salida
python3 - <<'P'
import os; os.environ['OPENCV_IO_MAX_IMAGE_PIXELS']=str(2**40)
import cv2
k=240
i=cv2.imread('c1.jpg'); print(i.shape); cv2.imwrite('salida/alpes.jpg',i[int((90-54)*k):int((90-38)*k),0:int(22*k)],[1,93]); del i
i=cv2.imread('a1.jpg'); print(i.shape); cv2.imwrite('salida/rocosas.jpg',i[int((90-56)*k):int((90-32)*k),int(48*k):int(82*k)],[1,92])
P
