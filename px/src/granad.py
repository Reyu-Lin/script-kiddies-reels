from ad import *
def ex():
    with at(-1.45,.75,.35,18,3.1): sofa(1.0,'#8f4f6a')
    with at(1.6,.9,.35,0,3.2): plant(0,0,0,1)
    P={}
    with rig(1.05,-1.5,.35) as P['r']:
        with at(k=3.6): phone(0,0,0,'#e0364a')
    def fn(t,i,v): P['r'].show(i==5 and v<1.25); P['r'].set(*shake(t,.07),z=.0) if 0 else P['r'].set(*shake(t,.07))
    return dict(fn=fn)
def acts(t,i,v):
    k=dict(R=(100,-25,95),L=(100,-25,95))
    return {'gran':[dict(mood='smile',**k),dict(mood='smile',look=(0,.8),R=(140,14,30)),dict(mood='flat',look=(0,.8),R=(60+30*math.sin(t*6),14,40)),dict(mood='smile',look=(0,.8),L=(75,0,75),R=(75,0,75)),dict(mood='smile',L=(120,-10,60),R=(120,-10,60)),dict(mood='flat',look=(.7,.4)),dict(mood='smug',look=(0,0),**k)][i]|dict(x=0 if i<5 else -.42*ease(v/.3) if i==5 else -.42),
        'cop':dict(hide=not((i==5 and v>1.2) or i==6),x=2.2*(1-ease((v-1.2)/.35)) if i==5 else 0,walk=5 if i==5 and v<1.55 else 0,mood='mad' if i==5 else 'smile',look=(-.8,.1) if i==5 else (0,0),R=(20,14,20),L=(95,-10,20) if i==5 else (150,15,20))}
Ad('granad',["My grandson says he works in computers.","He does it in my basement.","All day long, he moves these little bars up and down.","And then the newspaper gives him a ten!","I am so proud.","I do wonder why the police keep calling.","Full game and free demo on itch dot io."],['MY GRANDSON WORKS','IN COMPUTERS'],(1,),{'gran':(GRAN,0,-.4,.35,0,1.2),'cop':(COP,1.0,-.75,.35,0,1.08)},room('#c98a5a','#6a4a38',ex),
  {1:('live',20,14,560),2:('pc',30,26,1130),3:('rev',20,22,280)},acts,('sotano2',6,.14),gaps=[.25,.2,.2,.35,.45,.6,0],voice='bf_isabella',speed=.98,sfx=lambda m,T:(sting(m,T[5]+1.25),[m.put(edge(tone([1500,1900],.4)*(np.sin(PI2*20*tt(.4))>0),.01,.02),T[5]+.05+j*.55,.16) for j in range(2)])).go()
