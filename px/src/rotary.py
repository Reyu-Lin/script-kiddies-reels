from how import *
from play import door
HOLES=[(math.radians(62+30*i)) for i in range(10)]   # 1 at the upper right, then anticlockwise to 0
def dial(k=1):
    m=mat('#e8e2d2',.35); 
    for r in(.62,1.62): tube([(r*math.cos(a),0,r*math.sin(a)) for a in[i*6.283/40 for i in range(40)]],.09,m,cyclic=True)
    cyl(0,.03,-.05,.6,.1,mat('#f7f3ea',.5),rot=(90,0,0))
    for i in range(11): q=HOLES[0]+math.radians(30*i-15); box(1.1*math.cos(q),0,1.1*math.sin(q)-.05,.95,.07,.1,m,.02,(0,-math.degrees(q),0))
def outside():
    basement('#5a7a5a','#7a4d38'); warm(1.1); box(0,-.2,.6,9,3,.16,mat('#8a5a38',.5,bump=3),.04); grp(); r=mat('#1b1f2a',.25); cyl(0,.2,.76,2.25,3.0,r,1.5,.15); sph(0,.0,2.3,.1,r); grp()
    limb([(-1.75,.2,4.4),(0,.2,4.75),(1.75,.2,4.4)],.3,r); [sph(e*1.85,.1,4.15,.56,r,(1,.9,.8)) for e in(-1,1)]; [box(e*.95,.3,3.6,.3,.5,.6,r,.05) for e in(-1,1)]; grp(); cyl(0,-1.72,1.0+.15,1.75,.12,mat('#c9ced4',.3,0,.3),rot=(82,0,0)) if 0 else None
    with at(m=Matrix.Translation((0,-2.02,2.2))@Euler((math.radians(-14),0,0)).to_matrix().to_4x4()@Matrix.Scale(.84,4)):
        cyl(0,.2,-.1,1.75,.2,mat('#2a2f3d',.4),rot=(90,0,0)); grp()
        [text(str((i+1)%10),1.1*math.cos(q),.08,1.1*math.sin(q),.42,mat('#f7f3ea',.5)) for i,q in enumerate(HOLES)]; grp()
        with rig() as D: dial()
        grp(); limb([(1.2,-.12,-1.2),(1.62,-.12,-1.62)],.06,mat('#c9ced4',.25,0,.7))
    grp()
    with rig(0,-2.35,2.2) as h:
        with at(m=Matrix.Translation((.36,-.3,-1.5))@Euler((math.radians(-16),math.radians(-8),0)).to_matrix().to_4x4()@Matrix.Scale(1.05,4)): hand(curl=(.1,.85,.95,1),thumb=.75)
    def upd(t):
        cam((1.0,-16,4.4),(0,0,2.5),6.6-.4*ease(t/2.4)); g=0
        k=5; a0=HOLES[k]; pull=ease(seg(t,.35,1.25)); back=seg(t,1.35,2.35); ang=(math.degrees(a0)+47)*(pull if t<1.35 else 1-back) if 0 else 0
        tot=math.degrees(a0)+38; ang=tot*(pull if t<1.35 else 1-back); D.set(ry=ang); q=a0-math.radians(ang if t<1.35 else tot); h.set(.93*math.cos(q),0,.9*math.sin(q)+(0 if t<1.3 else -1.6*ease(seg(t,1.3,1.7))))
    return upd
def inside():
    cut('#3f5a4a',8.8,4.7,'#b8b29a')
    # governor + pulse wheel driven by the return spring
    with rig(0,0,1.6) as W: 
        cyl(0,.1,-.1,1.25,.2,mat('#d8a94a',.35,.05,.4),rot=(90,0,0),n=48); [box(1.32*math.cos(a),.1,1.32*math.sin(a)-.12,.24,.2,.24,mat('#d8a94a',.35,.05,.4),.03,(0,-math.degrees(a),0)) for a in[i*6.283/10 for i in range(10)]]; grp(); cyl(0,-.05,-.05,.3,.1,mat('#8a6a2a',.4,0,.4),rot=(90,0,0))
    grp(); tube([(.32*math.cos(a)*(1+a*.07),-.12,1.6+.32*math.sin(a)*(1+a*.07)) for a in[i*.5 for i in range(28)]],.035,mat('#e4e8ee',.25,0,.7)); grp()
    with rig(1.45,-.1,.35) as ct: box(0,0,-.5,.16,.3,1.0,mat('#e4e8ee',.25,0,.6),.03); sph(0,0,.5,.13,mat('#ff8a4a',.4,.6))
    box(1.75,-.1,-.6,.2,.3,1.1,mat('#e4e8ee',.25,0,.6),.03); sph(1.62,-.1,.25,.12,mat('#ff8a4a',.4,.6)); grp(); tube([(1.7,-.1,-.6),(1.6,-.3,-1.2),(.4,-.3,-1.5),(0,-.3,-2.0),(0,-.3,-3.4)],.07,mat('#e9d9a8',.5)); grp()
    P=[]
    for i in range(10):
        with rig(-1.75+i*.39,-.3,-2.7) as q: box(0,0,0,.28,.12,.8,mat('#6dffb4',.4,1.6),.04)
        P.append(q); grp()
    warm(1.05)
    SP=.42
    def upd(t):
        cam((.9,-17,1.4),(0,0,0),8.6-.2*ease(t/8)); fast=t>5.2; n=min(6,(t-.9)/SP) if t>.9 else 0
        if fast: n=((t-5.2)*10)%10 if t<6.2 else 10
        W.set(ry=n*36); f=n%1; hit=f>.72 and (0<n<6 or fast); ct.set(ry=-9 if hit else 7)
        k=int(n+.28) if not fast else int(n)
        for i,q in enumerate(P): q.show(i<k)
        upd.pts={'w':(-.9,-.2,2.3),'c':(1.5,-.3,.8),'p':(-.9,-.4,-2.0)}; upd.k=k
    return upd
def l1(d,t,p): title(d,['HOW GRANDMA','DIALED A 6'],34,{1:YE})
def l2(d,t,p): L(d,t,p,[(.2,1.7,96,34,'THE SPRING PULLS BACK','ONE TOOTH PER NUMBER','w'),(1.8,3.5,150,34,'EACH TOOTH','CUTS THE LINE ONCE','c'),(3.6,5.1,135,34,'6 CUTS','= NUMBER 6',None),(5.25,7.0,135,34,'0 MEANS 10 CUTS','NOBODY LIKED ZEROS',None),(7.1,9.5,135,34,'NO SCREEN. NO BATTERY.','STILL WORKS.',None)])
def sound(m):
    m.music('sotano3',0,40,.13); [m.put(click(),.4+i*.075,.6) for i in range(12)]; r=lambda d:edge(nz(d,700,3600)*(.5+.5*np.sin(PI2*36*tt(d))),.01,.03); m.put(r(1.0),1.35,.35); b=2.4
    for i in range(6): m.put(click(),b+.9+(i+.72)*.42,1.2); m.put(thud(210,.1,30),b+.9+(i+.72)*.42,.8); m.put(tone([620],.05,30),b+.9+(i+.72)*.42,.3)
    m.put(r(1.0),b+5.2,.3); [m.put(click(),b+5.2+i*.1,1.) for i in range(10)]; m.put(bell(),b+7.1,.5); m.put(bell(),b+7.5,.4)
if __name__=='__main__': main('rotary',[Shot(2.4,outside,l1),Shot(9.4,inside,l2)],sound,ws=.55)
