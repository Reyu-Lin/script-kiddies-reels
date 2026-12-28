from px import *
from snd import tone,nz,tt,PI2,edge,click,thud,ex,key
# 3.5" floppy: hand pushes it into a beige drive; then the cutaway.
BE='#d9cfb8'
def disk(c='#2f6bff',open_=False,label='SCHOOL WORK'):
    "a 3.5 inch disk, 2 wide, lying in the xz plane facing -y"
    box(0,0,-1,2,.12,2,mat(c,.4),.05); grp(); box(0,-.07,-.85,1.5,.02,1.05,'#f7f3ea',.02)
    [box(0,-.085,-.3-i*.25,1.2,.004,.03,'#9aa6c0',0) for i in range(3)]; text(label,0,-.09,.02,.2,'#b8322c'); grp()
    box(.1,-.075,.35,1.1,.03,.62,mat('#c9ced4',.3,0,.5),.02); box(.3,-.1,.42,.22,.02,.45,'#1d2230',.01); grp()
def outside():
    box(0,3,-6,14,.2,16,mat('#2f6d62',.9,bump=2),0); box(0,2,-4.2,14,4,1.2,mat('#8a5a38',.5,bump=2),.03); grp()
    box(0,1.3,-3,4.2,2.4,6.6,mat(BE,.55),.16); box(0,.08,-2.8,3.7,.1,5.9,mat('#e6ddc8',.5),.08); grp()
    box(0,-.02,.35,3,.1,1.35,mat('#cfc4a8',.5),.05); grp(); box(0,-.09,.95,2.3,.05,.16,'#15120e',.02); box(1.05,-.1,.5,.34,.12,.18,mat('#efe7d4',.4),.03); lampm=box(-1.05,-.09,.52,.2,.05,.1,mat('#3b5a35',.4),.02)
    grp(); [box(0,-.03,-.35-i*.35,2.8,.04,.12,'#b3a98f',.02) for i in range(5)]; text('TURBO',-.95,-.03,-2.2,.2,'#5a5140'); box(.9,-.05,-2.35,.5,.1,.3,mat('#5dff8a',.4,1.5),.04)
    with rig(0,-1.6,1.03) as h:
        with at(m=Euler((math.radians(76),0,0)).to_matrix().to_4x4()): disk()
        with at(m=Matrix.Translation((1.25,-1.35,-.95))@Euler((math.radians(-52),math.radians(-24),math.radians(24))).to_matrix().to_4x4()@Matrix.Scale(1.35,4)): hand(curl=(.25,.35,.45,.6),thumb=.5)
    area(-4,-7,7,4,700,'#fff1d6',(0,0,0)); area(5,-5,2,3,240,'#9fc4ff',(0,0,0))
    def upd(t):
        a=ease(seg(t,0,.9)); b=ease(seg(t,1.0,1.75)); cam((2.2,-13,5.2),(.05,-.4,.35),7.2-.4*ease(t/2.2)); h.set(.5*(1-a),-1.6*(1-a)+2.0*b,.1*(1-a),-46*(1-ease(seg(t,.35,1.0))),0,0)
    return upd
def inside():
    # cutaway from above: jacket window, spinning disk, head on a rail
    box(0,2,-7,16,.2,16,mat('#2a2440',.95),0); box(0,1.0,-3.6,5.2,.3,8.4,mat('#4a4438',.8),.05); grp()
    h=hatch('#d0c5a6'); [box(s*2.35,.4,-3.6,.4,1.3,8.4,h,.02) for s in(-1,1)]; box(0,.4,3.9,5.1,1.3,.5,h,.02); grp()
    with rig(0,0,.6) as D:
        jk=mat('#2f6bff',.45)
        box(-1.42,.1,-1.55,.36,.3,3.1,jk,.03); box(1.42,.1,-1.55,.36,.3,3.1,jk,.03); box(0,.1,-1.75,3.2,.3,.36,jk,.03); box(-1.0,.1,1.2,.7,.3,.36,jk,.03); box(1.0,.1,1.2,.7,.3,.36,jk,.03); grp()
        with rig(0,.05,-.1) as pl:
            cyl(0,.06,-.03,1.28,.06,mat('#3a2a22',.3,0,.2),rot=(90,0,0),n=64)
            for r in(.62,.8,.98,1.16): tube([(r*math.cos(a),-.03,r*math.sin(a)) for a in [i*6.283/24 for i in range(24)]],.012,'#6b4f40',cyclic=True)
            grp(); cyl(0,-.02,-.05,.42,.1,mat('#d6dadf',.25,0,.6),rot=(90,0,0)); box(0,-.1,-.09,.18,.05,.18,'#1a1712',.01); box(.27,-.1,-.05,.1,.05,.14,'#1a1712',.01); grp()
            for i in range(6): a=i*1.047; box(.95*math.cos(a),-.045,.95*math.sin(a)-.06,.12,.03,.12,mat('#6dffb4' if i%2 else '#ffc83a',.4,2),.01)
        grp()
        with rig(0,-.12,0) as sh: box(0,0,.95,1.5,.06,.78,mat('#c9ced4',.3,0,.5),.03); box(-.35,-.04,1.02,.36,.04,.62,'#2a3350',.01)
    grp()
    # head carriage on a screw rail
    cyl(-.55,-.25,2.0,.05,1.7,mat('#9aa3b2',.3,0,.5)); cyl(.55,-.25,2.0,.05,1.7,mat('#9aa3b2',.3,0,.5)); box(0,-.1,3.5,1.7,.5,.4,mat('#3a4a66',.5),.05); grp()
    with rig(0,-.35,0) as hd:
        box(0,0,2.1,1.4,.3,.34,mat('#ffc83a',.4),.04); box(0,0,1.15,.24,.22,1.0,mat('#ffc83a',.4),.04); grp(); box(0,-.02,.98,.34,.3,.24,mat('#ff5a4a',.4,.6),.04)
    grp()
    # cable carrying bits up right
    pts=[(1.0,-.35,2.6),(1.5,-.6,2.2),(1.75,-.6,.5),(1.75,-.6,-2.2),(.9,-.6,-3.0)]; tube(pts,.06,mat('#e9d9a8',.5)); bits=[]
    for i in range(9):
        with rig() as b: box(0,-.12,-.13,.24,.1,.26,mat('#6dffb4' if i%3 else '#ffc83a',.4,2.5),.03)
        bits.append(b)
    grp(); box(0,-.3,-3.55,2.0,.7,1.0,mat('#1d2438',.5),.06); [box(-.85+i*.24,-.3,-3.75,.1,.5,.2,mat('#c9ced4',.3,0,.6),.01) for i in range(8)]
    area(-4,-8,6,4,800,'#fff1d6',(0,0,0)); area(5,-6,0,3,260,'#a9c8ff',(0,0,-1))
    def upd(t):
        cam((.9,-17,1.4),(0,0,.1),8.3-.3*ease(t/9)); d=ease(seg(t,.0,.7)); D.set(0,0,-2.6*(1-d)); o=ease(seg(t,1.0,1.45)); sh.set(-1.0*o,0,0)
        sp=max(0,t-1.9); pl.set(ry=min(sp,1)*sp*300); k=ease(seg(t,3.4,4.0)); wig=0
        for a,b in((4.9,-.22),(5.7,-.42),(6.5,-.1),(7.3,-.33)): wig=wig+(b-wig)*ease(seg(t,a,a+.18))
        hd.set(0,0,.72*(1-k)+wig+.1)
        for i,b in enumerate(bits):
            u=((t-6.0)/2.6-i/9); on=t>6.0 and u>=0; b.show(on)
            if on:
                u=u%1; L=[Vector(p) for p in pts]; j=min(3,int(u*4)); b.set(*L[j].lerp(L[j+1],u*4-j))
        upd.pts={'sh':(-.7-1.0*o*0,-.2,1.95),'disk':(.7,-.1,-.2),'head':(0,-.6,1.7+wig),'chip':(0,-.7,-3.0),'rail':(.55,-.35,2.9)}
    return upd
def l1(d,t,p): title(d,['HOW A','FLOPPY DISK','WORKS'],50,{1:YE})
def l2(d,t,p):
    if .9<t<2.0: tag(d,96,40,'METAL DOOR','SLIDES OPEN',p['sh'],seg(t,.9,1.3))
    if 2.1<t<3.5: tag(d,150,300,'THE DISK INSIDE','300 SPINS A MINUTE',p['disk'],seg(t,2.1,2.6))
    if 3.6<t<5.6: tag(d,96,40,'THE HEAD','TOUCHES THE DISK',p['head'],seg(t,3.6,4.1))
    if 5.7<t<7.6: tag(d,150,40,'EVERY JUMP = ONE TRACK','80 TRACKS PER SIDE',p['head'],seg(t,5.7,6.2))
    if t>7.7: tag(d,135,40,'ALL THIS NOISE FOR','1.44 MB',None,seg(t,7.7,8.2))
def sound(m):
    b=2.4; m.music('sotano2',0,20,.14); m.put(edge(nz(m.T,60,260),.3,.3),0,.05)
    m.put(edge(nz(.6,900,4200),.05,.1),1.05,.22); m.put(thud(110,.25,14),1.72,1.); m.put(click(),1.74,1.1)
    m.put(edge(nz(.35,2500,7000),.02,.05),b+1.0,.3); m.put(click(),b+1.42,.8)
    d=m.T-b-1.9; n=len(tt(d)); m.put(edge(nz(d,120,900)*(.7+.3*np.sin(PI2*5*tt(d))),.5,.3),b+1.9,.12); m.put(edge(tone([100,200],d),.5,.3),b+1.9,.05)
    m.put(thud(180,.15,20),b+3.95,.9); m.put(click(),b+3.98,.8)
    r=random.Random(2)
    for a in(4.9,5.7,6.5,7.3,8.1,8.6,9.4,9.8):
        for j in range(r.choice([3,4,6])): m.put(thud(150+30*(j%2),.05,55)+.6*np.resize(click(),len(tt(.05)))*0,b+a+j*.035,.9); m.put(click(),b+a+j*.035,.55)
main('floppy',[Shot(2.4,outside,l1),Shot(10.4,inside,l2)],sound)
