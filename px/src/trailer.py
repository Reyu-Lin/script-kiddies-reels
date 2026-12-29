from ad import *
def acts(t,i,v):
    return {'kid':[dict(mood='flat',look=(0,0)),dict(mood='mad',look=(0,.8),L=(75,0,75),R=(75,0,75)),dict(mood='mad',look=(.7,-.5),x=-.55),dict(mood='smug',look=(0,.8),R=(140,14,30)),dict(mood='smug',look=(0,.8),L=(75,0,75),R=(75,0,75)),dict(mood='fear',look=(0,.8),wide=1.2,L=(150,20,20),R=(150,20,20)),dict(mood='smile',look=(0,0),R=(80,20,60),L=(80,20,60)),dict(mood='smile',look=(0,0))][i]}
def ex():
    area(0,-4,7,3,900,'#ffd9a0',(0,0,2)); r=random.Random(5); EM=[]
    for j in range(34):
        with rig(r.uniform(-1.9,1.9),r.choice((-1.6,-1.2,1.2,1.5)),0) as e: sph(0,0,0,r.uniform(.035,.085),mat(r.choice(('#ff8a2a','#ffcf3a','#ff5a2a')),.4,5))
        EM.append((e,r.random(),r.uniform(.25,.5),r.uniform(1,4)))
    grp()
    with rig() as FL: area(0,1.6,.4,3.5,1500,'#ff6a1a',(0,2.2,3))
    M_,mf=c_modem(.78,-1.5,.35,k=.88); grp()
    def fn(t,i,v):
        fire=i<6; FL.show(fire and int(t*12)%5!=0)
        for e,o,s,w in EM: u=(t*s+o)%1; e.show(fire); e.set(.25*math.sin(t*w+o*9),0,.2+6.6*u,k=max(.05,1-u*.7))
        M_.show(i==2 and v>.15); M_.set(0,0,0,k=boing(v-.15,.25)); mf.set((-.4,.3),'sad' if v<.9 else 'flat',.5*(int(t*3)%2),blinks(t))
    return dict(fn=fn)
Ad('trailer',["In a world of dial-up internet...","One man. One basement.","One very slow modem.","He needs a plan.","He needs a crew.","And he needs to pay the rent.","This winter! Or, whenever you want. It's already out.","Full game and free demo on itch dot io."],['THE MOST DRAMATIC','TRAILER OF 1995'],(1,),{'kid':(KID,0,-.3,.35,0,1.2)},room('#4a2f3a','#3a2f2a',ex),
  {1:('live',0,20,430),3:('pc',30,40,1130),4:('unit',10,30,350),5:('pc',0,8,640)},acts,('tension',0,.3),gaps=[.5,.5,.5,.35,.35,.4,.5,0],speed=.9,sfx=lambda m,T:([m.put(thud(42,1.6,3),T[i]-.12,1.5) for i in range(6)],m.put(edge(tone([220,185],.8,2)),T[6]-.3,.3))).go()
