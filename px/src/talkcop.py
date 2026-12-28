from play import *
def s():
    basement('#7aa0b8','#6a7a5a'); warm(1.05); door(1.35,1.9,0,'#c8642f'); warm(1.0,20); door(20,1.9,0,'#c8642f'); 
    with rig(-1.62,-1.75,1.3) as nt: box(0,0,0,.75,.05,.95,'#f7f3ea',.02); [box(0,-.03,.15+i*.17,.55,.01,.04,'#8a93a5',0) for i in range(4)]
    return {}
R_=dict(L=(62,-6,62))
A=((1.0,-19,4.2),(-.1,-.4,2.65),8.6)
N=lambda v:dict(R_,mood='flat',look=(-.5,-.8) if v<1.2 else (.8,0))
cop=lambda f:(lambda v:dict(L=(66,-14,58),**f(v)))
B=[dict(d=2.4,cam=A,say=('cop',['WE JUST WANT','TO TALK.']),pose={'cop':cop(lambda v:dict(mood='flat',look=(.8,0))),'red':dict(mood='fear',look=(-.8,0))},sfx=lambda m,t:knock(m,t)),
 dict(d=1.8,cam='red',h=5,say=('red',['TO WHO?']),pose={'red':dict(mood='fear',look=(-.8,0))},y=44),
 dict(d=2.6,cam='cop',h=5,say=('cop',['A HACKER CALLED...']),pose={'cop':cop(lambda v:dict(mood='flat',look=(-.3,-1)))},y=44),
 dict(d=2.2,cam='cop',h=4.5,say=('cop',['"XX_TOASTER','LORD_XX"']),pose={'cop':cop(lambda v:dict(mood='flat',look=(-.3,-1) if v<1.2 else (0,0)))},y=40,sfx=lambda m,t:sting(m,t+.1)),
 dict(d=1.7,cam='red',h=4.7,pose={'red':lambda v:dict(mood='fear',look=(0,0),wide=1.15,x=.03*math.sin(v*40))},sfx=lambda m,t:[m.put(thud(70,.25,12),t+i*.4+q,.9) for i in range(4) for q in(0,.13)]),
 dict(d=1.9,cam='red',h=4.7,say=('red',['NEVER HEARD','OF HIM.']),pose={'red':dict(mood='smile',look=(0,.3))},y=40),
 dict(d=2.4,cam='cop',h=4.7,say=('cop',["HE'S THE WORST","WE'VE EVER SEEN."]),pose={'cop':cop(lambda v:dict(mood='smug',look=(0,0)))},y=40),
 dict(d=3.0,cam='red',h=4.5,say=('red',['EXCUSE ME?!']),pose={'red':lambda v:dict(mood='mad',look=(-.6,0),wide=1.1,L=(150,20,30),R=(150,20,30),z=hop(v,4,.08) if v<1.2 else 0)},y=44,sfx=lambda m,t:sting(m,t))]
Play('talkcop',['WHAT IS YOUR','HACKER NAME?'],{'cop':(COP,-1.45,-.7,0,18,1.05),'red':(dict(RED,glasses='#1d1a16'),1.2,-.6,0,-14,1)},s,B,('oficina4',6,.15),hl=(1,),ty=30).go()
