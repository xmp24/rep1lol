import numpy as np,cv2
D='/home/claude/m3/data/'
for k in('G','P_andes_c','P_euro_c','P_us_c','P_mid_c'): np.save(D+k+'.npy',cv2.imread(D+k+'.webp'))
z=np.load(D+'h.npz')
for k in z.files: np.save(D+f'P_{k}_h.npy',(z[k]/1000).astype(np.float32))
