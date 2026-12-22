"""finds breaths and sighs: noisy, unvoiced sound that lasts, outside or between words"""
import sys,numpy as np,soundfile as sf,librosa
for f in sys.argv[1:]:
    a,sr=sf.read(f,dtype='float32'); a=a if a.ndim==1 else a.mean(1); y=librosa.resample(a,orig_sr=sr,target_sr=16000); H=160
    _,v,_=librosa.pyin(y,fmin=65,fmax=350,sr=16000,frame_length=1024,hop_length=H); e=20*np.log10(librosa.feature.rms(y=y,frame_length=512,hop_length=H)[0]+1e-6); n=min(len(v),len(e)); top=np.percentile(e,95)
    m=(~v[:n])&(e[:n]>top-32); runs=[]; s=None
    for i,q in enumerate(np.append(m,False)):
        if q and s is None: s=i
        if not q and s is not None:
            if i-s>=17: runs.append((round(s/100,2),round((i-s)/100,2),round(float(e[s:i].mean()-top))))
            s=None
    print(f.split('/')[-1],runs)
