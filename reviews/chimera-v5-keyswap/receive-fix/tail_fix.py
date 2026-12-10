import cv2, numpy as np
exec(open('apply.py').read().split("lo=min(Hs)")[0])   # reuse setup (TR, Hs from homs.json, pair)
SCALE=4; Wr,Hr=W*SCALE,H*SCALE; Sup=np.diag([SCALE,SCALE,1.0])
c_i0,c_e0,c_end=83.5,92.5,115.5
def swap(rect):
    a=int(round(c_i0*SCALE)); b=int(round(c_e0*SCALE)); c=int(round(c_end*SCALE))
    out=rect.copy(); eb=rect[:,b:c].copy(); ib=rect[:,a:b].copy()
    out[:,a:a+(c-b)]=eb; out[:,a+(c-b):c]=ib; return out
mask_r=np.zeros((Hr,Wr),np.float32)
mask_r[int(18*SCALE):int(72*SCALE), int(c_i0*SCALE)-2*SCALE:int(c_end*SCALE)+2*SCALE]=1
mask_r=cv2.GaussianBlur(mask_r,(0,0),1.2*SCALE)
# rebuild the chained H for 305 like apply.py did
Hp,_=pair(304,305,Hs[304]); Hs[305]=Hp@Hs[304]
def rect(n,Hn):
    img=cv2.imread(f'f{n:03d}.png').astype(np.float32)
    F=Hn@TR@np.linalg.inv(Sup)
    return img,F,cv2.warpPerspective(img,np.linalg.inv(F),(Wr,Hr),flags=cv2.INTER_CUBIC)
_,_,tmpl=rect(305,Hs[305])
tg=cv2.cvtColor(tmpl,cv2.COLOR_BGR2GRAY)
roi=(slice(22*SCALE,68*SCALE),slice(110*SCALE,330*SCALE))   # "eve USDT via" region, visible in tail frames
def ncc(a,b):
    a=a[roi]-a[roi].mean(); b=b[roi]-b[roi].mean()
    return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9))
prev2,prev=Hs[304],Hs[305]
for n in (306,307):
    base=prev@np.linalg.inv(prev2)@prev           # constant-velocity guess
    best=None
    for dx in np.arange(-6,6.5,1.0):
        for dy in np.arange(-4,4.5,1.0):
            Tm=np.array([[1,0,dx],[0,1,dy],[0,0,1]])
            Hn=Tm@base
            _,_,r=rect(n,Hn); sc=ncc(cv2.cvtColor(r,cv2.COLOR_BGR2GRAY),tg)
            if best is None or sc>best[0]: best=(sc,Hn)
    print(n,'ncc',round(best[0],3))
    Hn=best[1]; img,F,r=rect(n,Hn)
    new=swap(r)
    # keep the occluding swap card out of the patch: no dark pixels in source or destination
    g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY); occ=(g<45).astype(np.float32)
    occ=cv2.dilate(occ,np.ones((3*SCALE,3*SCALE)))
    occ_sw=swap(occ[...,None])[...,0]
    valid=(1-np.clip(occ+occ_sw,0,1))
    mr=mask_r*valid
    back=cv2.warpPerspective(new,F,(1920,1080),flags=cv2.INTER_AREA)
    m=cv2.warpPerspective(mr,F,(1920,1080),flags=cv2.INTER_LINEAR)[...,None]
    cv2.imwrite(f'fix/f{n:03d}.png',np.clip(img*(1-m)+back*m,0,255).astype(np.uint8))
    prev2,prev=prev,Hn
