import sys; sys.path.insert(0,'/tmp/sk/t3'); from snd import *
def build(out,T,kind):
    m=Mix(T); t=tt(T); m.music('tension',0,14 if kind!='plug' else 40,.5)
    if kind=='hacker': 
        cr=np.zeros(m.N)
        for s in np.arange(.2,T-.3,1.0):
            for k in range(3): c=tone([4300,4700],.05,18); i=int((s+k*.085)*SR); cr[i:i+len(c)]+=c
        m.put(cr,0,.10,.4); m.put(edge(modem(1.6),.2,.5),3.1,.10,-.2)
        for s in (0.05,): m.put(thud(55,.9,5),s,.8)
    if kind in('snitch',): m.put(edge(nz(T,700,8000),.05,.05),0,.10); m.put(edge(nz(T,120,600),.05,.05),0,.10); m.put(thud(48,1.6,2.2)+0*tt(1.6),.1,.9); [m.put(tone([1050,1400],.22,3),s,.12,-.5) for s in(2.,2.35,5.,5.35)]
    if kind=='plug':
        for s in np.arange(0,T-.4,1.0): m.put(tone([880],.16,5),s,.16)
        m.put(tone([60,120,180],T),0,.10); [m.put(thud(85,.35,10),s,1.0,.6) for s in(1.4,1.65,1.9,4.9,5.15,5.4)]
    if kind=='cop':
        for s in(.4,4.4): 
            n=tt(1.5); snore=band(np.sign(np.sin(PI2*np.cumsum(55+18*n)/SR)),120,900)*np.sin(np.pi*n/1.5)**1.5; m.put(snore,s,.22,-.3); m.put(edge(nz(1.1,900,4000)*np.sin(np.pi*tt(1.1)/1.1)**2),s+1.75,.09,-.3)
        m.put(edge(static(.35)*.6,.01,.05),3.3,.22,.5); m.put(tone([1500],.09),3.62,.2,.5)
    tt_=tt(3.0)
    if kind!='snitch': f=720+230*np.sin(PI2*.5*tt(T)); m.put(band(np.sin(PI2*np.cumsum(f)/SR),300,1400),0,.05,.6)
    m.save(out)
    subprocess.run(['ffmpeg','-y','-v','error','-i',out,'-af','loudnorm=I=-15:TP=-1.5','-ar','44100',out.replace('.wav','_n.wav')],check=True)
import subprocess
for k in sys.argv[1:]: build(f'/home/claude/case/a_{k}.wav',8,k)
