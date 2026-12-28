from toon import *
def horse():
    w=mat('#b9793f',.6,bump=3); d=mat('#8a5530',.6,bump=3)
    box(0,0,1.15,2.5,1.3,1.35,w,.12); [box(0,0,1.35+i*.38,2.54,1.34,.05,d,.01) for i in range(3)]; [box(x,y,.35,.32,.32,.95,d,.04) for x in(-.95,.95) for y in(-.4,.4)]; box(0,0,.28,2.9,1.5,.16,d,.04); grp(); [cyl(x,y,.22,.3,.16,mat('#6a4228',.6),rot=(90,0,0)) for x in(-1.05,1.05) for y in(-.85,.85)]; grp()
    box(-1.35,0,2.2,.62,.7,1.4,w,.1,(0,-24,0)); box(-1.95,0,3.15,1.15,.72,.66,w,.12,(0,-8,0)); [cyl(-1.5,e*.2,3.75,.11,.34,d,.02) for e in(-1,1)]; [box(-1.12+.09*i,0,2.3+i*-.0+.0,.12,.3,.1,d,.02) for i in range(0)]; limb([(-1.0,0,3.5),(-.85,0,2.9),(-.75,0,2.4)],.14,mat('#5a3420',.8)); limb([(1.25,0,2.2),(1.6,0,1.9),(1.65,0,1.2)],.12,mat('#5a3420',.8)); grp()
    for q in(0,1): box(0 if q else 0,0,1.12,.3 if q else 2.62,1.42 if q else .3,1.45,mat('#e0364a',.5),.03)
    grp(); [sph(e*.3,-.1,2.72,.26,mat('#e0364a',.5),(1.2,.6,.8)) for e in(-1,1)]; grp()
def virus(k=1,c='#b04de0'):
    sph(0,0,.62,.5,mat(c,.45)); 
    for a in range(0,360,45): x,z=math.cos(math.radians(a)),math.sin(math.radians(a)); limb([(x*.45,.05,.62+z*.45),(x*.68,.05,.62+z*.68)],.05,mat(c,.45)); sph(x*.72,.05,.62+z*.72,.1,mat(c,.45))
    grp(); return Face(0,-.46,.66,.62)
def build():
    basement('#3f5a86','#5a6a7a'); warm(1.1)
    # the wall of fire bricks with a gate on the right half
    for r in range(9):
        for c in range(6): 
            x=1.55+c*.78+(r%2)*.39
            if r<6 and x<3.2: continue
            box(x,.9,r*.62,.74,.9,.58,mat('#c8452f' if (r*3+c)%4 else '#e0653a',.7),.04)
    grp()
    with rig(1.3,.55,0) as gate: box(.72,0,0,1.55,.24,3.65,mat('#3a4256',.4,0,.3),.04); [box(.2+i*.35,-.15,.1,.08,.06,3.4,mat('#6a7690',.4,0,.4),.02) for i in range(4)]
    grp()
    with rig(1.9,-.75,0) as gd: sph(0,0,.72,.6,mat('#ff7a2a',.5,.35),(.95,.8,1.1)); [cyl(x,0,1.15,.24,h_,mat('#ffb02e',.5,.7),.01) for x,h_ in((-.28,.6),(0,.95),(.28,.6))]; sph(0,-.32,.55,.36,mat('#ffd24a',.5,.4),(1,.5,1)); grp(); gf=Face(0,-.5,.78,.72)
    grp()
    with rig(-1.3,-.4,0) as H:
        with at(m=Matrix.Diagonal((-.88,.88,.88,1))): horse(); box(0,-.71,1.2,.8,.04,.95,'#120c08',.0)
    with rig(-1.3,-.4,0) as H2: box(0,-.68,1.02,.86,.06,.92,mat('#9a6236',.6),.03); [box(0,-.72,1.2+i*.42,.8,.03,.07,'#6a4228',.01) for i in(0,1)]
    grp(); box(5.9,.6,0,3.6,2.0,.16,'#33405a',.05); C,cf=c_crt(6.15,.5,.16,k=.95); grp(); V=[]
    for i,c in enumerate(('#b04de0','#4dc46a','#e0b030','#e04d8a','#4d8ae0')):
        with rig(4.0,-1.0,0) as v: 
            with at(0,0,0,0,.72): f=virus(c=c)
        V.append((v,f)); grp()
    warm(.9,5)
    def upd(t):
        roll=-2.3*(1-ease(seg(t,0,1.6))); go=4.7*ease(seg(t,5.3,7.6)); x=roll+go; bob=.03*math.sin(t*20)*(0<t<1.6 or 5.3<t<7.6); H.set(x,0,bob); H2.set(x,0,bob); H2.show(t<8.4)
        op=ease(seg(t,4.7,5.3)); gate.set(0,0,3.6*op); 
        out=t>5.0
        gd.set(-.0,-.7*ease(seg(t,4.9,5.4)),hop(t,3,.08) if 3.2<t<4.7 else 0); 
        if t<1.7: gf.set((-1,0),'flat',0,blinks(t))
        elif t<3.2: gf.set((-.8,.3),'mad',.6 if int(t*8)%2 and t<2.6 else 0)
        elif t<4.9: gf.set((-.8,.3),'smile',.5 if int(t*8)%2 else .1)
        else: gf.set((1,.2) if t<8.4 else (0,0),'smile',0,blinks(t))
        cf.set((-1,0) if t<8.4 else (0,0),'smile' if t<8.4 else 'fear',0 if t<8.6 else .8,blinks(t) and t<8.4,1 if t<8.6 else 1.15)
        for i,(v,f) in enumerate(V):
            u=seg(t,8.4+i*.22,9.0+i*.22); v.show(u>0); a=(.2+i*.62)*u; b=-.7*u-(i%2)*.5*u; v.set(a-.6,b-.3*u,1.6*4*u*(1-u)*.6+(hop(t+i*.17,3,.18) if u>=1 else 0),k=.3+.7*u); f.set((0,0),'smug' if i%2 else 'mad',.5 if int(t*7+i)%2 else 0)
        if t<7.4: cam((1.1,-19,4.4),(.25,0,2.6),9.0)
        else: u=ease(seg(t,7.4,8.3)); cam((1.1+4.6*u,-19,4.2),(.25+4.65*u,0,2.6-.2*u),9.0-.2*u)
        upd.pts={'g':(1.9,-.9,2.3),'h':(-.3+x,-.5,3.6)}
    return upd
def lab(d,t,p):
    if t<1.7: title(d,['HOW A TROJAN','GETS IN'],40,{0:YE})
    elif t<3.1: bubble(d,186,102,['HALT! WHAT','ARE YOU?'],(p['g'][0],150),u=(t-1.75)/.6)
    elif t<4.8: bubble(d,96,40,['A FREE','SCREENSAVER :)'],(p['h'][0],96),u=(t-3.1)/.7)
    elif t<5.9: bubble(d,186,102,['OH! COME IN.'],(p['g'][0],150) ,u=(t-4.8)/.4)
    elif t>8.9: tag(d,135,40,'NOBODY BREAKS IN','YOU OPEN THE DOOR',None,seg(t,8.9,9.5))
def sound(m):
    m.music('local1',0,6,.18); m.put(edge(nz(1.5,80,500)*(.6+.4*np.sin(PI2*9*tt(1.5))),.1,.1),0,.4); blip(m,1.8,7,190,.45,2,pan=.3); blip(m,3.15,8,360,.4,3,pan=-.3); blip(m,4.85,5,190,.45,4,pan=.3)
    m.put(edge(nz(.6,200,2200)*(np.sin(PI2*18*tt(.6))>0),.02,.05),4.7,.35); m.put(edge(nz(2.2,80,500)*(.6+.4*np.sin(PI2*9*tt(2.2))),.1,.1),5.3,.4); m.put(thud(70,.5,8),8.35,1.1)
    for i in range(5): m.put(edge(np.sin(PI2*np.cumsum(np.linspace(300+i*60,900+i*80,len(tt(.18))))/44100),.01,.03),8.4+i*.22,.45); m.put(thud(110,.2,16),9.0+i*.22,.7)
    m.put(tone([110,165,220],.9,3),9.0,.5)
ENDY[0]=96
main('trojan',[Shot(12.2,build,lab)],sound,ws=.55)
