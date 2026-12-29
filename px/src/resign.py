from play import *
def s():
    basement('#8a5a4a','#5a4032'); warm(1.05); deskpc(20,2,0); box(0,-1.0,0,2.9,1.3,1.35,mat('#6a3d28',.4,bump=3),.05); frame(1.5,1.95,4.0,1.1,1.3,'#d9a03a'); plant(-1.8,1.2,0,3.4); grp()
    with rig(-.2,-1.35,1.37) as LT: box(0,0,0,.95,.6,.03,mat('#f7f3ea',.5),.02); box(-.1,-.05,.03,.6,.05,.01,'#8a93a5',0); box(-.1,.1,.03,.6,.05,.01,'#8a93a5',0)
    return dict(LT=LT)
A=((.9,-19,4.8),(0,0,2.95),7.4); BB=((1.6,-17,4.2),(.95,0,3.3),5.0); KK=((-.4,-17,4.0),(-.95,0,3.0),5.0)
def st(l=True): return lambda v,c:c['LT'].show(l)
bs=lambda m='flat',l=(-.7,0),**k:dict(dict(mood=m,look=l,L=(60,0,60),R=(60,0,60)),**k); kd=lambda m='flat',l=(.7,.2),**k:dict(dict(mood=m,look=l),**k)
B=[dict(d=2.2,cam=A,fn=st(),say=('kid',['I QUIT CRIME.']),y=88,pose=dict(kid=kd(R=(80,10,20)),boss=bs())),
 dict(d=2.0,cam=BB,fn=st(),say=('boss',['TWO WEEKS NOTICE?']),pose=dict(boss=bs('smile'),kid=kd()),y=44),
 dict(d=1.6,cam=KK,fn=st(),say=('kid',['...YES?']),pose=dict(kid=kd('fear'),boss=bs()),y=44),
 dict(d=2.2,cam=BB,fn=st(),say=('boss',['RETURN THE LAPTOP','AND THE BALACLAVA.']),pose=dict(boss=bs(),kid=kd()),y=44),
 dict(d=1.9,cam=KK,fn=st(),say=('kid',['OK. ANYTHING ELSE?']),pose=dict(kid=kd('smile'),boss=bs()),y=44),
 dict(d=2.2,cam=BB,fn=st(),say=('boss',['EXIT INTERVIEW.']),pose=dict(boss=bs('smug',(0,0)),kid=kd()),y=44,sfx=lambda m,t:m.put(thud(50,.8,4),t+.9,1)),
 dict(d=2.4,cam=A,fn=st(),say=('cop',['HI. HAVE A SEAT.']),y=62,pose=dict(cop=lambda v:dict(x=-20.0,mood='smile',look=(-.7,-.2),R=(20,14,20)),kid=kd('fear',(.6,.2),wide=1.2),boss=bs('smug',(0,0))),sfx=lambda m,t:(m.put(thud(90,.35,10),t,1.1),m.put(edge(tone([240,310],.35,6)),t+.02,.2),sting(m,t+.5))),
 dict(d=2.8,cam=BB,fn=st(),say=('boss',['WE VALUE','YOUR FEEDBACK.']),pose=dict(boss=bs('smile',(0,0)),cop=dict(x=9)),y=44)]
Play('resign',['HOW TO','QUIT CRIME'],{'kid':(KID,-1.35,-.6,0,10,1.0),'boss':(BOSS,1.0,.5,0,0,1.08),'cop':(COP,20,1.3,.35,0,1.0)},s,B,('oficina4',10,.16),hl=(1,),ty=26,tdur=2.15).go()
