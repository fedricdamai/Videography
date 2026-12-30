import sys, subprocess, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
W,H=1920,1080
def frames(ss, to, step):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-to',str(to),'-i',src,'-vf',f'select=not(mod(n\\,{step}))','-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
    return np.frombuffer(p.stdout,np.uint8).reshape(-1,H,W,3)
f=frames(2.9,12.84,4)
print('frames',len(f))
stack=np.empty(f.shape,np.float32); stack[:]=f
r,g,b=[f[...,i].astype(np.int16) for i in range(3)]
luma=(0.3*r+0.59*g+0.11*b)
text=(luma>150)|((r-b)>60)&(r>150)   # white type, orange bars
# dilate mask by 12px using PIL max filter per frame
m=np.zeros(text.shape,bool)
for i in range(len(text)):
    im=Image.fromarray((text[i]*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(25))
    m[i]=np.array(im)>0
stack[m]=np.nan
plate=np.nanmedian(stack,axis=0)
holes=np.isnan(plate[...,0])
print('hole px',holes.sum())
f0=frames(0,0.3,1).astype(np.float32).mean(0)
plate[holes]=f0[holes]
Image.fromarray(np.clip(plate,0,255).astype(np.uint8)).save(out)
Image.fromarray((holes*255).astype(np.uint8)).save(out.replace('.png','_holes.png'))
