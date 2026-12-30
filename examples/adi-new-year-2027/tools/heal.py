# Spectral heal: remove SFX ticks/whooshes from given windows of a stereo track.
import sys, subprocess, numpy as np
src, out = sys.argv[1], sys.argv[2]
wins=[(6.48,7.00),(8.68,9.70)]
sr=48000
raw=subprocess.run(['ffmpeg','-v','error','-i',src,'-vn','-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
x=np.frombuffer(raw,np.float32).reshape(-1,2).astype(np.float64).copy()
n=1024; hop=128; win=np.hanning(n+1)[:-1]
f=np.fft.rfftfreq(n,1/sr); band=(f>=500)&(f<=14000)
def stft(sig): 
    fr=np.array([np.fft.rfft(sig[i:i+n]*win) for i in range(0,len(sig)-n,hop)]); return fr
def istft(F,L):
    y=np.zeros(L); wsum=np.zeros(L)
    for k,fr in enumerate(F):
        i=k*hop; y[i:i+n]+=np.fft.irfft(fr,n)*win; wsum[i:i+n]+=win**2
    return y/np.maximum(wsum,1e-8)
masks={}
for (t0,t1) in wins:
    a0=int((t0-0.35)*sr); a1=int((t1+0.35)*sr)
    mono=x[a0:a1].mean(1); M=stft(mono)
    tt=a0/sr+(np.arange(len(M))*hop+n/2)/sr
    e=10*np.log10((np.abs(M[:,(f>=600)&(f<=6000)])**2).sum(1)+1e-12)
    # local baseline: 20th percentile over +-150 ms
    k=int(0.15*sr/hop); base=np.array([np.percentile(e[max(0,i-k):i+k],25) for i in range(len(e))])
    m=(e-base>3.0)&(tt>=t0)&(tt<=t1)
    # dilate by 2 frames
    md=m.copy()
    for s in (1,2,3): md[s:]|=m[:-s]; md[:-s]|=m[s:]
    print(f'window {t0}-{t1}: masked {md.sum()} of {((tt>=t0)&(tt<=t1)).sum()} frames')
    for ch in range(2):
        S=stft(x[a0:a1,ch]); mag=np.abs(S); ph=np.angle(S)
        idx=np.arange(len(S)); good=~md
        for b in np.nonzero(band)[0]:
            mag[md,b]=np.interp(idx[md], idx[good], mag[good,b])
        S2=mag*np.exp(1j*ph)
        S2[:,~band]=S[:,~band]
        y=istft(S2,a1-a0)
        # crossfade 40 ms at edges of the processed span
        fade=np.ones(a1-a0); L=int(0.04*sr); 
        fade[:L]=np.linspace(0,1,L); fade[-L:]=np.linspace(1,0,L)
        # keep untouched region outside the masked span: blend only within [t0-0.05, t1+0.05]
        tt_s=a0/sr+np.arange(a1-a0)/sr
        w=np.clip(np.minimum((tt_s-(t0-0.08))/0.04,((t1+0.08)-tt_s)/0.04),0,1)
        x[a0:a1,ch]=x[a0:a1,ch]*(1-w)+y*w
x.astype(np.float32).tofile('healed.f32')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','healed.f32','-c:a','pcm_s16le',out])
