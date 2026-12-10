import cv2, numpy as np, json
x0,y0,x1,y1,rot,sh=np.load('rect_params.npy'); x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
W,H=x1-x0,y1-y0
M=np.vstack([cv2.getRotationMatrix2D((W/2,H/2),rot,1),[0,0,1]])
S=np.array([[1,sh,-sh*H/2],[0,1,0],[0,0,1]],float)
T=np.array([[1,0,x0],[0,1,y0],[0,0,1]],float)
TR=T@np.linalg.inv(M)@np.linalg.inv(S)
homs={int(k):v for k,v in json.load(open('homs.json')).items()}
Hs={n:np.array(v['H']) for n,v in homs.items() if v and v['ncc']>=0.85}
sift=cv2.SIFT_create(4000); bf=cv2.BFMatcher()
# card quad in R (generous), used to mask features when chaining
cardR=np.float32([[640,160],[1920,160],[1920,430],[640,430]]).reshape(-1,1,2)
def pair(a,b,Ha):
    A=cv2.imread(f'f{a:03d}.png',0); B=cv2.imread(f'f{b:03d}.png',0)
    q=cv2.perspectiveTransform(cardR,Ha).astype(np.int32)
    mA=np.zeros_like(A); cv2.fillConvexPoly(mA,q,255)
    kA,dA=sift.detectAndCompute(A,mA); kB,dB=sift.detectAndCompute(B,None)
    if dA is None or dB is None: return None,0
    ms=bf.knnMatch(dA,dB,k=2); good=[p[0] for p in ms if len(p)==2 and p[0].distance<0.75*p[1].distance]
    if len(good)<8: return None,len(good)
    src=np.float32([kA[m.queryIdx].pt for m in good]); dst=np.float32([kB[m.trainIdx].pt for m in good])
    Hm,inl=cv2.findHomography(src,dst,cv2.RANSAC,2.5)
    return Hm,int(inl.sum()) if Hm is not None else 0
lo=min(Hs); hi=max(Hs)
for a in range(lo,225,-1):            # backward: 226, 225
    Hp,ni=pair(a,a-1,Hs[a]); print('back',a-1,ni)
    if Hp is None or ni<8: break
    Hs[a-1]=Hp@Hs[a]
for a in range(hi,310):               # forward: 305..309
    Hp,ni=pair(a,a+1,Hs[a]); print('fwd',a+1,ni)
    if Hp is None or ni<8: break
    Hs[a+1]=Hp@Hs[a]
# column swap in rect space: i = cols 84..92, e = cols 93..115  ->  e then i
SCALE=4  # supersample rect space so tiny/far frames swap cleanly
Wr,Hr=W*SCALE,H*SCALE
Sup=np.diag([SCALE,SCALE,1.0])
c_i0,c_e0,c_end=83.5,92.5,115.5
def swap(rect):
    a=int(round(c_i0*SCALE)); b=int(round(c_e0*SCALE)); c=int(round(c_end*SCALE))
    out=rect.copy()
    eb=rect[:,b:c].copy(); ib=rect[:,a:b].copy()
    out[:,a:a+(c-b)]=eb; out[:,a+(c-b):c]=ib
    return out
mask_r=np.zeros((Hr,Wr),np.float32)
mask_r[int(18*SCALE):int(72*SCALE), int(c_i0*SCALE)-2*SCALE:int(c_end*SCALE)+2*SCALE]=1
mask_r=cv2.GaussianBlur(mask_r,(0,0),1.2*SCALE)
import os; os.makedirs('fix',exist_ok=True)
done=[]
for n in sorted(Hs):
    img=cv2.imread(f'f{n:03d}.png').astype(np.float32)
    F=Hs[n]@TR@np.linalg.inv(Sup)          # supersampled rect -> frame
    rect=cv2.warpPerspective(img,np.linalg.inv(F),(Wr,Hr),flags=cv2.INTER_CUBIC)
    new=swap(rect)
    back=cv2.warpPerspective(new,F,(1920,1080),flags=cv2.INTER_AREA)
    m=cv2.warpPerspective(mask_r,F,(1920,1080),flags=cv2.INTER_LINEAR)[...,None]
    res=img*(1-m)+back*m
    cv2.imwrite(f'fix/f{n:03d}.png',np.clip(res,0,255).astype(np.uint8))
    done.append(n)
print('fixed frames', done[0], '..', done[-1], 'count', len(done))
json.dump(done,open('fixed.json','w'))

# frame 225: the word runs off the right edge, so fill the off-frame part of the
# rect from frame 226 (same card coordinates) before swapping
def rect_and_valid(n):
    img=cv2.imread(f'f{n:03d}.png').astype(np.float32)
    F=Hs[n]@TR@np.linalg.inv(Sup)
    r=cv2.warpPerspective(img,np.linalg.inv(F),(Wr,Hr),flags=cv2.INTER_CUBIC)
    v=cv2.warpPerspective(np.ones((1080,1920),np.float32),np.linalg.inv(F),(Wr,Hr),flags=cv2.INTER_LINEAR)
    return img,F,r,v
img,F,r225,v225=rect_and_valid(225)
_,_,r226,_=rect_and_valid(226)
v=cv2.erode((v225>0.999).astype(np.float32),np.ones((5,5)))[...,None]
filled=r225*v+r226*(1-v)
new=swap(filled)
back=cv2.warpPerspective(new,F,(1920,1080),flags=cv2.INTER_AREA)
m=cv2.warpPerspective(mask_r,F,(1920,1080),flags=cv2.INTER_LINEAR)[...,None]
res=img*(1-m)+back*m
cv2.imwrite('fix/f225.png',np.clip(res,0,255).astype(np.uint8))
print('225 patched')
