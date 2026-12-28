from how import *
def outside():
    basement('#4a6a7a','#7a4d38'); warm(1.1); box(0,-1,.0,12,8,.8,mat('#8a5a38',.5,bump=3),.04); grp()
    with at(0,-.8,.8,0,1): box(0,0,0,6,3.2,.5,mat('#d9cfb8',.5),.12,(6,0,0))
    K=None
    for j in range(3):
        for i in range(5):
            x=-2.0+i*1.0-j*.22; y=-1.7+j*.95
            if (i,j)==(2,1):
                with rig(x,y,1.42) as K: cyl(0,0,0,.62,.42,mat('#e0364a',.4),.46,.05,rot=(0,0,45),n=4); text('D',0,-.02,.45,.42,mat('#fff',.5),rot=(0,0,0))
            else: cyl(x,y,1.32+j*.1,.62,.42,mat('#f1ead9',.45),.46,.05,rot=(0,0,45),n=4); text('ZXCVBASDFGQWERT'[j*5+i],x,y-.02,1.32+j*.1+.45,.42,mat('#5a5140',.5),rot=(0,0,0))
            grp()
    with rig(.4,-1.85,2.2) as h:
        with at(m=Matrix.Translation((.45,-1.35,-.05))@Euler((math.radians(-58),0,math.radians(12))).to_matrix().to_4x4()@Matrix.Scale(1.25,4)): hand(curl=(.25,.9,.95,1),thumb=.8)
    def upd(t): cam((1.2,-10,12),(.1,-.7,1.2),6.4-.4*ease(t/2.2)); p=max(0,1-abs(t-1.35)/.16); q=ease(seg(t,.4,1.2)); h.set(.6*(1-q),-.8*(1-q),.75*(1-q)+.1-.28*p); K.set(0,0,-.2*p)
    return upd
def inside():
    cut('#4a4a6a',8.8,4.7,'#d9cfb8'); 
    with rig(0,-.2,1.9) as KP: cyl(0,0,0,1.75,1.15,mat('#e0364a',.4),1.25,.08,rot=(0,0,45),n=4); grp(); box(0,0,-1.55,.62,.6,1.6,mat('#f1ece0',.4),.05); box(0,0,-2.35,.24,.3,.9,mat('#f1ece0',.4),.03); grp(); f=Face(0,-1.2,.55,.9)
    grp()
    with rig(0,-.1,-1.55) as SP: tube([(.62*math.cos(a),.35*math.sin(a),a/50.2) for a in[j*6.283/10 for j in range(81)]],.06,mat('#e4e8ee',.25,0,.7))
    grp(); [box(e*1.05,.1,-1.6,.35,.8,2.2,mat('#22262f',.4),.05) for e in(-1,1)]; grp(); box(0,.1,-2.0,3.6,.9,.22,mat('#2f6b58',.5),.04); grp()
    with rig(0,-.3,-1.76) as c1: box(0,0,0,.5,.4,.08,mat('#ffcf3a',.3,.1,.5),.02)
    box(-.75,-.2,-1.78,.7,.4,.1,mat('#ffcf3a',.3,.1,.5),.02); box(.75,-.2,-1.78,.7,.4,.1,mat('#ffcf3a',.3,.1,.5),.02); grp()
    box(1.2,-.1,-3.7,1.5,.6,.9,mat('#1b2030',.4),.06); tube([(1.6,-.2,-1.7),(1.9,-.3,-2.4),(1.4,-.3,-2.8)],.06,mat('#ffcf3a',.4,.1)); grp(); S=[]
    for i in range(7):
        with rig() as b: sph(0,-.45,0,.12,mat('#6dffb4',.4,4))
        S.append(b)
    box(-1.05,-.2,-3.95,2.1,.4,1.5,mat('#d9cfb8',.5),.08); box(-1.05,-.42,-3.82,1.85,.04,1.24,mat('#8fe8c0',.3,.6),.03); warm(1.05)
    PR=[2.0,4.4,6.6,6.95,7.3,7.65,8.0]
    def upd(t):
        cam((.8,-17,1.4),(0,0,0),8.8); d=0
        for a in PR: w=.35 if a<6 else .12; d=max(d,ease(seg(t,a-w,a))*(1-ease(seg(t,a+.1,a+.1+w))))
        if 4.4<t<5.4: d=1
        KP.set(0,0,-.62*d); f.set((0,0),'fear' if d>.5 else 'smile',.7*d,blinks(t)); SP.set(sz=max(.2,1-.37*d)); c1.set(0,0,.55*(1-d) if d<1 else 0); on=d>.93
        for i,b in enumerate(S):
            u=((t*1.5+i/7)%1); b.show(on); L_=[Vector(q) for q in((-1.0,0,-1.65),(1.6,0,-1.65),(1.9,0,-2.4),(1.4,0,-3.0))]; j=min(2,int(u*3)); b.set(*L_[j].lerp(L_[j+1],u*3-j))
        upd.pts={'k':(-1.0,-1.2,2.4),'s':(-.6,-.5,-1.0),'c':(0,-.5,-1.65),'t':(-1.05,-.5,-3.2)}; upd.n=sum(t>=a for a in PR)
    return upd
def l1(d,t,p): title(d,['WHAT HAPPENS WHEN','YOU PRESS "D"'],28,{1:YE})
def l2(d,t,p):
    n=sum(t>=a for a in(2.0,4.4,6.6,6.95,7.3,7.65,8.0)); x,y=p['t']; txt(d,(x,y),'D'*n if n<8 else '',F16,(24,18,30),None)
    L(d,t,p,[(.2,1.9,100,28,'A SPRING','HOLDS THE KEY UP','s'),(2.1,4.1,150,28,'DOWN: TWO METALS TOUCH','THE CHIP HEARS "D"','c'),(4.4,6.2,135,28,'KEEP IT DOWN','DDDDDDDDDDDD',None),(6.5,8.4,135,28,'50 MILLION PRESSES','BEFORE IT DIES',None),(8.5,11,135,28,'YOUR BOSS','WANTS A REPORT TODAY',None)])
def sound(m):
    m.music('sotano4',0,50,.12); m.put(key(),1.35,1.3); m.put(thud(150,.1,25),1.36,1); b=2.2
    for a in(2.0,4.4,6.6,6.95,7.3,7.65,8.0): m.put(click(),b+a,1.3); m.put(thud(170,.1,24),b+a+.02,.9); m.put(tone([1320],.08,18),b+a+.04,.3); m.put(key(),b+a+.22,.7)
main('keyb',[Shot(2.2,outside,l1),Shot(10.4,inside,l2)],sound,ws=.55)
