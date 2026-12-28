from play import *
SH=dict(top='#22262f',hood='#22262f',hair='#17130f',skin='#e8b590'); PH=dict(top='#5a2a7a',leg='#22262f',hair='#17130f',style='spike',skin='#c98d63',glasses='#0c0c10'); KV=dict(top='#5a9a5a',leg='#8a7a5a',hair='#c98a3a',style='short',skin='#f0c6a6',tie='#c0392b')
def s():
    basement('#3f3a6a','#3a3040'); area(-4,-6,8,4,1300,'#ffe2b8',(0,0,1.5)); area(5,-6,4,3,600,'#6fd3ff',(0,0,1.5)); deskpc(0,1.2,0,w=2.0,k=4.2); return {}
A=((.9,-19,4.6),(0,0,3.05),7.8)
P=lambda a,m,o={}:dict({'a':dict(mood='smug',look=(0,0)),'b':dict(mood='smug',look=(0,0)),'c':dict(mood='smile',look=(0,0))},**{a:dict(dict(mood=m,look=(0,0)),**o)})
B=[dict(d=2.0,cam='a',h=4.6,y=70,say=('a',['I AM SHADOW.']),pose=P('a','smug',dict(L=(75,0,75),R=(75,0,75))),sfx=lambda m,t:m.put(thud(50,.8,4),t+.2,1)),
 dict(d=2.0,cam='b',h=4.6,y=62,say=('b',['I AM PHANTOM.']),pose=P('b','smug',dict(L=(75,0,75),R=(75,0,75))),sfx=lambda m,t:m.put(thud(45,.8,4),t+.2,1)),
 dict(d=1.8,cam='c',h=4.6,y=70,say=('c',['HI! KEVIN.']),pose=P('c','smile',dict(R=(150,15,20)))),
 dict(d=2.0,cam=A,y=130,say=('a',['NO. YOUR','HACKER NAME.']),pose=dict(P('a','flat',dict(look=(.8,0))),b=dict(mood='flat',look=(.8,0)))),
 dict(d=2.0,cam='c',h=4.4,y=52,say=('c',['THAT IS MY','HACKER NAME.']),pose=P('c','smile')),
 dict(d=1.9,cam='b',h=4.6,y=62,say=('b',["SO WHAT'S YOUR",'REAL NAME?']),pose=P('b','flat',dict(look=(.7,0)))),
 dict(d=2.6,cam='c',h=3.7,y=36,say=('c',['DEATHBLADE.']),pose=P('c','flat',dict(look=(0,0))),sfx=lambda m,t:(m.put(thud(38,2.0,2),t+.3,1.6),m.put(edge(tone([55,58,82],2.0,1),.05,.4),t+.3,.5))),
 dict(d=2.4,cam=A,cap=('NOBODY SPOKE FOR AN HOUR',),pose=dict(a=dict(mood='fear',look=(.8,0),wide=1.2),b=dict(mood='fear',look=(.8,0),wide=1.2,x=-.35),c=dict(mood='smile',look=(0,0),R=(150,15,20))),sfx=lambda m,t:[m.put(edge(nz(.15,2500,4500),.02,.05),t+.3+i*.5,.1) for i in range(4)])]
Play('nickname',['PICKING YOUR','HACKER NAME'],{'a':(SH,-1.55,-.1,0,0,.92),'b':(PH,-.15,.1,0,0,.92),'c':(KV,1.45,-.4,0,0,.92)},s,B,('neon3',10,.16),hl=(1,),ty=28,tdur=1.95).go()
