from play import *
def s():
    basement('#5b4a78','#5a4032'); warm(1.0); shelf(-1.2,1.95,5.0,2.2,seed=4)
    box(0,-1.0,1.3,3.4,1.1,.12,mat('#8a5a38',.5,bump=3),.03); [box(e*1.55,-1.0,0,.16,1.0,1.3,'#6a4228',.02) for e in(-1,1)]
    with at(0,-1.25,1.42,0,3.2): keyb()
    grp(); G={}
    with rig(0,-1.9,4.55) as sc: box(0,.1,0,3.7,.2,1.3,mat('#1b2030',.4),.08); box(0,-.02,.1,3.4,.05,1.1,mat('#0f2a1e',.4,.3),.04)
    bars=[]
    for i in range(10):
        with rig(-1.45+i*.32,-1.97,4.72) as b: box(0,0,0,.25,.03,.8,mat('#5dff9a',.4,1.6),.02)
        bars.append(b)
    warm(1.0,20); 
    def idle(t,c): sc.show(False); [b.show(False) for b in bars]
    return dict(sc=sc,bars=bars,idle=idle)
def prog(a,b_,T):
    def f(v,c):
        c['sc'].show(True); p=a+(b_-a)*min(1,v/T)
        for i,b in enumerate(c['bars']): b.show(p*10>i)
    return f
A=((.9,-19,4.4),(0,-.3,2.9),8.6)
ty=lambda f=30,g=8:(lambda v:dict(mood='mad',look=(0,-.8),L=(58+g*math.sin(v*f),0,34),R=(58+g*math.cos(v*f*1.1),0,34),lean=5))
B=[dict(d=2.0,cam=A,fn=prog(0,.12,2),pose={'kid':ty(24),'gran':dict(x=9)},sfx=lambda m,t:[m.put(key(),t+i*.11,.8) for i in range(17)]),
 dict(d=1.7,cam=A,say=('kid',['8 HOURS LEFT.']),fn=prog(.12,.13,2),pose={'kid':dict(mood='sad',look=(0,.6),L=(20,20,20),R=(20,20,20)),'gran':dict(x=9)},y=184),
 dict(d=1.9,cam=A,say=('gran',['MOVE, SWEETIE.']),fn=prog(.13,.14,2),pose={'kid':lambda v:dict(mood='flat',x=-1.15*ease(v/.5),look=(.9,.2)),'gran':lambda v:dict(x=3.6*(1-ease(v/.5)),walk=4 if v<.5 else 0,mood='smile',look=(-.6,0))},y=184),
 dict(d=1.2,cam=A,fn=prog(.14,.14,2),pose={'kid':dict(x=-1.15,mood='smug',look=(.9,.2)),'gran':lambda v:dict(mood='flat',look=(0,-.6),L=(150-90*ease((v-.4)/.4),20,20),R=(150-90*ease((v-.4)/.4),20,20))},sfx=lambda m,t:[m.put(click(),t+.15+i*.13,.9) for i in range(4)]),
 dict(d=2.2,cam=A,fn=prog(.14,1.0,1.7),pose={'kid':lambda v:dict(x=-1.15,mood='fear',look=(.9,.7),wide=1.15,o=.8),'gran':lambda v:dict(ty(70,14)(v),mood='smile',head=(0,4*math.sin(v*30),0))},sfx=lambda m,t:[m.put(key(),t+i*.032,.8) for i in range(60)]+[m.put(tone([400+i*60],.05),t+i*.17,.2) for i in range(10)]),
 dict(d=1.6,cam=A,say=('gran',['DONE.']),fn=prog(1,1,1),pose={'kid':dict(x=-1.15,mood='fear',look=(.9,.3),o=.9),'gran':dict(mood='smile',look=(0,0))},y=184,sfx=lambda m,t:ding(m,t)),
 dict(d=2.1,cam=((-.4,-17,4.0),(-1.0,-.4,2.6),5.2),say=('kid',['WHERE DID YOU','LEARN THAT?']),pose={'kid':dict(x=-1.15,mood='fear',look=(.9,0)),'gran':dict(mood='smile')},y=40),
 dict(d=1.7,cam=((.8,-17,4.0),(.25,-.4,2.6),5.0),say=('gran',['KNITTING.']),pose={'kid':dict(x=-1.15),'gran':dict(mood='smile',look=(0,0))},y=36),
 dict(d=1.9,cam=((.8,-17,4.0),(.25,-.4,2.75),4.2),pose={'kid':dict(x=-1.15),'gran':lambda v:dict(mood='smug',look=(0,0),L=(70,0,70),R=(70,0,70))},sfx=lambda m,t:sting(m,t+.1))]
Play('gtakes',['GRANDMA','TAKES OVER'],{'kid':(KID,0,-.2,0,0,1.05),'gran':(GRAN,.25,-.2,0,0,1.05)},s,B,('sotano2',8,.17),hl=(0,),ty=26,tdur=2.0).go()
