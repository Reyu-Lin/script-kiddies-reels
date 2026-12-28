from play import *
# the update that attacks at the worst time
def s():
    basement('#2f5a7a','#4a4048'); warm(1.05); box(0,-.4,0,5.4,1.6,1.4,mat('#8a5a38',.5,bump=3),.05); grp(); C,cf=c_crt(1.15,-.2,1.42,k=.95); grp()
    with rig(0,-2.4,0) as U:
        sph(0,0,1.0,1.0,mat('#5dc8ff',.35,.1),(1,.7,1)); grp(); tube([(.62*math.cos(a),-.72,1.0+.62*math.sin(a)) for a in[.5+i*.42 for i in range(12)]],.09,mat('#ffffff',.3,.6)); feet(.35,l=.1); grp(); uf=Face(0,-.76,1.02,.72)
    return dict(C=C,cf=cf,U=U,uf=uf)
A=((.9,-19,4.6),(0,0,2.85),7.6)
def st(ux=None,um='smile',cm='flat',talk=0,big=1,cover=False):
    def g(v,c):
        c['U'].show(ux is not None)
        if ux is not None: a,b=ux; u=ease(v/.35); c['U'].set(a+(b-a)*u,0,hop(v,3,.12)*(v<1)+(1.2 if cover else 0),k=big,sz=1); c['uf'].set((0,0) if talk else (.7,.4),um,(.25+.5*(int(v*9)%2)) if talk and v<talk else 0,blinks(v))
        c['cf'].set((-.7,-.1),cm,0,blinks(v,2))
    return g
ub=lambda L,x,y=190:(lambda d,v,p:bubble(d,x,y,L,(x-8,y+len(L)*14+30),u=(v-.1)/(sum(map(len,L))*.045)))
sy=lambda n:(lambda m,t:(popsfx(m,t,500),blip(m,t+.15,n,380,.42,int(t*5))))
ty=lambda v:dict(mood='mad',look=(.8,-.2),L=(60+12*math.sin(v*36),0,38),R=(60+12*math.cos(v*39),0,38),lean=4)
K=lambda n:(lambda m,t:[m.put(key(),t+i*.09,.75) for i in range(n)])
B=[dict(d=2.0,cam=A,fn=st(),cap=('THESIS DUE IN 5 MINUTES',),cy=96,pose={'kid':ty},sfx=K(20)),
 dict(d=2.3,cam=A,fn=st((-3.5,-.2),talk=1.3),draw=ub(['HI! UPDATE TIME?'],120),pose={'kid':dict(mood='mad',look=(.3,-.6))},sfx=sy(6)),
 dict(d=1.6,cam=A,fn=st((-.2,-.2),um='sad'),say=('kid',['NOT NOW.']),y=70,pose={'kid':dict(mood='mad',look=(.3,-.6),R=(95,10,10))}),
 dict(d=2.2,cam=A,fn=st((3.5,.4),talk=1.3,big=1.15),draw=ub(['HOW ABOUT NOW?'],150,176),pose={'kid':dict(mood='mad',look=(.5,-.5))},sfx=sy(6)),
 dict(d=1.5,cam=A,fn=st((.4,.4),um='sad',big=1.15),say=('kid',['NO!']),y=70,pose={'kid':dict(mood='mad',look=(.5,-.5),L=(150,20,20),R=(150,20,20))}),
 dict(d=1.6,cam=A,fn=st(),cap=('1 WORD LEFT',),pose={'kid':lambda v:dict(ty(v),mood='smile')},sfx=K(14)),
 dict(d=2.4,cam=A,fn=st((0,0),um='smug',cm='fear',talk=1.4,big=2.0),draw=ub(['TOO LATE.'],135,60),pose={'kid':dict(mood='fear',wide=1.2,look=(0,0))},sfx=lambda m,t:(sting(m,t),blip(m,t+.2,5,170,.5,7))),
 dict(d=3.0,cam=A,fn=st((0,0),um='smile',big=2.0),cap=('UPDATING... 1% OF 1,204','DO NOT TURN OFF YOUR LIFE'),pose={'kid':dict(mood='sad',look=(0,0))},sfx=lambda m,t:[m.put(tone([660],.1),t+i*.5,.15) for i in range(5)])]
Play('update',['THE UPDATE','ALWAYS KNOWS'],{'kid':(KID,-1.15,.25,.35,10,1.05)},s,B,('sotano1',24,.17),hl=(1,),ty=30,tdur=1.95).go()
