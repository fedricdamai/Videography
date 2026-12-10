import cv2, numpy as np, json
x0,y0,x1,y1,rot,sh=np.load('rect_params.npy'); x0,y0,x1,y1=map(int,(x0,y0,x1,y1))
W,H=x1-x0,y1-y0
M=np.vstack([cv2.getRotationMatrix2D((W/2,H/2),rot,1),[0,0,1]])
S=np.array([[1,sh,-sh*H/2],[0,1,0],[0,0,1]],float)
T=np.array([[1,0,x0],[0,1,y0],[0,0,1]],float)
TR=T@np.linalg.inv(M)@np.linalg.inv(S)        # rect -> R
sift=cv2.SIFT_create(4000)
R=cv2.imread('f264.png',0)
maskR=np.zeros_like(R); maskR[160:430,640:1920]=255
kR,dR=sift.detectAndCompute(R,maskR)
bf=cv2.BFMatcher()
def rect_of(img,F): return cv2.warpPerspective(img,np.linalg.inv(F),(W,H))
refrect=rect_of(R,TR).astype(np.float32)
roi=(slice(22,68),slice(10,330))   # "Recieve USDT" in rect space
def ncc(a,b):
    a=a[roi]-a[roi].mean(); b=b[roi]-b[roi].mean()
    return float((a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9))
out={}
for n in range(222,311):
    f=cv2.imread(f'f{n:03d}.png',0)
    k,d=sift.detectAndCompute(f,None)
    if d is None or len(k)<10: out[n]=None; print(n,'nofeat'); continue
    ms=bf.knnMatch(dR,d,k=2)
    good=[m for m,nn in ms if m.distance<0.75*nn.distance]
    if len(good)<12: out[n]=None; print(n,'few',len(good)); continue
    src=np.float32([kR[m.queryIdx].pt for m in good]); dst=np.float32([k[m.trainIdx].pt for m in good])
    Hm,inl=cv2.findHomography(src,dst,cv2.RANSAC,3.0)
    if Hm is None: out[n]=None; print(n,'noH'); continue
    F=Hm@TR
    sc=ncc(rect_of(f,F).astype(np.float32),refrect)
    out[n]=dict(H=Hm.tolist(),inl=int(inl.sum()),ncc=sc)
    print(n, 'inl',int(inl.sum()),'ncc',round(sc,3))
json.dump(out,open('homs.json','w'))
