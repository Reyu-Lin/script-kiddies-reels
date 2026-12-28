from play import *
def s():
    basement('#5a6a9a','#5a4a42'); warm(1.05); box(0,-1.3,1.25,2.0,.9,.12,mat('#8a5a38',.5,bump=3),.03); [box(e*.85,-1.3,0,.14,.8,1.25,'#6a4228',.02) for e in(-1,1)]
    with at(0,-1.45,1.37,0,2.9): keyb()
    grp(); warm(1.0,20); box(20,-.4,0,3.6,1.2,1.7,mat('#6a3f22',.4,bump=3),.05); 
    M_=[]
    for i in range(12):
        with rig(19.0+(i%4)*.62,-.55-(i//4)*.0,1.7+(i//4)*.3) as c: cash(0,0,0,1) if 0 else box(0,0,0,.52,.3,.26,mat('#6fb27a',.6),.03); box(0,-.16,.0,.12,.02,.26,'#f3ead0',0)
        M_.append(c); grp()
    return dict(M=M_,idle=lambda t,c:[x.show(True) for x in M_])
A=((.9,-19,5.0),(0,0,2.9),8.0)
work=lambda v:dict(mood='sad',look=(0,-.7),L=(60+12*math.sin(v*36),0,38),R=(60+12*math.cos(v*39),0,38),lean=6)
W1={'kid':work,'red':dict(mood='smile',look=(-.5,-.5),R=(75,-10,95)),'gran':dict(mood='smile',look=(.5,-.5),L=(70,-12,80),R=(70,-12,80)),'cop':dict(mood='flat',look=(-.4,-.5)),'new':dict(mood='smile',look=(.4,-.5),R=(150,20,40))}
K=lambda n:(lambda m,t:[m.put(key(),t+i*.09,.75) for i in range(n)])
B=[dict(d=2.4,cam=A,pose=W1,sfx=K(25)),
 dict(d=1.5,cam=((.5,-17,4.2),(0,0,2.5),4.8),cap=('1 PERSON','DOES THE HACKING'),pose=W1,sfx=K(16)),
 dict(d=1.7,cam=((-1.2,-17,4.6),(-1.45,0,3.0),4.8),cap=('1 PERSON','EATS THE COOKIES'),pose=dict(W1,gran=lambda v:dict(mood='smile',look=(.3,0),R=(100,-20,80+20*math.sin(v*12)),o=.6 if int(v*6)%2 else .1)),sfx=lambda m,t:[m.put(nz(.09,900,5000)*ex(.09,40),t+.15+i*.33,.6) for i in range(5)]),
 dict(d=1.7,cam=((2.2,-17,4.6),(1.45,0,3.0),4.8),cap=('1 PERSON SAYS','"HAVE YOU TRIED REBOOTING?"'),pose=dict(W1,red=lambda v:dict(mood='smug',look=(-.5,-.5),talk=True,R=talkhands(v))),sfx=lambda m,t:blip(m,t+.1,14,240,.4,3)),
 dict(d=1.7,cam=((.9,-19,6.0),(.1,0,4.6),5.0),cap=('1 PERSON','IS A COP'),pose=dict(W1,cop=lambda v:dict(mood='flat' if v<.7 else 'fear',look=(-.4,-.5) if v<.7 else (0,0))),sfx=lambda m,t:sting(m,t+.65)),
 dict(d=1.5,cam=A,cap=('$1,000,000 STOLEN',),pose={a:dict(mood='smile',look=(0,0),L=(160,20,15),R=(160,20,15)) for a in W1},sfx=lambda m,t:[m.put(tone([f,f*2],.5,4),t+i*.07,.3) for i,f in enumerate((523,659,784,1047))]),
 dict(d=2.4,cam=((20.9,-18,4.4),(20,0,2.9),6.2),say=('boss',['GREAT TEAMWORK.','$5 EACH.']),pose={'boss':lambda v:dict(mood='smug',look=(0,0),L=(75,0,75),R=(75,0,75))},y=52),
 dict(d=2.3,cam=A,pose={a:(lambda v,a=a:dict(mood='mad' if a!='kid' else 'sad',look=(0,0))) for a in W1},cap=('ON THE OTHER HAND','THE POLICE PAY MORE'),sfx=lambda m,t:sting(m,t+.4))]
NEW=dict(top='#e07a3a',hair='#f0c04a',style='spike',skin='#f0c6a6')
SPY=dict(top='#7a6a5a',leg='#4a4a5a',hair='#6a4a30',cap='#6a4a30',belly=1.1,skin='#e8b590')
Play('crew',['HOW A HACKER','CREW REALLY WORKS'],{'kid':(KID,0,-.5,0,0,.95),'red':(RED,1.45,-.3,.25,-10,.9),'gran':(GRAN,-1.45,-.3,.25,10,.9),'cop':(SPY,.75,.9,1.6,0,.85),'new':(NEW,-.75,.9,1.6,0,.85),'boss':(BOSS,20,.5,.55,0,1.1)},s,B,('oficina4',20,.17),hl=(1,),ty=26,tdur=2.3).go()
