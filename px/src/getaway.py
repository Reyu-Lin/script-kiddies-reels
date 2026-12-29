from play import *
# the getaway driver is grandma
def car(c='#e0b030',pol=False):
    m=mat(c,.35,.05); box(0,0,.35,5.0,1.9,.95,m,.2); box(-.1,.45,1.25,3.0,1.0,.12,m,.05); box(1.62,-.0,1.2,.1,1.5,1.0,mat('#a8d4e8',.2,.3),.03,(0,14,0)); box(-1.75,.1,1.2,.5,1.5,.35,mat('#8a4a38',.6),.12); grp()
    [ (cyl(x,-.85,.42,.45,.3,mat('#22252c',.7),rot=(90,0,0)),cyl(x,-1.02,.42,.2,.04,mat('#c9ced4',.3,0,.5),rot=(90,0,0))) for x in(-1.55,1.55)]; box(2.45,-.3,.75,.12,.9,.25,mat('#fff2b0',.4,1.5),.03); box(-2.47,-.3,.75,.1,.7,.22,mat('#ff3a3a',.4,1),.03); grp()
    if pol: box(-.1,.1,1.25,2.9,1.4,1.2,mat('#9ac8e0',.3,.2),.1); box(-.1,.1,2.4,3.0,1.6,.2,m,.08)
    pol and box(0,-.96,.65,2.2,.03,.28,mat('#2f5bff',.5),.02)
def s():
    box(0,4.4,-1,60,.2,16,mat('#8fb8d8',.9),0); box(0,0,-1.05,60,14,1.05,mat('#5a5f6a',.7,bump=2),0); [box(x*2.4,-2.6,.0,1.2,.22,.02,'#f1ead0',0) for x in range(-12,13)]; warm(1.2); warm(1.0,0); grp(); HS=[]
    r=random.Random(4)
    for i in range(9):
        with rig() as h:
            H=r.uniform(3.6,6.2); box(0,3.6,0,2.6,.8,H,mat(['#c96a5a','#e0a85a','#7a9a6a','#9a7ab0'][i%4],.8,bump=2),.05); [box(-.7+a*1.4,3.18,1.0+b*1.3,.6,.05,.75,mat('#dff0ff',.4,.5),.02) for a in(0,1) for b in range(int((H-1)/1.3))]
        HS.append(h); grp()
    with rig() as C: car()
    with rig(0,-3.0,-.55) as PC:
        car('#f1f1f1',True)
        with rig(-.35,0,2.6) as r1: box(0,0,0,.6,.5,.28,mat('#ff2a2a',.4,4),.05)
        with rig(.35,0,2.6) as r2: box(0,0,0,.6,.5,.28,mat('#2a5aff',.4,4),.05)
    with rig(1.95,-1.0,.62) as bl: box(0,0,0,.3,.08,.2,mat('#ffa020',.4,5),.03)
    return dict(HS=HS,C=C,PC=PC,r1=r1,r2=r2,bl=bl,x=[0.,0.])
A=((.9,-20,4.4),(0,0,2.85),8.0)
def st(sp=0,pol=None,blink=False,snail=False):
    def g(v,c):
        for i,h in enumerate(c['HS']): h.set(((i*3.0-12-(sp*(v+c.get('b',0)))+12)%27)-12)
        b=.03*abs(math.sin(v*14))*(sp>0); c['C'].set(0,0,b); c['bl'].show(blink and int(v*3)%2==0); c['PC'].show(pol is not None)
        if pol: x=pol(v); c['PC'].set(x,0,.03); c['r1'].show(int(v*8)%2==0); c['r2'].show(int(v*8)%2==1)
    return g
W=lambda **k:k
kb=lambda x,L,y=66,tx=None:(lambda d,v,p:bubble(d,x,y,L,(tx or x,y+len(L)*14+50),u=(v-.1)/(sum(map(len,L))*.045)))
from say import *
import say as _s
def sp_(n,L): return lambda m,t: blip(m,t+.1,max(2,sum(map(len,L))//3),{'kid':300,'gran':430,'boss':180}[n],.45,len(L[0]))
def bt(d,n,x,L,fn,**k): return dict(d=d,cam=A,fn=fn,draw=kb(x,L),sfx=lambda m,t:(sp_(n,L)(m,t),k.get('ex',lambda m,t:0)(m,t)),pose=k.get('pose',{}))
hum=lambda f:(lambda m,t:m.put(edge(tone([f,f*1.5],2.4,0),.05,.1),t,.12))
B=[bt(1.9,'kid',88,['DRIVE! DRIVE!'],st(0),pose={'kid':dict(mood='fear',look=(.8,0),wide=1.2)}),
 bt(2.0,'gran',186,['SEATBELTS FIRST.'],st(0),pose={'gran':dict(mood='flat',look=(-.8,0)),'kid':dict(mood='sad',look=(.8,0))}),
 dict(d=1.5,cam=A,fn=st(0),cap=('CLICK.',),cy=40,pose={'kid':dict(mood='sad',look=(0,-.7))},sfx=lambda m,t:m.put(click(),t+.3,1.6)),
 dict(d=2.2,cam=A,fn=st(.8),cap=('GETAWAY SPEED: 19 MPH',),cy=40,pose={'gran':dict(mood='smile',look=(.8,0)),'kid':dict(mood='mad',look=(.8,0))},sfx=hum(55)),
 dict(d=2.6,cam=A,fn=st(.8,pol=lambda v:-8.5+6.4*v),cap=('THE POLICE PASSED US.',),cy=40,pose={'gran':dict(mood='smile',look=(.8,0)),'kid':lambda v:dict(mood='fear',look=(max(-1,min(1,-2+1.5*v)),0),wide=1.2)},sfx=lambda m,t:(hum(55)(m,t),m.put(siren(2.4),t,.25))),
 bt(2.0,'kid',88,["THEY DIDN'T","EVEN LOOK!"],st(.8),pose={'kid':dict(mood='smile',look=(.8,.2))},ex=hum(55)),
 bt(3.0,'gran',186,['NOBODY EVER','LOOKS, DEAR.'],st(.8,blink=True),pose={'gran':dict(mood='smug',look=(0,0))},ex=lambda m,t:(hum(55)(m,t),[m.put(click(),t+.3*i,.7) for i in range(9)]))]
Play('getaway',['THE BEST','GETAWAY DRIVER'],{'kid':(KID,-.86,.15,.4,0,.8),'gran':(GRAN,.72,.15,.4,0,.8)},s,B,('tension',4,.16),hl=(1,),ty=26,tdur=1.85).go()
