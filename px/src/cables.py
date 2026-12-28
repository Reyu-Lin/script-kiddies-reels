from play import *
# a drawer of cables that knot themselves whenever nobody looks
def s():
    basement('#c9864a','#7a4d38'); warm(1.05); box(0,-.2,0,5.0,2.2,2.0,mat('#7a4d2e',.5,bump=3),.05); box(0,-1.36,.5,4.4,.08,1.3,mat('#8f5d38',.5),.05); sph(0,-1.46,1.15,.16,mat('#e0b040',.3,0,.6)); box(0,-.5,2.0,4.4,1.6,.1,'#4a3020',.02); grp()
    col=['#e0364a','#2f6bff','#ffcf3a','#35b56a','#22262f']; NE=[]; KN=[]
    for i,c in enumerate(col):
        with rig(-1.6+i*.8,-.7,2.12) as r:
            tube([(.26*math.cos(a),.18*math.sin(a),.12+.055*j) for j,a in enumerate([k*.5 for k in range(26)])],.075,mat(c,.45)); box(0,-.2,.35,.62,.05,.12,'#f1ece0',.02); sph(0,0,1.62,.0001,mat(c)); q=Face(0,-.3,.95,.42)
        NE.append((r,q)); grp()
    with rig(0,-.7,2.1) as KNOT:
        r_=random.Random(9)
        for i,c in enumerate(col*2):
            P=[(r_.uniform(-1.7,1.7),r_.uniform(-.5,.5),r_.uniform(.1,1.7)) for _ in range(9)]; tube(P,.085,mat(c,.45)); grp()
        kf=Face(0,-.75,.95,1.0)
    return dict(NE=NE,KNOT=KNOT,kf=kf)
A=((.9,-19,5.0),(0,0,3.1),7.8)
def neat(m='smile',l=(0,.6),jig=0): 
    def g(v,c): c['KNOT'].show(False); [(r.show(True),r.set(0,0,hop(v+i*.1,4,.15)*jig,rz=0),q.set(l,m,0,blinks(v,i))) for i,(r,q) in enumerate(c['NE'])]
    return g
def knot(m='smug',l=(0,.4),w=1):
    def g(v,c): [r.show(False) for r,q in c['NE']]; c['KNOT'].show(True); c['KNOT'].set(sz=boing(v,.2)*w,sx=1); c['kf'].set(l,m,0,blinks(v))
    return g
K=lambda **k:dict(dict(x=0,mood='smile',look=(0,-.6)),**k)
B=[dict(d=2.4,cam=A,fn=neat(),cap=('ALL CABLES. PERFECTLY FOLDED.',),cy=96,pose={'kid':K(L=(75,0,75),R=(75,0,75))},sfx=lambda m,t:ding(m,t+.4)),
 dict(d=1.4,cam=A,fn=neat('smile',(0,0)),cap=('1 SECOND LATER',),pose={'kid':dict(x=0,mood='smile',look=(.9,.4),rz=70)},sfx=lambda m,t:m.put(click(),t,.8)),
 dict(d=1.5,cam=A,fn=neat('smug',(.6,.5),1),pose={'kid':dict(x=0,mood='flat',look=(.9,.4),rz=70)},sfx=lambda m,t:[m.put(edge(nz(.12,900,5000),.01,.05),t+i*.13,.35) for i in range(10)]),
 dict(d=2.0,cam=A,fn=knot(),pose={'kid':lambda v:dict(x=0,mood='fear' if v>.4 else 'flat',look=(0,-.7),rz=70*(1-ease(v/.3)),wide=1.2 if v>.4 else 1,o=.8 if v>.4 else 0)},sfx=lambda m,t:sting(m,t+.3)),
 dict(d=2.2,cam=A,fn=knot('smile'),say=('kid',['I WAS GONE FOR','ONE SECOND.']),y=52,pose={'kid':K(mood='sad')}),
 dict(d=1.5,cam=A,fn=neat('fear'),cap=('3 HOURS LATER',),pose={'kid':K(mood='mad',head=(8,0,0))},sfx=lambda m,t:m.put(thud(60,.5,7),t,1)),
 dict(d=1.3,cam=A,fn=neat('smug',(0,.6)),pose={'kid':lambda v:K(mood='flat',look=(0,-.6)) if v<.8 else dict(x=0,mood='flat')},cap=('HE BLINKED',),sfx=lambda m,t:m.put(click(),t+.8,1)),
 dict(d=2.6,cam=A,fn=knot('smug',(0,0),1.25),pose={'kid':dict(mood='mad',o=1,look=(0,-.4),L=(165,25,10),R=(165,25,10))},sfx=lambda m,t:sting(m,t))]
Play('cables',['WHAT CABLES DO','WHEN YOU LOOK AWAY'],{'kid':(KID,0,1.2,1.35,0,1.05)},s,B,('sotano3',50,.16),hl=(1,),ty=28,tdur=2.3).go()
