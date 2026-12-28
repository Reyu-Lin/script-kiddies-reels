from how import *
def outside():
    basement('#6a5a8a','#7a4d38'); warm(1.1); box(0,-1.2,.0,12,7,.6,mat('#2f6b9a',.8,bump=20),.1); grp()
    with rig(0,-.6,.6) as M_:
        sph(0,.3,.55,1.35,mat('#d9cfb8',.4),(1,1.35,.72)); grp(); [sph(e*.52,-.72,1.12,.58,mat('#efe7d4',.35),(1,1.25,.55),rot=(32,0,0)) for e in(-1,1)]; grp(); tube([(0,1.9,.7),(.3,2.6,1.6),(1.6,2.8,1.8),(2.8,2.4,2.8)],.08,mat('#b9ae93',.5)); grp()
        with at(m=Matrix.Translation((.15,-1.0,.55))@Euler((math.radians(-34),0,math.radians(4))).to_matrix().to_4x4()@Matrix.Scale(1.5,4)@Matrix.Translation((0,-.62,-.55))): hand(curl=(.22,.2,.24,.35),thumb=.35)
    def upd(t): cam((1.6,-14,8.5),(0,-.2,1.2),6.6-.4*ease(t/2.2)); M_.set(1.0*math.sin(t*4.2),.35*math.sin(t*8.4),0)
    return upd
def inside():
    cut('#3a4a6a',8.8,4.7,'#d9cfb8'); 
    with rig(0,-.2,-.35) as B: sph(0,0,0,1.25,mat('#5a6070',.5)); [sph(1.18*math.cos(a)*math.cos(b),-1.18*abs(math.cos(b)*math.sin(a))-.0,1.18*math.sin(b),.12,mat('#aab2c4',.5),(1,1,1)) for a in(.4,1.1,1.9,2.6) for b in(-.7,0,.7)]
    grp()
    # vertical roller on the right (left/right), horizontal roller on top (up/down), each with a slotted wheel
    with rig(1.45,-.2,-.35) as rx: cyl(0,0,-.9,.17,2.6,mat('#c9ced4',.3,0,.5)); 
    with rig(1.45,-.2,1.75) as wx: cyl(0,0,0,.62,.08,mat('#ffcf3a',.4)); [box(.44*math.cos(a),.44*math.sin(a),.02,.2,.1,.1,'#17181d',0,(0,0,math.degrees(a))) for a in[i*6.283/10 for i in range(10)]]
    grp()
    with rig(0,-.2,1.05) as rz: cyl(0,0,-1.3,.17,2.6,mat('#c9ced4',.3,0,.5),rot=(0,90,0)) if 0 else box(0,0,-.16,2.6,.32,.32,mat('#c9ced4',.3,0,.5),.12)
    with rig(-1.55,-.2,1.05) as wz: cyl(0,0,-.04,.62,.08,mat('#ff6a8a',.4),rot=(0,90,0)); [box(0,.44*math.cos(a),.44*math.sin(a)-.05,.1,.2,.1,'#17181d',0,(math.degrees(a),0,0)) for a in[i*6.283/10 for i in range(10)]]
    grp(); LT=[]
    for x,z,c in((1.45,2.35,'#ff3a4a'),(1.45,1.2,'#22262f')):
        pass
    with rig() as l1: box(1.95,-.5,2.05,.3,.3,.3,mat('#ff3a4a',.4,3),.03)
    grp(); box(0,.2,2.75,2.2,.7,.9,mat('#1b2030',.4),.06); [box(-.95+i*.27,.2,2.58,.1,.4,.2,mat('#c9ced4',.3,0,.6),.01) for i in range(8)]; tube([(0,.2,3.6),(0,.2,4.6)],.1,mat('#b9ae93')); grp()
    # tiny screen showing the arrow
    box(0,-.3,-3.9,3.4,.4,1.75,mat('#d9cfb8',.5),.08); box(0,-.52,-3.75,3.1,.04,1.45,mat('#8fe8c0',.3,.6),.03); grp()
    with rig(0,-.6,-3.05) as ar: 
        with at(k=.8): box(0,0,-.22,.1,.03,.5,'#17130f',.01,(0,-24,0)); cyl(-.1,0,-.05,.2,.34,mat('#17130f'),.01,n=3,rot=(0,-30,0))
    warm(1.05)
    def mv(t):
        if t<2.2: return 0,0
        if t<4.6: return .95*math.sin((t-2.2)*2.6),0
        if t<7.0: return 0,.38*math.sin((t-4.6)*2.6)
        a=(t-7.0)*2.8; return .95*math.sin(a),.36*math.sin(2*a)
    def upd(t):
        cam((.8,-17,1.2),(0,0,.0),8.8); x,z=mv(t); B.set(0,0,0,ry=x*70,rx=z*160,rz=x*40); rx.set(rz=-x*320); wx.set(rz=-x*320); rz.set(rx=z*640); wz.set(rx=z*640); ar.set(x*1.2,0,z*1.1); l1.show(int(abs(x*18))%2==0)
        upd.pts={'b':(-.5,-1.3,-.2),'x':(1.45,-.6,1.5),'z':(-1.3,-.6,1.3),'d':(-.9,-1.2,-1.1)}
    return upd
def l1_(d,t,p): title(d,['WHY YOUR MOUSE','HAD A BALL'],28,{1:YE})
def l2(d,t,p): L(d,t,p,[(.2,2.1,96,30,'A RUBBER BALL','ROLLS ON THE DESK','b'),(2.3,4.5,140,30,'ROLLER 1','LEFT AND RIGHT','x'),(4.7,6.9,110,30,'ROLLER 2','UP AND DOWN','z'),(7.1,8.6,135,30,'BOTH TOGETHER','= YOUR ARROW',None),(8.7,11,135,30,'ONCE A MONTH YOU CLEANED','THE GREY STUFF. YUCK.','d')])
def sound(m):
    m.music('sotano3',0,60,.13); r=lambda d,k=1:edge(nz(d,150,1400)*(.5+.5*np.sin(PI2*9*tt(d)))*k,.05,.05); m.put(r(2.1),.05,.3); b=2.2; m.put(r(2.4),b+2.2,.25); m.put(r(2.4),b+4.6,.25); m.put(r(3.6),b+7.0,.25)
    for i in range(38): m.put(click(),b+2.25+i*.19,.35)
    m.put(click(),b+8.0,1); m.put(click(),b+8.14,1); m.put(tone([330,262],.4,4),b+9.0,.3)
main('mouseball',[Shot(2.2,outside,l1_),Shot(10.4,inside,l2)],sound,ws=.55)
