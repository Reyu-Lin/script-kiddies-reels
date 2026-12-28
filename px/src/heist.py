from play import *
def s():
    basement('#2f3a5a','#3a3a4a'); warm(.95); box(0,1.95,1.6,4.2,.1,3.4,mat('#e8dcc0',.8),.03); [box(-1.3+i*1.3,1.88,2.0+(i%2)*1.2,.7,.03,.9,mat(c,.6),.02) for i,c in enumerate(('#d8683c','#4a8a6a','#3d6b8f'))]; tube([(-1.3,1.84,2.6),(0,1.84,3.6),(1.3,1.84,2.6)],.04,mat('#d8322a',.5)); grp()
    # the vault, x=20
    warm(1.0,20); box(20,2.0,-1,12,.1,16,mat('#5a6478',.9),0); cyl(20,1.7,3.9,2.05,.4,mat('#8a93a5',.3,0,.4),rot=(90,0,0),bev=.08,n=64); grp(); cyl(20,1.45,2.2-.05+.0,1.75,.2,mat('#a8b0c0',.3,0,.4),rot=(90,0,0),bev=.05,n=64) if 0 else None
    with rig(20,1.3,4.1) as wh: [box(0,0,-.08,2.2,.12,.16,mat('#d9a63b',.3,0,.4),.03,(0,a,0)) for a in(0,60,120)]
    box(21.75,.6,0,.9,.9,1.9,mat('#2a2f3d',.4),.06); box(21.75,.12,1.35,.62,.05,.1,'#0c0e14',.01); box(21.75,.12,1.5,.62,.05,.22,mat('#5dff8a',.4,1.6),.01); grp()
    # home desk, x=40, with the lonely disk
    basement_=box(40,2.0,-1,10,.1,16,mat('#c98a5a',.9),0); warm(1.0,40); box(40,-.3,0,3.4,1.6,1.7,mat('#8a5a38',.5,bump=3),.05); grp(); D,df=c_floppy(40,-.5,1.72,k=.9)
    return dict(wh=wh,D=D,df=df,idle=lambda t,c:df.set((0,0),'smile',0,blinks(t)))
TR=lambda m,**k:{a:(lambda v,a=a:dict(dict(mood=m,look=(0,0)),**{q:(w(v) if callable(w) else w) for q,w in k.items()})) for a in('boss2','red','kid')}
A=((.9,-19,4.3),(0,0,2.9),8.2); V_=((20.9,-19,4.3),(20.1,0,2.9),8.2)
B=[dict(d=2.4,cam=A,say=('boss2',["WE'VE PLANNED THIS",'FOR 6 MONTHS.']),pose={'boss2':dict(mood='smug',look=(0,0)),'red':dict(x=0),'kid':dict(x=0)},y=100),
 dict(d=1.7,cam=A,say=('red',['GUARDS?']),pose={'red':dict(mood='flat'),'boss2':dict(mood='smug')},y=110),
 dict(d=1.5,cam=A,say=('boss2',['ASLEEP.']),pose={'boss2':dict(mood='smug',look=(0,0))},y=110),
 dict(d=1.6,cam=A,say=('kid',['CAMERAS?']),pose={'boss2':dict(mood='smug')},y=110),
 dict(d=1.5,cam=A,say=('boss2',['OFF.']),pose={'boss2':dict(mood='smug',look=(0,0))},y=110),
 dict(d=1.8,cam=V_,cap=('3:00 A.M.','THE VAULT'),pose={a:dict(mood='smile',look=(.7,.2)) for a in('b2','r2','k2')},sfx=lambda m,t:sting(m,t)),
 dict(d=2.1,cam=V_,say=('b2',['NOW. THE DISK.']),pose={'b2':dict(mood='smug',R=(80,30,10)),'r2':dict(mood='smile',look=(-.8,0)),'k2':dict(mood='smile',look=(-.8,0))},y=100),
 dict(d=2.2,cam=V_,pose={'b2':lambda v:dict(mood='smug' if v<.8 else 'fear',look=(.8,0),R=(80,30,10)),'r2':lambda v:dict(mood='fear',look=(.8,0) if v>.6 else (-.6,0),L=(20,30,20),R=(20,30,20)),'k2':lambda v:dict(mood='fear',look=(0,0) if v>1.2 else (-.8,0),wide=1.1)},say=('r2',['I THOUGHT YOU','HAD IT.']),y=100,sfx=lambda m,t:[m.put(thud(70,.3,10),t+.5+i*.6,.9) for i in range(3)]),
 dict(d=2.7,cam=((40.8,-18,4.2),(40,0,2.55),5.6),fn=lambda v,c:(c['df'].set((0,0) if v<1.4 else (.8,.2),'smile',.5 if .5<v<.9 else 0,blinks(v)),c['D'].set(0,0,hop(v,2,.08) if v<1 else 0)),cap=('MEANWHILE,','AT HOME'),sfx=lambda m,t:ding(m,t+.2))]
Play('heist',['THE PERFECT','HEIST, MINUS','ONE DETAIL'],{'boss2':(BOSS,0,-.3,0,0,1.1),'red':(RED,-1.4,-.7,0,12,.95),'kid':(KID,1.4,-.7,0,-12,.95),'b2':(BOSS,20.35,-.8,0,0,1.05),'r2':(RED,18.95,-.9,0,8,.92),'k2':(KID,21.6,-1.3,0,-8,.88)},s,B,('sotano1',14,.17),hl=(2,),ty=26,tdur=2.3).go()
