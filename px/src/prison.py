from play import *
def s():
    # cell
    basement('#7a8494','#5a5f6a',wood=False); warm(1.0)
    for i in range(7): grp(); cyl(-2.42+i*.87,-2.6,0,.09,9,mat('#3a4150',.35,0,.4))
    G={}; bars=None
    window(0,2.05,5.0,1.1,.9,'#5a86c0'); box(1.6,1.0,.0,2.0,1.6,.9,mat('#4a5464',.6),.05); grp()
    # luxury office in the cell at x=20
    basement_=box(20,2.0,-1,9.8,.1,16,mat('#8a3a4a',.9,bump=2),0); warm(1.1,20); box(20.9,-.2,1.2,2.9,1.3,.16,mat('#6a3f22',.4,bump=3),.05); box(20.9,-.6,0,2.6,.6,1.2,'#5a3420',.04)
    with at(21.55,-.2,1.36,0,2.0): crt('#6fd3ff',1.4)
    window(20,1.95,5.0,1.1,.9,'#5a86c0'); [cyl(19.62+i*.25,1.8,5.0,.03,.9,mat('#2a2f3a')) for i in range(4)]; plant(18.0,1.2,0,4.5); frame(21.8,1.93,3.6,1.0,1.3,'#d9a63b'); grp()
    for i in range(3):
        pass
    return {}
CEL=((.9,-19,4.2),(0,0,2.9),8.2); LUX=((20.8,-19,4.4),(20,0,2.9),8.0)
KIDP=dict(KID,top='#f08a2a',hood=None,style='short',leg='#f08a2a')
B=[dict(d=2.0,cam=CEL,cap=('DAY 1',),cy=108,pose={'kid':dict(mood='sad',look=(0,-.6)),'cop':dict(x=9)},sfx=lambda m,t:[m.put(thud(70,.7,5),t+.05,1.2),m.put(tone([310,740],.9,4),t+.05,.35)]),
 dict(d=2.2,cam=CEL,say=('cop',['NO COMPUTERS','IN HERE, KID.']),pose={'kid':dict(mood='sad',look=(.8,.2)),'cop':dict(mood='smug',look=(-.8,0),rz=-20)},y=120),
 dict(d=1.8,cam=((.2,-17,4.2),(-.55,0,2.75),5.4),say=('kid',['IS THERE WI-FI?']),pose={'kid':lambda v:dict(mood='flat' if v<.9 else 'smug',look=(0,0)),'cop':dict(mood='flat',look=(-.8,0),rz=-20)},y=56),
 dict(d=1.5,cam=CEL,cap=('DAY 7',),say=('cop',['WHERE IS HE?!']),y=92,pose={'kid':dict(x=8),'cop':dict(mood='fear',x=-.8,look=(-.4,0),wide=1.1)},sfx=lambda m,t:m.put(thud(60,.5,7),t,1)),
 dict(d=2.4,cam=LUX,say=('kid2',['COFFEE. TWO','SUGARS.']),pose={'kid2':lambda v:dict(mood='smug',look=(-.6,0)),'cop2':dict(mood='sad',look=(.9,.2))},y=86,sfx=lambda m,t:ding(m,t)),
 dict(d=1.8,cam=LUX,say=('cop2',['YES, BOSS.']),pose={'kid2':dict(mood='smug',look=(0,0)),'cop2':lambda v:dict(mood='sad',look=(.9,0),head=(14*ease((v-.4)/.3),0,0))},y=90),
 dict(d=2.6,cam=((21.2,-17,4.2),(20.75,0,3.1),4.9),say=('kid2',['BEST OFFICE','I EVER HAD.']),pose={'kid2':lambda v:dict(mood='smug',look=(0,0),L=(75,10,75),R=(75,10,75))},y=40)]
CP=dict(COP); 
Play('prison',['WHY YOU NEVER','JAIL A HACKER'],{'kid':(KIDP,-.9,-.6,0,0,1.05),'cop':(COP,.86,-.7,0,0,1.05),'kid2':(dict(KIDP,tie='#1d1a16'),20.75,.75,.55,0,1.1),'cop2':(COP,18.7,-1.0,0,25,1.0)},s,B,('sotano1',30,.16),hl=(1,),ty=62,tdur=2.0).go()
