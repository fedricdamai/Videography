import numpy as np
from PIL import Image
e=np.load('end.npy'); p=np.array(Image.open('plate_clean.png')).astype(np.float32)
def unpremul(fr,pl,a):
    a3=a[...,None]; C=np.where(a3>0.02,(fr-(1-a3)*pl)/np.maximum(a3,1e-3),0)
    return np.dstack([np.clip(C,0,255),np.clip(a*255,0,255)]).astype(np.uint8)
# 2027 white
x0,y0,x1,y1=130,148,1224,592
fr,pl=e[y0:y1,x0:x1],p[y0:y1,x0:x1]
top=fr.max(); print('white level',np.percentile(fr,99.5))
W=np.percentile(fr,99.5)
a=np.clip(((fr-pl).mean(-1))/(W-pl.mean(-1)),0,1); a[a<0.03]=0
rgba=np.dstack([np.full(a.shape+(3,),255,np.float32),a*255]).astype(np.uint8)
Image.fromarray(rgba,'RGBA').save('y2027.png'); print('2027 size',rgba.shape)
# logo
x0,y0,x1,y1=134,890,426,998
fr,pl=e[y0:y1,x0:x1],p[y0:y1,x0:x1]
d=np.abs(fr-pl).max(-1)
a=np.clip((d-6)/34,0,1)
# geometric fill of the diamond's upper half (rows above the notch)
H,Wd=d.shape
# vertices in full-frame coords from zoom (x/4+130, y/4+885)
tx,ty=130+175/4,885+52/4; lx,ly=130+62/4,885+237/4; rx=130+288/4
yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32)+0.5
half=(yy-ty)/(ly-ty)*(rx-lx)/2
inside=np.clip(half-np.abs(xx-tx)+0.5,0,1)*((yy>=ty)&(yy<ly-6))
a=np.maximum(a,inside)
Image.fromarray(unpremul(fr,pl,a),'RGBA').save('logo.png')
by=742; print('bar color',e[by,300:800].mean(0), 'bar rows', [ (y, round(float(e[y,500].mean()),1)) for y in range(728,758)])
