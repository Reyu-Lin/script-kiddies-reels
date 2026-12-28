from play import *
def s():
    basement('#6f9a94','#7a6a5a'); warm(1.1); 
    with rig(-1.25,1.9,2.6): box(0,0,0,2.1,.1,2.5,mat('#f7f3ea',.7),.03); box(0,-.06,1.95,1.9,.03,.35,mat('#e0a83a',.6),.02); [box(-.1,-.06,1.55-i*.38,1.4,.02,.14,'#9aa6b5',0) for i in range(4)]
    warm(1.1,20); deskpc(20,.6,0,w=2.8,k=5.2); grp()
    with rig(20.95,-.35,1.47) as cof: cyl(0,0,0,.24,.5,mat('#f3efe6',.4)); cyl(0,0,.44,.2,.03,'#3b2415')
    grp()
    with rig() as fire: [cyl(20+dx,.0,z,.34*k,1.1*k,mat(c,.5,1.3),.01) for dx,z,k,c in((-.5,3.12,.8,'#ff7a2a'),(.1,3.12,1.05,'#ff5a2a'),(.55,3.12,.7,'#ffb02e'),(.05,3.12,.6,'#ffd24a'))]
    warm(1.1,34); C,cf=c_server(34,1.0,0,k=.95)
    with rig(32.9,-1.3,0) as fan: pass
    def idle(t,c): fire.show(False); lights(C,t); cf.set((0,0),'smile',0,blinks(t)); cof.set()
    return dict(fire=fire,cof=cof,C=C,cf=cf,idle=idle)
def spill(v,c): u=ease((v-.5)/.25); c['cof'].set(-.55*u,0,.12*u,ry=-95*u); c['fire'].show(v>1.0 and int(v*9)%4!=0); c['cf'].set()
DE=((20.9,-19,4.4),(20,0,2.75),7.4)
BOS=lambda m='smile':(lambda v:dict(mood=m,look=(0,0),R=(95,40,20)))
B=[dict(d=2.4,cam='boss',h=5.6,say=('boss',['WELCOME TO HACKER','SAFETY TRAINING.']),pose={'boss':BOS()},y=96),
 dict(d=1.6,cam='boss',h=5.2,cap=('RULE 1','NO DRINKS NEAR THE PC'),pose={'boss':BOS('flat')},sfx=lambda m,t:ding(m,t)),
 dict(d=2.2,cam=DE,fn=spill,pose={'new':lambda v:dict(mood='smile' if v<.7 else 'fear',look=(.4,-.6),R=(70,10,30) if v<.7 else (150,20,20),L=(20,15,20) if v<.7 else (150,20,20),wide=1 if v<.7 else 1.15)},sfx=lambda m,t:[m.put(nz(.25,900,5000)*ex(.25,14),t+.7,.6),m.put(nz(.8,200,3000)*ex(.8,4),t+1.0,.5),m.put(thud(60,.4,8),t+1.0,1)]),
 dict(d=1.6,cam='boss',h=5.2,cap=('RULE 2','NEVER USE YOUR REAL NAME'),pose={'boss':BOS('mad')},sfx=lambda m,t:ding(m,t)),
 dict(d=2.2,cam='new2',h=5.0,say=('new2',['HI, THIS IS STEVE','FROM CRIME.']),pose={'new2':dict(mood='smile',look=(.3,.2),L=(135,-15,95))},y=40,sfx=lambda m,t:m.put(edge(tone([350,440],.3)),t,.15)),
 dict(d=1.6,cam='boss',h=5.0,cap=('RULE 3','IF THE COPS COME, STAY CALM'),pose={'boss':BOS('mad')},sfx=lambda m,t:ding(m,t)),
 dict(d=2.0,cam=((33.2,-19,4.2),(32.8,0,2.7),8.2),pose={'new2':lambda v:dict(mood='fear',wide=1.2,o=1,x=1.1*math.sin(v*5)-.3,rz=60*math.cos(v*5),walk=6,L=(165,25,10),R=(165,25,10))},sfx=lambda m,t:[m.put(siren(2.0),t,.16),m.put(edge(tone([900,1130],1.4,1)),t+.1,.12)]),
 dict(d=2.6,cam='boss',h=5.0,say=('boss',["I'M SURROUNDED",'BY IDIOTS.']),pose={'boss':lambda v:dict(mood='sad',look=(0,0) if v<1.4 else (0,-1),L=(110,-20,100) if v>1.2 else (10,12,10))},y=40)]
NEW=dict(top='#e07a3a',hair='#f0c04a',style='spike',skin='#f0c6a6',tie='#2f6d62')
Play('safety',['HACKER SAFETY','TRAINING (1994)'],{'boss':(BOSS,.4,-.6,0,0,1.1),'new':(NEW,19.6,1.5,.75,0,1),'new2':(NEW,32.4,-.8,0,0,1.05)},s,B,('oficina1',10,.17),hl=(1,),ty=30,tdur=2.4).go()
