import glob,re,base64,io,os,sys
from PIL import Image
D='/home/claude/cur/minis/';os.makedirs(D,exist_ok=True)
for f in sorted(glob.glob('/tmp/claude-tool-results/*/*'),key=os.path.getmtime)[-20:]:
    s=open(f,errors='ignore').read()
    for m in re.finditer(r'@@(CU\d|HO)\|(\d+)\|([A-Za-z0-9+/=]+)@@',s):
        im=Image.open(io.BytesIO(base64.b64decode(m[3]))).convert('RGB');im.save(D+m[1]+'.png');print(m[1],im.size)
