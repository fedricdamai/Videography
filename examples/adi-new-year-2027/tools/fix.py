import sys, subprocess, numpy as np
from PIL import Image
src=sys.argv[1]
p=subprocess.run(['ffmpeg','-v','error','-ss','2.9','-i',src,'-vf','crop=160:240:0:820','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True)
f=np.frombuffer(p.stdout,np.uint8).reshape(-1,240,160,3)
med=np.median(f,axis=0)
plate=np.array(Image.open('plate.png')).astype(np.float32)
holes=np.array(Image.open('plate_holes.png'))>0
sub=holes[820:1060,0:160]
region=plate[820:1060,0:160]; region[sub]=med[sub]; plate[820:1060,0:160]=region
# patch the faint timeline remnant: copy rows 20px above, feathered
y0,y1,x0,x1=516,540,1036,1136
patch=plate[y0-28:y1-28,x0:x1].copy()
h,w=y1-y0,x1-x0
yy=np.minimum(np.arange(h),np.arange(h)[::-1])/6; xx=np.minimum(np.arange(w),np.arange(w)[::-1])/10
a=np.clip(np.minimum.outer(yy,xx),0,1)[...,None]
plate[y0:y1,x0:x1]=plate[y0:y1,x0:x1]*(1-a)+patch*a
Image.fromarray(np.clip(plate,0,255).astype(np.uint8)).save('plate_clean.png')
Image.fromarray(np.clip(plate,0,255).astype(np.uint8)).crop((0,780,400,1080)).resize((800,600)).save('f/zoom2.png')
