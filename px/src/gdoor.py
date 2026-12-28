from play import *
def s():
    # upstairs hall at x=0 (front door open), basement at x=20
    basement('#c98f5a','#7a4d38'); warm(1.0); box(-2.6,2.05,0,2.4,.1,5.2,mat('#1d2a4a',.8),0); frame(2.6,2.05,3.2,1.2,1.4,'#6fa87a'); plant(3.1,1.4,0,4)
    warm(1.0,20); basement_wall=box(20,2.02,-1,9.6,.1,16,mat('#4d3e70',.9,bump=2),0)
    C=[]
    for i,x in enumerate((18.4,20,21.6)):
        with rig(x,1.0,0) as r: deskpc(0,0,w=1.45,k=3.6)
        C.append(r); grp()
    with rig(1.05,-1.15,2.0) as tray:
        cyl(0,0,0,.62,.07,mat('#d6dadf',.3,0,.5)); [cyl(.3*math.cos(a),.3*math.sin(a),.07,.17,.08,mat('#c98a45',.7),bev=.03) for a in(0,1.25,2.5,3.8,5)]
    def idle(t,c): tray.show(True); [r.set() for r in C]
    return dict(C=C,tray=tray,idle=idle)
def down(k):
    def f(v,c):
        c['tray'].show(False)
        for i,r in enumerate(c['C']): u=max(0,min(1,(v-.25-i*.35+k)/.4)); r.set(0,0,-3.6*u*u); 
    return f
hall=((1.0,-19,4.0),(-.35,-.4,2.55),8.4); base=((20.8,-19,4.2),(20,0,2.6),8.2)
tr=dict(L=(40,-5,50),R=(55,-20,45))
run=lambda ph:(lambda v:dict(mood='fear',walk=5,x=1.5*math.sin(v*4.2+ph),rz=55*math.cos(v*4.2+ph),L=(120,20,40),R=(120,20,40),wide=1.1))
B=[dict(d=2.0,cam=hall,say=('cop',['WE GOT A REPORT','OF HACKERS.']),pose={'cop':dict(mood='mad',rz=35,look=(.8,0)),'gran':dict(tr,mood='smile',rz=-25,look=(-.9,0))},sfx=lambda m,t:ding(m,t)),
 dict(d=1.5,cam=base,pose={'kid':run(0),'red':run(2.4)},fn=lambda v,c:down(-9)(v,c),sfx=lambda m,t:[m.put(key(),t+.1*i,.8) for i in range(14)]),
 dict(d=2.0,cam=hall,say=('gran',['HACKERS? MY,','HOW AWFUL.']),pose={'cop':dict(mood='flat',rz=35,look=(.8,0)),'gran':dict(tr,mood='sad',rz=-15)}),
 dict(d=1.9,cam=base,pose={'kid':run(1),'red':run(3.4)},fn=down(0),sfx=lambda m,t:[m.put(thud(85,.4,9),t+.6+i*.35,1.1) for i in range(3)]),
 dict(d=1.8,cam=hall,say=('cop',["WHAT'S THAT",'NOISE?']),pose={'cop':dict(mood='mad',rz=20,look=(0,-1)),'gran':dict(tr,mood='fear',rz=-15,look=(0,0))},sfx=lambda m,t:m.put(thud(60,.6,6),t,1.2)),
 dict(d=1.9,cam='gran',h=5.0,say=('gran',['THE WASHING','MACHINE. COOKIE?']),pose={'gran':dict(tr,mood='smile')},y=36),
 dict(d=1.5,cam=hall,pose={'cop':lambda v:dict(mood='smile',rz=35,look=(.8,-.2),R=(90,-30,60 if int(v*6)%2 else 40),o=.7 if int(v*6)%2 else .1),'gran':dict(tr,mood='smug',rz=-25)},sfx=lambda m,t:[m.put(nz(.09,900,5000)*ex(.09,40),t+.15+i*.33,.6) for i in range(4)]),
 dict(d=2.6,cam=base,pose={'kid':dict(mood='smile',L=(75,-20,80),R=(75,-20,80)),'red':dict(mood='smile',L=(75,-20,80),R=(75,-20,80))},fn=down(9),cap=('NOTHING TO SEE HERE','LAUNDRY ROOM SINCE 1994'),cy=70,sfx=lambda m,t:ding(m,t))]
Play('gdoor',['NEVER QUESTION','GRANDMA'],{'cop':(COP,-1.55,-.6,0,0,1.05),'gran':(GRAN,.95,-.5,0,0,1),'kid':(KID,19.1,-.8,0,0,1),'red':(RED,20.9,-.8,0,0,1)},s,B,('sotano3',4,.17),hl=(1,),ty=30).go()
