import soundfile as sf, numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=["I made another tycoon game.","But hear me out.","In this one, every product you launch is a crime.","Four critics score it out of ten.","Earn enough, and you move out of grandma's basement.","Get greedy, and this happens.","Oh, and one of your employees might be a cop.","Full game and free demo on itch dot io."]
import sys
for v in sys.argv[1:]:
    for i,s in enumerate(L):
        a,sr=k.create(s,voice=v,speed=1.06,lang='en-us'); e=np.abs(a); ix=np.where(e>.01)[0]; a=a[max(0,ix[0]-300):ix[-1]+900]; sf.write(f'{v}_{i}.wav',a,sr); print(v,i,round(len(a)/sr,2))
