from toon import *
G={'P':'11110 10001 10001 11110 10000 10000 10000'}
SK_=['0011111100','0111111110','1111111111','1100110011','1100110011','1111001111','0111111110','0010110100','0010110100']
def paperdots(rows,x0,z0,s,m,r=.07): return [(x0+j*s,z0-i*s,c) for i,l in enumerate(rows) for j,c in enumerate(l) if c=='1']
def outside():
    basement('#b5734a','#6a4030'); warm(1.05); box(0,-.2,.6,9,3.0,.16,mat('#6a4a38',.5,bump=3),.04); grp()
    box(0,.2,.76,4.3,2.0,1.35,mat('#d9cfb8',.5),.14); box(0,-.35,1.95,3.6,1.0,.3,mat('#3a3f4b',.4),.06); box(0,-.85,1.05,3.7,.1,.7,mat('#c9bfa4',.5),.03); [box(1.0+i*.32,-.93,1.45,.2,.06,.12,mat(c,.4,2),.02) for i,c in enumerate(('#5dff8a','#ffc83a','#ff5a4a'))]; grp()
    with rig(0,.15,2.1) as pp: box(0,.0,-1.2,3.0,.04,5.0,'#f7f3ea',.01); [cyl(e*1.38,-.03,-1.0+i*.4,.06,.02,'#8a8270',rot=(90,0,0)) for e in(-1,1) for i in range(12)]; [box(0,-.03,-1.0+i*.8,2.5,.01,.38,'#cfe6d6',0) for i in range(6)]
    grp()
    with rig(0,-.42,2.05) as hd: box(0,0,0,.62,.6,.42,mat('#1b2030',.4),.05); box(0,-.05,.3,.4,.4,.2,mat('#ffc83a',.4),.03)
    def upd(t): cam((1.4,-15,5.0),(0,0,2.75),6.8-.4*ease(t/2.4)); n=int(t*2.4); pp.set(0,0,n*.26-1.2); hd.set(1.25*math.sin((t*2.4%1)*math.pi*(1)-1.57) if n%2==0 else -1.25*math.sin((t*2.4%1)*math.pi-1.57)); 
    return upd
def side():
    "cross-section: coil, pin, ribbon, paper, roller"
    box(0,2,-7,16,.2,16,mat('#5a4680',.95),0); h=hatch('#8a93a8'); box(-1.3,.4,-3.0,1.7,1.2,6.0,mat('#26304a',.6),.05); grp()
    pins=[]
    for i in range(9):
        z=2.35-i*.58; [cyl(-1.75+j*.16,0,z-.0,.22,.13,mat('#ff9a4a',.4,.25),rot=(0,90,0),n=20) for j in range(5)]; grp()
        with rig(0,-.02,z) as p: cyl(-.75,0,-.85,.055,1.75,mat('#e4e8ee',.25,0,.6),rot=(0,90,0),n=16); cyl(-1.95,0,-.06,.17,.12,mat('#e4e8ee',.25,0,.6),rot=(0,90,0),n=16)
        pins.append(p); grp()
    box(.42,0,-3.0,.1,1.0,6.0,mat('#d8392f',.7),.02); grp(); box(.82,0,-3.6,.08,1.2,7.4,'#f7f3ea',.0); grp(); cyl(2.35,.6,-1.5,1.45,1.4,mat('#3d4658',.6),rot=(90,0,0),n=64); cyl(2.35,-.12,-.5,.5,.1,mat('#8a93a8',.4,0,.4),rot=(90,0,0)); grp(); dots=[]
    for i in range(9):
        with rig(.77,-.45,2.35-i*.58) as q: box(0,0,-.13,.1,.4,.26,'#1a1420',.04)
        dots.append(q)
    warm(1.0); hits=[(0.9,(4,)),(1.7,(2,6)),(2.4,(1,4,7)),(2.9,(0,3,5,8)),(3.3,(0,1,2,3,4,5,6,7,8))]
    def upd(t):
        cam((.5,-17,1.0),(.05,0,-.05),6.8); act=[]
        for a,s in hits:
            if a<=t<a+.26: act=s
        for i,p in enumerate(pins): p.set(.58 if i in act else 0,0,0); dots[i].show(any(t>=a and i in s for a,s in hits))
        upd.pts={'coil':(-1.4,-.4,2.0),'rib':(.42,-.6,1.9),'pap':(.82,-.7,1.6)}
    return upd
def front():
    "the head sweeps and leaves dots: a skull"
     box(0,.3,-6,4.7,.1,14,'#f7f3ea',0); [cyl(e*2.12,.22,-3+i*.6,.1,.04,'#b9ae93',rot=(90,0,0)) for e in(-1,1) for i in range(14)]; grp(); D=[]
    for x,z,c in paperdots(SK_,-1.53,3.0,.34,None):
        with rig(x,.2,z) as q: cyl(0,0,-.03,.155,.05,mat('#1a1420',.6),rot=(90,0,0),n=16)
        D.append((x,z,q))
    grp()
    with rig(0,-.35,1.6) as hd:
        box(0,0,-1.75,.62,.7,3.5,mat('#26304a',.4),.08); grp(); box(0,-.1,-1.4,.36,.7,2.8,mat('#ffc83a',.4),.05); [cyl(-.0,-.48,1.32-i*.34-.06,.09,.06,mat('#e4e8ee',.25,0,.6),rot=(90,0,0),n=16) for i in range(9)]
    warm(1.15)
    def upd(t):
        cam((.7,-17,2.0),(0,0,1.1),8.0-.3*ease(t/5)); x=-2.9+5.6*seg(t,.3,3.3); off=ease(seg(t,3.4,3.9)); hd.set(x+3.4*off if t<3.4 else 2.7+3*off,0,0)
        for dx,z,q in D: q.show(x>=dx)
    return upd
def l1(d,t,p): title(d,['HOW THE LOUDEST','PRINTER WORKED'],44,{0:YE})
def l2(d,t,p):
    if .3<t<1.7: tag(d,84,40,'9 MAGNETS','EACH FIRES A PIN',p['coil'],seg(t,.3,.7))
    if 1.75<t<3.3: tag(d,150,40,'INK RIBBON','PIN HITS IT',p['rib'],seg(t,1.75,2.1))
    if t>=3.35: tag(d,170,40,'ON THE PAPER','A COLUMN OF DOTS',p['pap'],seg(t,3.35,3.8))
def l3(d,t,p):
    if .3<t<3.4: tag(d,135,36,'COLUMN BY COLUMN','HUNDREDS OF HITS A SECOND',None,seg(t,.3,.8))
    if t>3.6: tag(d,135,36,'YOUR HOMEWORK','IS READY',None,seg(t,3.6,4.0))
def sound(m):
    m.music('sotano2',0,40,.12)
    def zip_(d): x=tt(d); s=np.sin(PI2*340*x)*.4+np.sign(np.sin(PI2*510*x))*.22+.55*nz(d,900,5200)*(np.sin(PI2*85*x)>0); return edge(s,.01,.03)
    for i in range(6): m.put(zip_(.33),.02+i/2.4,.34,-.3+.6*(i%2)); m.put(thud(120,.08,30),.36+i/2.4,.6)
    b=2.4
    for a,n in((.9,1),(1.7,2),(2.4,3),(2.9,4),(3.3,9)): m.put(click(),b+a,1.1); m.put(thud(180,.1,30),b+a,.5+.08*n); m.put(tone([2400],.05,40),b+a,.25)
    b+=4.8; [m.put(zip_(.09),b+.45+i*.3,.4) for i in range(10)]; m.put(zip_(2.6)*.3,b+.6,.5); m.put(tone([1568],.3,6),b+3.6,.4)
main('dotmatrix',[Shot(2.4,outside,l1),Shot(4.8,side,l2),Shot(6.0,front,l3)],sound,ws=.55)
