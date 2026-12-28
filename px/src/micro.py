from play import *
def s():
    box(0,2.2,-1,60,.2,16,mat('#101c30',.9),0); box(0,0,-1.1,60,12,1.1,mat('#16243a',.6),0); area(-4,-6,5,3,700,'#5affb0',(0,0,2)); area(4,-6,5,3,800,'#ff6a4a',(0,0,2)); area(0,-9,5,3,260,'#ffe0c0',(0,0,3))
    r=random.Random(5)
    for i in range(24): box(r.uniform(-3,3),2.05,r.uniform(3.5,8.5),.5,.03,.06,mat('#3adf9a',.4,1.5),0)
    grp(); box(0,-1.1,1.3,4.6,1.2,.12,mat('#27303a',.4),.03); [box(-.95+i*.0,-1.3,1.42,1.9,.7,.05,mat('#39424e',.4),.02) for i in range(1)]; grp()
    # kitchen, revealed far to the right, same pose
    box(20,2.02,-1,9.8,.1,16,mat('#e8c890',.9,bump=2),0); warm(1.1,20); box(20,.4,0,7,1.8,1.9,mat('#f1ece0',.6),.05); box(20,.3,1.9,7,2.0,.14,mat('#8a5a38',.4,bump=3),.03); [box(18.2+i*1.8,-.52,.3,1.4,.05,1.3,mat('#e4dccb',.6),.04) for i in range(3)]; grp()
    box(20.9,.4,2.04,2.3,1.3,1.45,mat('#d6dadf',.4),.08); box(20.6,-.27,2.24,1.45,.06,1.05,mat('#1a2030',.2),.05); [box(21.72+(i%2)*.2,-.28,2.35+(i//2)*.2,.14,.05,.13,mat('#8a93a3',.4),.01) for i in range(6)]; box(21.82,-.28,3.08,.44,.05,.22,mat('#0f2a1e',.3),.01); grp()
    return {}
ty=lambda v:dict(mood='mad',look=(0,-.5),L=(62+12*math.sin(v*38),2,40),R=(62+12*math.cos(v*41),2,40),lean=6)
CLOSE='red'
K=lambda n,s0=0:(lambda m,t:[m.put(tone([1000],.06),t+s0+i*.12,.25) for i in range(n)])
T_=((20.7,-19,4.8),(19.95,0,3.0),7.9)
def clock(txt_): return lambda d,v,p:(d.text((198,226),txt_ if int(v*2)%2==0 or txt_!='12:00' else '',font=V16,fill=(110,255,180)))
B=[dict(d=2.0,cam='red',h=5.0,say=('red',["I'M IN THE",'MAINFRAME.']),pose={'red':ty},y=40,sfx=K(14)),
 dict(d=1.8,cam='red',h=4.6,say=('red',['BYPASSING THE','SECURITY.']),pose={'red':ty},y=40,sfx=K(12)),
 dict(d=1.5,cam='red',h=4.2,say=('boss',['"HURRY UP!"']),off='down',y=318,pose={'red':lambda v:dict(ty(v),mood='fear',look=(.6,.3))},sfx=K(10)),
 dict(d=2.0,cam='red',h=3.9,say=('red',['ONE MORE CODE...']),pose={'red':ty},y=40,sfx=lambda m,t:(K(10)(m,t),m.put(riser(1.8),t,.25))),
 dict(d=1.9,cam=T_,pose={'red2':lambda v:dict(mood='mad',look=(.8,-.2),R=(80,30,10)),'gran':dict(mood='flat',look=(.9,0))},cap=('MISSION COMPLETE','THE CLOCK SAYS 14:32'),sfx=lambda m,t:(m.put(tone([2000],.12),t+.05,.35),m.put(tone([2000],.12),t+.3,.35),m.put(tone([2000],.5),t+.55,.35))),
 dict(d=1.8,cam=T_,say=('gran',['THANK YOU, DEAR.']),pose={'red2':dict(mood='smug',look=(0,0)),'gran':dict(mood='smile',look=(.9,0))},y=70),
 dict(d=2.6,cam=T_,say=('gran',['NOW THE OVEN.']),pose={'red2':lambda v:dict(mood='fear' if v>.7 else 'smug',look=(0,0),wide=1.15 if v>.7 else 1),'gran':dict(mood='smile',look=(0,0))},y=70,sfx=lambda m,t:sting(m,t+.8))]
from snd import riser
Play('micro',['ELITE HACKER','AT WORK'],{'red':(RED,0,.1,.25,0,1.1),'red2':(RED,19.75,-1.0,0,10,1.05),'gran':(GRAN,18.7,-1.3,0,12,.95)},s,B,('tension',0,.24),hl=(0,),ty=300,tdur=1.9).go()
