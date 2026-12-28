from play import *
def s():
    basement('#5b4a78','#5a4032'); warm(1.1); deskpc(-3.0,1.2,0); deskpc(3.0,1.2,0); box(0,-1.7,0,1.0,.7,.05,'#3a2a22',.01); grp()
    G={}
    with rig() as pcs: shelf(0,1.95,4.6,3.6,seed=3)
    bk=[]
    for x,c in((-1.38,'#b5473c'),(0,'#3d6b8f'),(1.38,'#4f7d58')):
        with rig(x,-1.32,1.75) as b: bookprop(c)
        bk.append(b); grp(); b.show(False)
    # police outside: another set far to the right
    door(20,2.0,0,'#4a6a8a'); warm(1.1,20); point(18,-1,6,160,'#ff4a4a'); point(22,-1,6,160,'#4a7aff'); G['bk']=bk
    G['idle']=lambda t,c:[b.show(False) for b in bk]; return G
holds=lambda v:dict(L=(52,-8,62),R=(52,-8,62))
def books(v,c): [b.show(True) for b in c['bk']]
trio=((1.0,-19,4.4),(0,-.6,2.5),8.3)
B=[dict(d=2.2,cam='cop',h=5.6,say=('cop',['POLICE!','OPEN UP!']),pose={'cop':lambda v:dict(mood='mad',R=(120+25*math.sin(v*18),5,40))},y=108,sfx=lambda m,t:(knock(m,t),knock(m,t+.9))),
 dict(d=1.5,cam=trio,pose={a:lambda v,a=a:dict(mood='fear',wide=1.15,look=(math.sin(v*12+ord(a[0])),0),x=.12*math.sin(v*22+ord(a[0])),L=(130,20,40),R=(130,20,40)) for a in('kid','red','gran')},sfx=lambda m,t:sting(m,t)),
 dict(d=2.2,cam=trio,say=('red',["WE'RE A...",'BOOK CLUB!']),fn=books,pose={a:(lambda v,a=a:dict(holds(v),mood='smile',look=(0,0))) for a in('kid','red','gran')},sfx=lambda m,t:[m.put(thud(140,.12,25),t+i*.06,.8) for i in range(3)]),
 dict(d=1.7,cam='cop',h=5.2,say=('cop',['WHAT BOOK?']),pose={'cop':dict(mood='mad',look=(0,0))},y=40),
 dict(d=1.5,cam=trio,fn=books,pose={'kid':lambda v:dict(holds(v),mood='fear',look=(1,0) if v<.8 else (0,0)),'red':lambda v:dict(holds(v),mood='fear',look=(-1,0) if v<.4 else (1,0)),'gran':lambda v:dict(holds(v),mood='smile',look=(0,0))},sfx=lambda m,t:[m.put(click(),t+.3*i,.7) for i in range(5)]),
 dict(d=1.9,cam='gran',h=5.0,say=('gran',['THE PHONE BOOK.']),fn=books,pose={'gran':lambda v:dict(holds(v),mood='smile')},y=40),
 dict(d=1.6,cam='cop',h=5.0,pose={'cop':lambda v:dict(mood='flat',look=(0,.2),head=(0,8*ease(v/.6),0))},cap=('...',),sfx=lambda m,t:m.put(edge(nz(1.4,2500,6000)*(np.sin(PI2*7*tt(1.4))>.3),.05,.1),t+.1,.08)),
 dict(d=2.7,cam='cop',h=5.2,say=('cop',['WHO DIES AT','THE END?']),pose={'cop':lambda v:dict(mood='smile' if v>.2 else 'flat',look=(0,0))},y=40,sfx=lambda m,t:ding(m,t+1.3))]
Play('police',['WHEN THE','COPS KNOCK'],{'kid':(KID,-1.38,-.4,0,0,1),'red':(RED,1.38,-.4,0,0,1),'gran':(GRAN,0,-.4,0,0,1),'cop':(COP,20,-.5,0,0,1.15)},s,B,('sotano1',10,.16),hl=(1,),ty=30).go()
