from px import *
from snd import tone,nz,tt,PI2,edge,click,thud,bell,key,ex
CO='#d9dde3'; HO='#3f7fa6'; IN='#1d2c40'
def coin(): cyl(0,.09,-.2,.24,.09,mat('#d6d9de',.3,0,.6),rot=(90,0,0),bev=.02) if 0 else None
def quarter(r=.24):
    cyl(0,0,-.045,r,.09,mat('#cfd3d9',.35,0,.45),rot=(90,0,0),bev=.015); cyl(0,-.047,-.005,r*.78,.012,mat('#aab0ba',.4,0,.4),rot=(90,0,0)); text('25',0,-.062,0,r*1.0,mat('#f7f8fa',.3))
def outside():
    box(0,2.2,-6,14,.2,16,mat('#6d4a86',.9,bump=2),0); [box(x,2.05,-6,.06,.1,16,'#553a6b',0) for x in(-3,-1,1,3)]
    box(0,.55,-3.2,3.5,1.1,6.2,mat(HO,.35),.18); box(0,-.02,-2.95,3.1,.08,5.7,mat('#4f93bd',.35),.1)
    box(.35,-.1,1.9,1.5,.12,.62,mat('#c7ced8',.3,0,.5),.06); box(.35,-.18,2.12,.62,.06,.12,'#0c1018',.03); text('5  10  25',.35,-.18,2.4,.2,'#22303f')
    grp(); box(.45,-.12,-.5,1.75,.1,1.95,mat('#c7ced8',.3,0,.5),.06)
    for j,row in enumerate(('123','456','789','*0#')):
        for i,c in enumerate(row): grp(); box(-.05+i*.5,-.24,1.0-j*.46,.36,.14,.34,mat('#eef1f4',.35),.05); text(c,-.05+i*.5,-.33,1.17-j*.46,.24,'#22303f')
    grp(); box(-1.15,-.1,-.4,.62,.2,2.6,mat('#2a3340',.5),.08)
    with rig(-1.15,-.42,.9): limb([(0,0,-1.05),(0,-.06,0),(0,0,1.05)],.17,mat('#161b24',.35)); [cyl(0,-.02,z-.12,.3,.26,mat('#161b24',.35),rot=(75,0,0),bev=.06) for z in(-1.05,1.08)]
    tube([(-1.15,-.3,-.4),(-1.2,-.5,-1.6),(-.6,-.5,-2.3),(-.2,-.2,-1.9)],.07,mat('#b9c0ca',.3,0,.6))
    grp(); box(.45,-.1,-2.1,1.3,.1,.85,mat('#c7ced8',.3,0,.5),.05); box(.45,-.16,-1.98,.95,.06,.55,'#10151f',.05)
    text('COIN RETURN',.45,-.17,-1.36,.15,'#22303f')
    grp()
    with rig(.35,-.75,2.18) as h:
        with rig(0,0,0) as q: quarter(.27)
        with at(m=Matrix.Translation((.62,-.35,-1.32))@Euler((math.radians(-14),math.radians(-26),math.radians(6))).to_matrix().to_4x4()@Matrix.Scale(1.18,4)): hand(curl=(.32,.5,.62,.75),thumb=.62)
    area(-3,-7,6,4,560,'#fff1d6',(0,0,0)); area(4,-6,1,3,190,'#9fc4ff',(0,0,0)); 
    def upd(t):
        a=ease(seg(t,0,1.1)); b=ease(seg(t,1.35,1.9)); cam((.9,-13,2.6),(.35,0,.95-.0*t),6.6-.5*ease(t/2.2)); h.set(.9*(1-a),-.9*(1-a),-.9*(1-a)); q.set(0,.72*b,0); q.show(b<.98)
        h.set(.9*(1-a)+.5*ease(seg(t,1.9,2.4)),-.9*(1-a)-.5*ease(seg(t,1.9,2.4)),-.9*(1-a)-1.0*ease(seg(t,1.9,2.4)))
    return upd
# path of the coin inside, in x,z with times
def path(P):
    def f(t):
        for (t0,x0,z0,_),(t1,x1,z1,m) in zip(P,P[1:]):
            if t<=t1:
                u=seg(t,t0,t1); v=u*u if m=='fall' else u**1.35 if m=='roll' else ease(u); return x0+(x1-x0)*v,z0+(z1-z0)*v
        return P[-1][1],P[-1][2]
    return f
PA=[(0,-1.0,3.3,''),(.45,-1.0,2.02,'fall'),(2.3,.98,1.42,'roll'),(2.6,1.05,.62,'fall'),(4.0,-.15,.12,'roll'),(4.35,-.02,-.62,'fall')]
def inside(second):
    def build():
        box(0,.75,-6,16,.1,16,mat('#3a2752',.95),0); box(0,.55,-3.5,3.9,.2,7.6,mat('#4a6691',.8),.02)
        h=hatch(HO); w=lambda x,z,ww,hh,ry=0:box(x,.05,z,ww,.9,hh,h,.02,(0,ry,0)); grp()
        w(-1.95,-3.4,.34,7.5); w(1.95,-3.4,.34,7.5); w(.45,3.35,2.75,.55); w(-1.63,3.35,.4,.55); w(-1.55,2.2,.42,1.2); w(-.55,2.35,.3,1.05)
        s=hatch('#9aa5b5',.75,13); grp(); box(-.12,.05,1.17,2.0,.9,.16,s,.02,(0,17,0)); grp(); box(.28,.05,-.02,1.62,.9,.16,s,.02,(0,-22,0)); box(1.58,.05,.2,.3,.9,2.2,h,.02); grp()
        # magnet
        with at(.05,-.1,2.05): box(-.24,0,0,.2,.5,.55,mat('#d8392f',.4),.03); box(.24,0,0,.2,.5,.55,mat('#3a62d8',.4),.03); box(0,0,.42,.68,.5,.2,mat('#e8ebf0',.4),.03); text('N',-.24,-.27,.2,.22,'#fff'); text('S',.24,-.27,.2,.22,'#fff')
        grp()
        # switch with lamp
        with rig(-.95,-.05,.32) as sw: box(.42,0,0,.98,.4,.09,mat('#ffc83a',.4),.02)
        box(-1.25,.0,.12,.5,.6,.5,mat('#2b3a52',.5),.04); lampm=mat('#4dffa0',.3,.4); sph(-1.25,-.36,.42,.1,lampm); grp()
        # wire leaving
        tube([(-1.45,-.1,.35),(-1.72,-.35,.6),(-2.3,-.45,.9),(-3.6,-.45,1.0)],.06,mat('#e9d9a8',.5)); pulses=[]
        for i in range(5):
            with rig(0,0,0) as p: sph(0,0,0,.13,mat('#6dffb4',.3,5))
            pulses.append(p)
        # trap and lower chutes
        grp(); box(-1.0,.05,-1.62,1.5,.9,.16,s,.02,(0,-24,0)) if 0 else None
        box(0,.05,-2.95,.18,.9,1.75,h,.02); grp()
        with rig(0,0,-1.0) as tr: box(0,.05,-.06,1.15,.86,.12,mat('#ffc83a',.45),.02); cyl(0,-.42,-.0,.12,.14,mat('#8a93a3',.3,0,.5),rot=(90,0,0))
        grp(); box(.75,.05,-2.62,1.15,.9,.16,s,.02,(0,30,0)); box(1.0,-.2,-3.35,1.4,.5,.12,mat('#c7ced8',.3,0,.5),.02)
        rnd=random.Random(4); grp()
        for i in range(16):
            with at(-1.6+rnd.random()*1.2,-.1+rnd.random()*.3,-3.2+.07*(i//3),rnd.random()*90): cyl(0,0,0,.23,.07,mat(['#cfd3d9','#cf8a4a','#cfd3d9'][i%3],.35,0,.45),bev=.012)
        grp()
        with rig(0,-.12,0) as c: quarter(.25)
        area(-3,-7,5,4,520,'#fff1d6',(0,0,0)); area(4,-6,-1,3,240,'#a9c8ff',(0,0,-1)); area(0,-5,-3,2,60,'#ffd9a0',(0,0,-2.5))
        f=path(PA)
        def upd(t):
            x,z=f(t); fell=0; tilt=0
            if not second:
                cam((1.1,-16,1.0),(0,0,-.05),7.6-.25*ease(t/8))
                if t>7.0: tilt=-38*ease(seg(t,7.0,7.25))
                if t>7.1: u=seg(t,7.1,7.75); x=-.02-1.05*u**.8; z=-.62-2.05*u*u
            else:
                cam((1.1,-16,1.0),(0,0,-.05),7.35); x,z=-.02,-.62
                if t>1.1: tilt=38*ease(seg(t,1.1,1.35))
                if t>1.2: u=seg(t,1.2,1.65); x=-.02+.62*u; z=-.62-1.45*u*u
                if t>1.65: u=seg(t,1.65,2.0); x=.6+.62*u**1.3; z=-2.07-.36*u**1.3
                if t>2.0: u=seg(t,2.0,2.25); x=1.22+.2*u; z=-2.43-.61*u*u
            hold=(4.35 if not second else 0)<=t<(7.1 if not second else 1.2)
            c.set(x,0,z,ry=(x+1)*(230)); tr.set(ry=tilt)
            on=3.55<t<3.95 and not second; sw.set(ry=14 if on else 0)
            for i,p in enumerate(pulses):
                u=(t-(4.75+i*.12 if not second else 99))/1.1; vis=0<=u<=1; p.show(vis)
                if vis:
                    a=Vector((-1.45,-.18,.35)).lerp(Vector((-2.35,-.5,.9)),min(1,u*1.6)); p.set(*a)
            upd.pts={'coin':(x,-.2,z),'mag':(.05,-.35,2.5),'box':(-1.0,-.4,-2.6),'ret':(1.2,-.4,-3.1),'sw':(-1.25,-.4,.42),'tr':(0,-.4,-1.0)}
        return upd
    return build
def l1(d,t,p): title(d,['HOW A','PAYPHONE','WORKS'],56,{1:YE})
def l2(d,t,p):
    pass
    if .9<t<3.1: tag(d,196,40,'MAGNET','SLOWS IT DOWN',p['mag'],seg(t,.9,1.4))
    if 3.3<t<4.7: tag(d,84,128,'IT PUSHES A SWITCH','SIZE = 25 CENTS',p['sw'],seg(t,3.3,3.8))
    if 4.75<t<6.6: tag(d,112,40,'5 BEEPS DOWN THE LINE','"25 CENTS PAID"',p['sw'],seg(t,4.75,5.2))
    if 5.7<t<7.0: tag(d,196,374,'TRAPDOOR','COIN WAITS HERE',p['tr'],seg(t,5.7,6.2))
    if t>7.0: tag(d,135,40,'SOMEONE PICKED UP','THE PHONE KEEPS IT',None,seg(t,7.0,7.4))
def l3(d,t,p): tag(d,135,40,'NOBODY PICKED UP','YOU GET IT BACK',None,seg(t,.1,.6))
def sound(m):
    clink=lambda f=3200:tone([f,f*1.51,f*2.27],.22,22); roll=lambda d:edge(nz(d,1500,5200)*(.6+.4*np.sin(PI2*26*tt(d))),.05,.05)
    m.music('sotano1',0,12,.16)
    m.put(edge(nz(m.T,60,300),.3,.3),0,.05); m.put(clink(2600),1.75,.5); b=2.5
    m.put(clink(3000),b+.45,.7); m.put(roll(1.8),b+.5,.13); m.put(clink(2500),b+2.6,.7); m.put(roll(1.35),b+2.65,.13); m.put(click(),b+3.6,.8); m.put(clink(2100),b+4.35,.8); m.put(thud(120,.2,16),b+4.35,.7)
    for i in range(5): m.put(tone([1700,2200],.045),b+4.75+i*.105,.55,-.4)
    m.put(edge(tone([440,480],1.0),.02,.02),b+5.8,.12); m.put(click(),b+7.0,1.); m.put(thud(150,.2,14),b+7.05,.8); [m.put(clink(2300+300*i),b+7.72+i*.07,.6) for i in range(3)]
    b=2.5+8.7-.05; m.put(edge(tone([440,480],.8),.02,.02),b+.1,.12); m.put(click(),b+1.1,1.); m.put(clink(2800),b+1.65,.7); m.put(roll(.5),b+1.7,.12); m.put(clink(2400),b+2.3,.8); m.put(clink(2900),b+2.42,.4)
main('payphone',[Shot(2.5,outside,l1),Shot(8.7,inside(0),l2),Shot(4.4,inside(1),l3)],sound)
