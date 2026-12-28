from play import *
N=46
def s():
    basement('#6a8a5a','#6a4a3a'); warm(1.0); box(.85,-.4,0,2.8,1.4,1.4,mat('#8a5a38',.5,bump=3),.05); grp(); C,cf=c_crt(1.15,-.2,1.4,k=.85); grp(); D=[]; r=random.Random(4); col=['#2f6bff','#e04d8a','#ffb02e','#35b56a','#8d55b8','#e0563a','#30343f']
    for i in range(N):
        with rig(-.62+r.uniform(-.1,.1),-1.5+r.uniform(-.08,.08),.0+i*.128,r.uniform(-14,14)) as d: box(0,0,0,1.0,1.0,.11,mat(col[i%7],.4),.03); box(0,-.5,.025,.7,.02,.06,'#f7f3ea',0)
        D.append(d); grp()
    def n(k): [d.show(i<k) for i,d in enumerate(D)]
    def idle(t,c): n(N); cf.set((0,0),'flat',0,blinks(t))
    return dict(n=n,D=D,cf=cf,C=C,idle=idle)
def st(a,b,T,mo='flat'):
    def f(v,c):
        k=int(a+(b-a)*min(1,v/T)); c['n'](k); c['cf'].set((-.5,0),mo,0,blinks(v)); [d.set(0,0,0) for d in c['D']]
    return f
def fall(v,c):
    c['cf'].set((-.6,.3),'fear',.9,False,1.15)
    for i,d in enumerate(c['D']): u=max(0,v-.25-(N-i)*.008); q=min(1,u/.7); h=i*.128; d.show(True); d.set((i%5-2)*.55*q-.3*q,-.9*q*(i%3),-h*q*q+(i%4)*.05*q,rx=90*q*(i%3-1),ry=220*q*((i%2)*2-1),rz=50*q)
A=((.9,-19,4.6),(0,0,3.1),8.6)
cnt=lambda a,b,T:(lambda d,v,p:txt(d,(W/2+58,86),f'DISK {int(a+(b-a)*min(1,v/T))}/47',F16,YE,ow=2))
B=[dict(d=2.2,cam=A,fn=st(1,3,2),draw=cnt(1,3,2),pose={'kid':dict(mood='smile',look=(.7,0),R=(70,10,30))},sfx=lambda m,t:[m.put(click(),t+.3+i*.7,1.1) or m.put(thud(150,.12,25),t+.35+i*.7,.8) for i in range(3)]),
 dict(d=2.6,cam=A,fn=st(3,30,2.6),draw=cnt(3,30,2.6),pose={'kid':lambda v:dict(mood='flat',look=(.6,.5),R=(70+25*math.sin(v*30),10,30))},sfx=lambda m,t:[m.put(click(),t+i*.095,.9) for i in range(27)]),
 dict(d=1.7,cam=A,fn=st(30,45,1.4),draw=cnt(30,45,1.4),pose={'kid':lambda v:dict(mood='sad',look=(.6,.8),L=(120,0,60),R=(120,0,60))},sfx=lambda m,t:[m.put(click(),t+i*.095,.9) for i in range(15)]),
 dict(d=1.8,cam=A,fn=st(46,46,1),draw=cnt(46,46,1),say=('kid',['ONE MORE!']),y=126,pose={'kid':lambda v:dict(mood='smile',look=(0,0),wide=1.1,L=(160,20,10),R=(160,20,10),z=hop(v,3,.12))},sfx=lambda m,t:m.put(riser(1.6),t,.25)),
 dict(d=2.3,cam=A,fn=lambda v,c:(c['n'](N),c['cf'].set((-.6,0),'sad',.4 if v<1.2 else 0)),cap=('DISK 46 IS DAMAGED','PLEASE START AGAIN'),cy=40,pose={'kid':lambda v:dict(mood='fear',look=(.8,0) if v<1.3 else (0,0),wide=1.2)},sfx=lambda m,t:(m.put(edge(tone([140,185],.5)),t+.05,.5),m.put(edge(tone([140,185],.5)),t+.65,.5))),
 dict(d=3.0,cam=A,fn=fall,pose={'kid':lambda v:dict(mood='mad',o=1,look=(0,.5),L=(165,25,10),R=(165,25,10),x=.05*math.sin(v*50))},sfx=lambda m,t:(sting(m,t),[m.put(thud(150+7*i,.1,25),t+.4+i*.035,.8) for i in range(28)]))]
from snd import riser
Play('disks47',['INSTALLING 1 GAME','IN 1995'],{'kid':(KID,-1.55,-.3,0,14,1.0)},s,B,('oficina1',14,.16),hl=(1,),ty=30,tdur=2.2).go()
