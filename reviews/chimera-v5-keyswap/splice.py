import sys, numpy as np
from PIL import Image
W,H=1920,1080; FS=W*H*3
base='/tmp/claude-0/s/485073647055/scratchpad/keyswap/comp/'
rep={155+i: base+f'c{i:03d}.png' for i in range(12,69)}   # source frames 167..223 (new key)
fix='/tmp/claude-0/s/485073647055/scratchpad/depo/fix/'
rep.update({n: fix+f'f{n:03d}.png' for n in range(225,308)})  # 225..307 (Receive spelling)
inp=sys.stdin.buffer; out=sys.stdout.buffer
n=0
while True:
    buf=inp.read(FS)
    if len(buf)<FS: break
    if n in rep:
        buf=np.asarray(Image.open(rep[n]).convert('RGB'),dtype=np.uint8).tobytes()
    out.write(buf); n+=1
sys.stderr.write(f"frames {n}, replaced {sum(1 for k in rep if k<n)}\n")
