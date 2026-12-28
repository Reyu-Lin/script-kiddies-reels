from how import *
def outside():
    basement('#7a8a5a','#7a4d38'); warm(1.1); box(0,-.6,0,12,5,.9,mat('#8a5a38',.5,bump=3),.05); grp()
    box(0,-.4,.9,4.0,2.4,1.1,mat('#d9cfb8',.5),.16); box(-1.35,-1.62,1.15,1.0,.06,.6,mat('#3a3f4b',.4),.03); [box(.35+i*.38,-1.62,1.55-j*.3,.26,.08,.2,mat('#f1ece0',.4),.04) for i in range(3) for j in range(3)]; box(.4,.1,1.98,2.4,.5,.1,'#22262f',.03); grp()
    with rig(.4,.1,2.0) as P: box(0,0,0,2.0,.06,2.3,mat('#f7f3ea',.6),.02); [box(-.1,-.05,.5+i*.3,1.4,.01,.08,'#5a6070',0) for i in range(5)]; sph(.0,-.05,2.0,.001,mat('#fff'))
    grp()
    with rig(-1.35,-.3,2.02) as H: cyl(-.0,-.7,.1,.28,.2,mat('#d9cfb8',.5),.24); cyl(0,.7,.1,.28,.2,mat('#d9cfb8',.5),.24); box(0,0,.28,.4,1.9,.24,mat('#d9cfb8',.5),.1)
    def upd(t): cam((1.4,-15,6.4),(0,0,2.6),6.6-.4*ease(t/2.2)); P.set(0,0,-1.5*ease(seg(t,.7,2.2)))
    return upd
PIC=["..XXXXX..",".X.....X.","X.X...X.X","X.......X","X.X...X.X","X..XXX..X",".X.....X.","..XXXXX.."]
def inside():
    cut('#3a4a5a',8.8,4.7,'#d9cfb8'); q=.21; LZ=.95
    with rig(0,-.3,0) as S:
        box(0,0,0,2.5,.06,2.15,mat('#f7f3ea',.7),.01)
        for j,r in enumerate(PIC):
            for i,ch in enumerate(r):
                if ch=='X': box(-4*q+i*q,-.05,1.75-j*q,q,.02,q,'#22262f',0)
    grp(); box(0,.1,LZ-.35,3.6,.9,.5,mat('#22262f',.4),.08)
    with rig(0,-.5,LZ) as li: box(0,0,-.04,2.9,.08,.08,mat('#fff6b0',.3,7),.02)
    grp(); box(0,-.6,-1.05,3.6,.7,1.05,mat('#1b2030',.4),.06); sph(1.3,-1.0,-.5,.14,mat('#5dff8a',.4,4)); W_=[]
    for i in range(26):
        with rig(-2.05+i*.165,-.6,-1.38) as w: sph(0,0,0,.085,mat('#ffcf3a',.4,2))
        W_.append(w)
    grp(); box(0,.0,-2.15,3.6,.9,.5,mat('#22262f',.4),.08); grp(); OUT=[]
    with rig(0,.1,-1.95) as O: box(0,0,-1,2.5,.05,1,mat('#f3e8c8',.7),0)
    for j,r in enumerate(PIC):
        with rig(0,.05,0) as o: [box(-4*q+i*q,0,0,q,.02,q,'#22262f',0) for i,ch in enumerate(r) if ch=='X']
        OUT.append(o)
    warm(1.05); area(0,-9,-3,6,260,'#fff0d8',(0,0,-3)); T0,T1=.6,9.4
    def upd(t):
        cam((.7,-17,1.0),(0,0,0),8.8); u=seg(t,T0,T1)*8; row=7-min(7,int(u)); fr=u-int(u) if u<8 else 1
        S.set(0,0,LZ-1.75-q/2+(7.5-u)*q); s_=PIC[row]
        for i,w in enumerate(W_): p=(i/26-t*1.1)*9%9; h=s_[int(p)%9]=='X' and 0<u<8; w.set(0,0,(.2 if h else .07)*math.sin(i*(2.2 if h else 1.1)-t*22) if 0<u<8 else 0)
        O.set(sz=.25+u*q+.12*(u>=8))
        for j,o in enumerate(OUT): k=7-j; o.show(u>k+.1); o.set(0,0,-2.2-(u-k)*q)
        upd.pts={'l':(-1.3,-.9,LZ),'c':(1.3,-1.0,-.4),'w':(0,-.7,-1.38),'o':(0,-.2,-2.6)}
    return upd
def l1(d,t,p): title(d,['HOW A FAX','SENDS A FACE'],22,{1:YE})
def l2(d,t,p): L(d,t,p,[(.3,2.4,105,28,'A LIGHT READS','ONE LINE AT A TIME','l'),(2.6,4.8,140,28,'BLACK OR WHITE?','THAT IS ALL IT ASKS','c'),(5.0,7.0,135,28,'EVERY ANSWER','BECOMES A NOISE','w'),(7.2,9.3,135,28,'THE OTHER FAX LISTENS','AND DRAWS IT AGAIN','o'),(9.5,12,135,28,'1 MINUTE. 1 PAGE.','YOUR DOCTOR STILL USES IT',None)])
def sound(m):
    m.music('oficina4',0,40,.1); m.put(edge(nz(1.5,150,1500),.05,.1),.7,.2); b=2.2; m.put(edge(tone([1100],.5,0),.01,.02),b,.18); r=random.Random(3); t=b+.6
    while t<b+9.4: f=r.choice((1200,1650,1850,2100,2400)); m.put(edge(np.sin(PI2*f*tt(.045))*.5+nz(.045,1200,2800)*.5,.004,.004),t,.17); t+=.045
    for i in range(8): m.put(edge(nz(.12,120,900),.01,.03),b+.6+i*1.1,.35)
    m.put(tone([1320,1760],.5,5),b+9.5,.3)
ENDY[0]=232
main('fax',[Shot(2.2,outside,l1),Shot(11.4,inside,l2)],sound,ws=.55)
