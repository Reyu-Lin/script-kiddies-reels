# voice lines with Kokoro: say(name,[lines]) -> cached wavs + durations
import os,sys,numpy as np,soundfile as sf
def say(name,lines,voice='am_michael',speed=1.08):
    out=[]; k=None
    for i,s in enumerate(lines):
        p=f'/home/claude/px/vo/{name}_{i}.wav'; tx=p[:-4]+'.txt'
        if not(os.path.exists(p) and open(tx).read()==f'{voice}{speed}{s}'):
            if k is None:
                from kokoro_onnx import Kokoro; k=Kokoro('/home/claude/tts/kokoro-v1.0.onnx','/home/claude/tts/voices-v1.0.bin')
            a,sr=k.create(s,voice=voice,speed=speed,lang='en-us'); e=np.abs(a); ix=np.where(e>.01)[0]; a=a[max(0,ix[0]-300):ix[-1]+900]; sf.write(p,a,sr); open(tx,'w').write(f'{voice}{speed}{s}')
        d=sf.info(p).duration; out.append((p,d))
    return out
