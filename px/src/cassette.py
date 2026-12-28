from how import *
def outside():
    basement('#c9864a','#7a4d38'); warm(1.1); box(0,-.6,0,12,5,.9,mat('#8a5a38',.5,bump=3),.05); grp(); box(0,.3,.9,4.4,1.8,2.6,mat('#2a2f3a',.4),.12); box(0,-.65,1.7,2.9,.1,1.6,mat('#3a4150',.4),.05); [box(-1.6+i*.8,-.7,1.05,.62,.35,.32,mat(['#e0364a','#c9ced4','#c9ced4','#c9ced4','#c9ced4'][i],.4),.05) for i in range(5)]; grp()
    with rig(0,-.85,1.85) as T:
        box(0,0,0,2.2,.2,1.4,mat('#ffcf3a',.4),.08); box(0,-.11,.5,1.8,.03,.7,mat('#f7f3ea',.6),.03); [cyl(e*.45,-.1,.62,.2,.08,mat('#22262f',.5),rot=(90,0,0)) for e in(-1,1)]
    grp()
    with rig(0,-1.3,2.5) as h:
        with at(m=Matrix.Translation((.5,-.6,-.1))@Euler((math.radians(-62),0,math.radians(8))).to_matrix().to_4x4()@Matrix.Scale(1.3,4)): hand(curl=(.25,.3,.4,.55),thumb=.4)
    def upd(t): u=ease(seg(t,.2,1.3)); cam((1.1,-15,5.2),(0,0,2.3),6.0-.3*ease(t/2.2)); T.set(0,-2.0*(1-u),.6*(1-u)); q=ease(seg(t,1.4,1.9)); h.set(0,-2.0*(1-u)-1.6*q,.6*(1-u)-.8*q)
    return upd
def inside():
    cut('#5a4a3a',8.8,4.7,'#d9cfb8'); RL=[]
    box(0,.3,-.2,4.1,.5,3.4,mat('#ffcf3a',.45),.12); box(0,0,.15,3.7,.1,2.7,mat('#3a2f28',.6),.05); grp()
    for e in(-1,1):
        with rig(e*.95,-.15,1.6) as r: cyl(0,0,0,.95,.14,mat('#5a3a28',.5),rot=(90,0,0))
        with rig(e*.95,-.32,1.6) as w: cyl(0,0,0,.3,.14,mat('#f7f3ea',.5),rot=(90,0,0)); [box(.2*math.cos(a),-.1,.2*math.sin(a)-.05,.1,.1,.1,'#22262f',.01) for a in[k*1.047 for k in range(6)]]
        RL.append((r,w)); grp()
    tm=mat('#6a4228',.5); tube([(-1.85,-.25,1.5),(-1.8,-.25,.3),(0,-.25,.12),(1.8,-.25,.3),(1.85,-.25,1.5)],.05,tm); grp()
    box(0,-.35,-.95,.75,.5,.9,mat('#c9ced4',.3,0,.6),.08); box(0,-.38,-.05,.4,.45,.12,mat('#e0364a',.4),.03); grp(); BT=[]
    for i in range(16):
        with rig() as b: box(0,0,0,.13,.08,.13 if i%3 else .24,mat('#5dff8a' if i%3 else '#ffcf3a',.4,3),.02)
        BT.append(b)
    grp(); box(0,.1,-3.9,3.5,.5,2.1,mat('#d9cfb8',.5),.1); box(0,-.18,-3.7,3.1,.04,1.7,mat('#1b2a3a',.4,.2),.04); PX=[]; r=random.Random(5)
    ART=["....X.....","...XXX....","...X.X....","..XXXXX...","..XXXXX.X.",".X.XXX..XX","..X...X.X."]
    for j,row in enumerate(ART):
        for i,ch in enumerate(row):
            if ch=='X':
                with rig(-1.0+i*.22,-.22,-2.25-j*.2) as p: box(0,0,-.1,.21,.03,.19,mat('#6dffb4',.4,1.5),0)
                PX.append(p)
    warm(1.05); T0,T1=1.0,8.8
    def upd(t):
        cam((.7,-17,1.0),(0,0,0),8.8); u=seg(t,T0,T1); go=T0<t<T1; a=min(max(t-T0,0),T1-T0)*150
        for k,(r_,w) in enumerate(RL): q=.95-.4*u if k==0 else .55+.4*u; r_.set(k=1,sx=q/.95,sz=q/.95); w.set(ry=a*(1/q)*.7)
        for i,b in enumerate(BT): v=(t*.5+i/16)%1; b.show(go); x=-1.75+3.5*v; b.set(x,-.36,.12+.14*(abs(x)/1.8)**2) if v<.5 or i%2 else b.set(x,-.36,.12+.14*(abs(x)/1.8)**2)
        for i,p in enumerate(PX): p.show(i<len(PX)*u); w=max(0,t-8.8); p.set(.5*math.sin(i*7.1)*min(1,w*6)*(w>0),0,-.0-.25*math.sin(i*3.3)*min(1,w*6),rz=0)
        upd.pts={'t':(1.2,-.4,.2),'h':(0,-.7,-.3),'s':(0,-.4,-2.4)}
    return upd
def l1(d,t,p): title(d,['GAMES USED TO','COME ON TAPE'],22,{1:YE})
def l2(d,t,p): L(d,t,p,[(.3,2.6,135,28,'NOT MUSIC.','A GAME, SAVED AS NOISE','t'),(2.8,4.8,135,28,'THE HEAD HEARS THE TAPE','LONG BEEP 1, SHORT BEEP 0','h'),(5.0,7.0,135,28,'BEEP BY BEEP','THE GAME APPEARS','s'),(7.2,8.8,135,28,'5 MINUTES LATER...','DO NOT TOUCH THE TABLE',None),(9.0,12,135,28,'YOU TOUCHED THE TABLE','REWIND. START AGAIN.',None)])
def sound(m):
    m.music('local4',0,20,.1,2.2); m.put(thud(120,.15,18),1.4,1.2); m.put(click(),1.42,1.4); b=2.2+1.0; r=random.Random(2); t=b
    while t<b+7.8: q=r.random()<.5; f=1200 if q else 2400; d=1/1200*(1 if q else 1)*6; m.put(edge(np.sign(np.sin(PI2*f*tt(.012)))*.5,.001,.001),t,.1); t+=.012
    m.put(thud(70,.5,7),2.2+8.8,1.3); m.put(edge(tone([330,262],.6),.02,.2),2.2+9.1,.35)
ENDY[0]=222
main('cassette',[Shot(2.2,outside,l1),Shot(11.2,inside,l2)],sound,ws=.55)
