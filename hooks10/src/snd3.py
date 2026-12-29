import snd2,sys,subprocess
from snd2 import *
def go(kind,T=8):
    out=f'/home/claude/case/a_{kind}.wav'; m=Mix(T); t=tt(T); m.music('tension',0,{'cafe':0,'train':20,'lineup':40}[kind],.5); m.put(thud(55,.9,5),.05,.8)
    if kind=='train':
        m.put(edge(nz(T,60,260),.05,.05),0,.22)
        for s in np.arange(.3,T-.5,1.6): [m.put(thud(95,.18,16),s+d,.55,p) for d,p in((0,-.3),(.16,-.1),(.42,.1),(.58,.3))]
    if kind=='lineup':
        m.put(tone([100,200,300],T),0,.05); r=np.random.default_rng(3)
        for b in(1.3,4.6):
            for k in range(9): m.put(edge(nz(.03,1500,6000),.002,.02),b+k*.12+r.uniform(0,.05),.16,.5)
    if kind=='cafe':
        for s in np.arange(.6,T-.4,1.0): m.put(tone([420,440],.18,6),s,.09,-.2)
        m.put(edge(static(.5)*.6,.01,.1),2.6,.18,.4); m.put(edge(static(.35)*.6,.01,.1),6.1,.16,.4)
    f=720+230*np.sin(PI2*.5*t); m.put(band(np.sin(PI2*np.cumsum(f)/SR),300,1400),0,.05,.6)
    m.save(out); subprocess.run(['ffmpeg','-y','-v','error','-i',out,'-af','loudnorm=I=-15:TP=-1.5','-ar','44100',out.replace('.wav','_n.wav')],check=True)
for k in('train','lineup','cafe'): go(k)
