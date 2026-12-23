# hoja5.py DIR OUT.jpg cols : labelled sheet of test frames
import sys, glob, os, cv2, numpy as np
F = sorted(glob.glob(sys.argv[1] + '/*.png')); n = int(sys.argv[3]); I = []
for f in F: a = cv2.resize(cv2.imread(f), (480, 270), interpolation=cv2.INTER_AREA); cv2.putText(a, os.path.basename(f)[:-10], (6, 20), 0, .6, (0, 255, 255), 2); I.append(a)
while len(I) % n: I.append(np.zeros((270, 480, 3), np.uint8))
cv2.imwrite(sys.argv[2], np.vstack([np.hstack(I[i:i + n]) for i in range(0, len(I), n)]), [1, 84])
