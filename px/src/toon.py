# shared helpers for the character films: faces on objects, the basement, speech bubbles
from px import *
from snd import tone,nz,tt,PI2,edge,click,thud,ex,key,bell,modem,load
INK='#17130f'
class Face:
    "eyes, brows and mouth on a front (-y) surface; set(look, mood, open_, blink)"
    def __init__(s,x,y,z,k=1,skin=None,gap=.34,cheek='#ff8f8f'):
        s.k=k
        with rig(x,y,z,0,k) as s.r:
            s.eye=[]
            for e in(-1,1):
                with rig(e*gap,0,0) as w: sph(0,0,0,.2,mat('#ffffff',.35),(1,.35,1.12))
                grp()
                with rig(e*gap,-.07,0) as p: sph(0,0,0,.105,mat(INK,.25),(1,.3,1.1)); sph(-.035,-.03,.045,.03,mat('#fff',.3,1),(1,.4,1))
                grp()
                with rig(e*gap,-.09,.3) as b: limb([(-.17,0,0),(.17,0,0)],.035,mat(INK,.6))
                grp()
                with rig(e*gap,-.085,0) as l: limb([(-.17,0,0),(.17,0,0)],.03,mat(INK,.6))
                s.eye.append((e,w,p,b,l)); grp()
            with rig(0,-.05,-.36) as s.flat: limb([(-.13,0,0),(.13,0,0)],.032,mat(INK,.6))
            with rig(0,-.05,-.36) as s.smile: tube([(-.16,0,.05),(0,0,-.05),(.16,0,.05)],.034,mat(INK,.6))
            with rig(0,-.05,-.4) as s.sad: tube([(-.15,0,-.05),(0,0,.05),(.15,0,-.05)],.034,mat(INK,.6))
            with rig(0,-.04,-.4) as s.o: sph(0,0,0,.15,mat('#5a1620',.6),(1,.25,1)); sph(0,-.02,-.07,.08,mat('#e8606a',.6),(1,.25,.6))
            if cheek: [sph(e*(gap+.2),.0,-.24,.09,mat(cheek,.8),(1.2,.2,.7)) for e in(-1,1)]
    def set(s,look=(0,0),mood='flat',o=0,blink=False,wide=1):
        brow={'flat':(0,0),'smile':(.03,0),'mad':(-.06,18),'sad':(.02,-16),'fear':(.1,-14),'smug':(-.03,8)}[mood]
        for e,w,p,b,l in s.eye:
            w.show(not blink); p.show(not blink); l.show(blink); w.set(k=wide); p.set(look[0]*.09,0,look[1]*.09,k=.75 if mood=='fear' else 1); b.set(0,0,brow[0],ry=-e*brow[1])
        m=mood if o<=0 else 'o'; s.o.show(o>0); s.o.set(sz=max(.15,o),sx=1.1-.25*o)
        s.flat.show(m=='flat'); s.smile.show(m in('smile','smug')); s.sad.show(m in('sad','fear','mad'))
def blinks(t,seed=0): return ((t+seed*.7)%2.7)<.1
def hop(t,f=2,h=.12): return abs(math.sin(math.pi*f*t))*h
def boing(t,a=.18,f=3,d=5): return 1+a*math.exp(-d*t)*math.cos(2*math.pi*f*t) if t>0 else 1
def shake(t,a=.04,s=0): r=random.Random(int(t*FPS)*7+s); return (r.uniform(-a,a),0,r.uniform(-a,a))
def bubble(d,x,y,lines,to=None,f=None,c=(250,246,235),ink=(24,18,30),u=1):
    "comic bubble centred on x with its top at y"
    f=f or V16; n=sum(map(len,lines)); k=int(n*min(1,max(0,u))+.999); w=max(d.textlength(l,font=f) for l in lines)+14; h=len(lines)*14+9; x0=round(max(5,min(W-6-w,x-w/2))); x1=x0+w; y1=y+h
    if to:
        bx=max(x0+10,min(x1-10,to[0])); up=to[1]<y; b=y if up else y1; T_=[(bx-6,b),(bx+6,b),to]; d.polygon(T_,fill=c,outline=ink)
    d.rectangle((x0+2,y-1,x1-2,y1+1),fill=ink); d.rectangle((x0-1,y+2,x1+1,y1-2),fill=ink); d.rectangle((x0+2,y,x1-2,y1),fill=c); d.rectangle((x0,y+2,x1,y1-2),fill=c)
    if to: d.polygon([(bx-5,b+(2 if up else -2)),(bx+5,b+(2 if up else -2)),(to[0],to[1]+(2 if up else -2))],fill=c)
    for i,l in enumerate(lines): q=l[:max(0,k)]; k-=len(l); d.text((round(x0+(w-d.textlength(l,font=f))/2)+1,y+3+i*14),q,font=f,fill=ink)
def blip(m,t,n,f=300,g=.35,seed=1,dt=.055,pan=0):
    "babble for a speaking character: one short vowel-like tone per syllable"
    r=random.Random(seed)
    for i in range(n):
        q=f*r.choice([1,1.12,.9,1.25,.84]); d=dt*1.1; x=tt(d); s=(np.sin(PI2*q*x)+.5*np.sin(PI2*q*2*x)+.25*np.sin(PI2*q*3*x)); m.put(edge(s*.5,.006,.02),t+i*dt*1.35,g,pan,.1)
def siren(d): x=tt(d); return edge(np.sin(PI2*np.cumsum(np.where((x*1.6)%1<.5,650,870))/44100)+.3*np.sin(PI2*np.cumsum(np.where((x*1.6)%1<.5,1300,1740))/44100),.05,.1)/1.3
def basement(wall='#5b4a78',floor='#5a4032',y=2.2,wood=True):
    box(8,y,-1,60,.2,16,mat(wall,.9,bump=2),0); box(8,0,-1.1,60,12,1.1,mat(floor,.7,bump=3),0); box(8,y-.14,0,60,.1,.3,'#3a2a22',.01)
    if wood: [box(i*1.7,y-.12,.3,.05,.04,15,mat('#4d3e68',.9),0) for i in range(-7,20)]
def warm(k=1,x=0): area(x-4,-6,8,4,1500*k,'#ffe2b8',(x,0,1.5)); area(x+5,-6,4,3,560*k,'#8fb4ff',(x,0,1.5))
# ---- cast: every maker returns (rig, face); feet at z=0, front is -y
def feet(w,c=INK,l=.28,y=0):
    for e in(-1,1): cyl(e*w,y,.08,.07,l,mat(c,.6)); sph(e*w,y-.08,.08,.15,mat(c,.5),(1,1.4,.7))
def arm(x,z,c=INK,s=1,up=False):
    limb([(x,0,z),(x+s*.32,-.1,z+(.18 if up else -.16)),(x+s*.42,-.18,z+(.55 if up else -.42))],.065,mat(c,.6)); sph(x+s*.42,-.18,z+(.62 if up else -.47),.12,mat('#f7f3ea',.6))
def c_floppy(x,y,z=0,r=0,k=1,c='#2f6bff',arms=True):
    with rig(x,y,z,r,k) as R:
        feet(.4); grp(); box(0,0,.32,1.9,.26,1.9,mat(c,.4),.07); grp(); box(0,-.14,.42,1.5,.04,1.12,'#f7f3ea',.03); grp(); box(.08,-.15,1.66,1.05,.05,.54,mat('#c9ced4',.3,0,.5),.02); box(.3,-.18,1.73,.2,.03,.4,'#1d2230',.01); grp()
        if arms: arm(-.95,1.1,s=-1); arm(.95,1.1)
        grp(); f=Face(0,-.18,1.05,.95)
    return R,f
def c_mouse(x,y,z=0,r=0,k=1,c='#d9cfb8'):
    with rig(x,y,z,r,k) as R:
        sph(0,.25,.62,.72,mat(c,.45),(1,1.25,.86)); grp(); sph(-.3,-.3,1.02,.3,mat('#efe7d4',.4),(1,1.1,.5),rot=(35,0,0)); grp(); sph(.3,-.3,1.02,.3,mat('#efe7d4',.4),(1,1.1,.5),rot=(35,0,0)); grp()
        [sph(e*.35,-.35,.08,.16,mat(INK,.5),(1,1.5,.6)) for e in(-1,1)]; tube([(0,1.0,.7),(-.15,1.35,1.15),(-.5,1.5,.9),(-.75,1.5,.1)],.05,mat('#b9ae93',.5)); grp(); f=Face(0,-.62,.62,.72)
    return R,f
def c_modem(x,y,z=0,r=0,k=1,c='#2b2f3b'):
    with rig(x,y,z,r,k) as R:
        feet(.7); grp(); box(0,.2,.3,2.5,1.2,.95,mat(c,.45),.1); grp(); leds=[]
        for i in range(6):
            with rig(-.62+i*.25,-.42,1.12) as l: box(0,0,0,.14,.04,.07,mat('#ff4d3a',.4,5),.01)
            leds.append(l)
        grp(); box(0,.2,1.25,2.2,.9,.05,mat('#3a4152',.5),.02); grp(); f=Face(0,-.42,.78,.62,gap=.4)
    R.leds=leds; return R,f
def c_crt(x,y,z=0,r=0,k=1,scr='#8fe8c0',c='#d9cfb8'):
    with rig(x,y,z,r,k) as R:
        box(0,.1,0,1.4,1.1,.26,mat(c,.5),.08); grp(); box(0,.3,.24,2.6,1.7,2.2,mat(c,.5),.16); grp(); box(0,-.53,.55,2.1,.08,1.62,'#8f866f',.05); grp()
        with rig() as on: box(0,-.58,.66,1.86,.05,1.4,mat(scr,.3,.55),.05)
        with rig() as off: box(0,-.58,.66,1.86,.05,1.4,mat('#1d2824',.15),.05)
        grp(); box(.85,-.58,.36,.16,.05,.09,mat('#5dff8a',.4,3),.01); grp(); f=Face(0,-.64,1.42,1.0,cheek='#ff9a9a')
    R.on=on; R.off=off; off.show(False); return R,f
def c_server(x,y,z=0,r=0,k=1):
    with rig(x,y,z,r,k) as R:
        box(0,.4,.1,2.3,1.7,4.9,mat('#2a2f3d',.45),.1); box(0,.4,0,2.5,1.9,.16,'#161922',.03); grp()
        for i in range(4): box(0,-.47,.3+i*.5,1.95,.08,.42,mat('#3c4356',.45),.03)
        grp(); box(0,-.47,2.35,1.95,.08,1.75,mat('#4a5470',.45),.06); box(0,-.47,4.25,1.95,.08,.5,mat('#3c4356',.45),.03); grp(); leds=[]
        for i in range(4):
            for j in range(5):
                with rig(-.75+j*.24,-.53,.44+i*.5) as l: box(0,0,0,.13,.04,.13,mat(['#5dff8a','#ffc83a','#5dc8ff'][(i*2+j)%3],.4,4),.01)
                leds.append(l)
        with rig(.7,-.53,4.42) as pw: sph(0,0,0,.12,mat('#5dff8a',.4,5),(1,.4,1))
        grp(); f=Face(0,-.54,3.3,1.05)
    R.leds=leds; R.pw=pw; return R,f
def lights(R,t,on=True):
    for i,l in enumerate(R.leds): l.show(on and (int(t*6)*7+i*5)%4!=0)
    if hasattr(R,'pw'): R.pw.show(on)
def c_vac(x,y,z=0,r=0,k=1):
    with rig(x,y,z,r,k) as R:
        [cyl(e*.55,.2,.05,.3,.18,mat(INK,.6),rot=(0,90,0)) for e in(-1,1)]; sph(0,.2,.85,.85,mat('#e0483a',.35),(1.1,1.15,.86)); box(0,-.35,.35,1.5,.6,.22,mat('#f1ece0',.5),.08); grp()
        tube([(0,.6,1.5),(.1,.8,2.3),(-.7,.4,2.6),(-1.5,-.2,1.5),(-1.8,-.8,.3)],.13,mat('#3a4150',.6)); box(-1.9,-1.0,0,1.2,.45,.24,mat('#2a2f3d',.5),.06); grp(); f=Face(0,-.72,.98,.85)
    return R,f
def socket(x,y,z):
    box(x,y,z,1.5,.12,1.5,mat('#f1ece0',.5),.1); box(x,y-.07,z+.2,1.1,.05,1.1,mat('#ddd6c4',.5),.08); [cyl(x+e*.22,y-.12,z+.7,.07,.06,mat(INK,.6),rot=(90,0,0)) for e in(-1,1)]
def plug(c='#1d2230'): box(0,-.3,-.25,.55,.5,.5,mat(c,.45),.08); [cyl(e*.14,.08,-.09,.05,.34,mat('#d6dadf',.25,0,.7),rot=(90,0,0)) for e in(-1,1)]
# ---- people with joints
class Actor:
    """about 3.3 tall at k=1, feet at z=0, facing -y. set() poses everything each frame."""
    def __init__(s,x=0,y=0,z=0,r=0,k=1,top='#4a6fa5',leg='#2f3b52',skin='#f0c6a6',hair='#3a2518',style='short',glasses=None,shoe='#e9e4da',tie=None,apron=None,badge_=False,belly=1,hood=None,cap=None,legs=True,cheek='#e88f7d',letter=None):
        with rig(x,y,z,r,k) as s.root:
            s.legs=[]
            if legs:
                for e in(-1,1):
                    with rig(e*.23,0,.92) as l: limb([(0,0,0),(0,0,-.72)],.19,mat(leg,.8)); sph(0,-.1,-.8,.22,mat(shoe,.5),(.9,1.45,.6))
                    s.legs.append(l); grp()
            with rig(0,0,.9) as s.body:
                sph(0,0,.5,.58,mat(top,.8),(1*belly,.8*belly,1.22)); sph(0,0,.02,.46,mat(leg,.8),(1.02*belly,.86,.55)); grp()
                if tie: limb([(0,-.47,.92),(0,-.5,.35)],.075,mat(tie,.5)); grp()
                if apron: sph(0,-.05,.42,.58,mat(apron,.8),(.86,.8,1.1),lambda c:c.y>-.35 or c.z>.7,thick=.03); grp()
                if badge_: sph(.24,-.42,.75,.1,mat('#ffd23a',.3,.3,.3),(1,.4,1)); grp()
                if letter: text(letter,0,-.53,.55,.42,mat('#fff',.5)); grp()
                s.arm=[]
                for e in(-1,1):
                    with rig(e*.54,0,.92) as a:
                        limb([(0,0,0),(e*.05,0,-.42)],.155,mat(top,.8))
                        with rig(e*.05,0,-.42) as f: limb([(0,0,0),(0,0,-.36)],.14,mat(top,.8)); grp(); sph(0,0,-.5,.17,mat(skin,.6)); sph(-e*.12,-.05,-.44,.07,mat(skin,.6))
                    s.arm.append((e,a,f)); grp()
                with rig(0,-.02,1.12) as s.head:
                    cyl(0,0,-.1,.16,.25,mat(skin,.6)); grp()
                    with rig(0,0,.68) as hd:
                        sph(0,0,0,.66,mat(skin,.6),(1,.94,.97)); [sph(e*.65,.02,-.05,.13,mat(skin,.6),(.6,1,1.2)) for e in(-1,1)]; grp(); sph(0,-.66,-.1,.095,mat(skin,.6),(1,.9,.9)); grp()
                        q=.66/.265; H=mat(hood or hair,.8) if style=='hood' else mat(hair,.8); fr=lambda c:c.z<(.34 if c.y<-.25 else .34-1.2*(c.y+.25))
                        if style in('short','bun','long','tie'): sph(0,.02,.03,.668,H,(1.04,1.03,1.04),fr,thick=.07)
                        if style=='bun': sph(0,.2,.8,.3,H)
                        if style=='long': [limb([(e*.6,.1,.1),(e*.68,.05,-.4),(e*.6,0,-.85)],.17,H) for e in(-1,1)]
                        if style=='spike': sph(0,.02,.03,.668,H,(1.04,1.03,1.04),fr,thick=.05); [cyl(.62*math.sin(a),.05,.62*math.cos(a)-.05,.19,.5,H,.01,rot=(0,math.degrees(a),0),n=14) for a in(-.9,-.45,0,.45,.9)]
                        if style=='curly': [sph(.62*math.cos(a)*math.sin(b),.05+.62*math.sin(a)*math.sin(b),.05+.65*math.cos(b),.2,H) for b in(.12,.5,.9,1.3,1.65) for a in[i*6.283/max(3,int(11*math.sin(b))) for i in range(max(3,int(11*math.sin(b))))] if not(math.sin(a)<-.35 and b>.95)]
                        if style=='bald': [sph(e*.56,.2,0,.2,H,(.6,1.3,1)) for e in(-1,1)]
                        if style=='mohawk': [sph(0,.5*math.sin(a)*-1,.62*math.cos(a)+.12,.17,H,(.55,1,1.5)) for a in(-1.1,-.7,-.3,.1,.5)]
                        if style=='hood': sph(0,.08,0,.76,H,(1.02,1.05,1.05),lambda c:c.y<-.5 and c.z<.62,thick=.07); sph(0,.02,.03,.668,mat(hair,.8),(1.02,1,1.02),lambda c:c.z<.5,thick=.03)
                        grp()
                        if cap: sph(0,.02,.05,.68,mat(cap,.6),(1.05,1.05,1.0),lambda c:c.z<.38,thick=.07); sph(0,-.55,.3,.42,mat(INK,.4),(1.05,1,.13)); grp(); sph(0,-.66,.5,.1,mat('#ffd23a',.3,.3,.3),(1,.4,1)); grp()
                        if style=='mustache' or belly>1.05: [sph(e*.13,-.65,-.2,.13,mat(hair,.8),(1.3,.5,.6),rot=(0,e*20,0)) for e in(-1,1)]; grp()
                        s.face=Face(0,-.585,.06,.62,gap=.4,cheek=cheek)
                        if glasses:
                            for e in(-1,1): tube([(e*.25+.19*math.cos(a),-.7+.03*abs(math.cos(a)),.06+.19*math.sin(a)) for a in[i*6.283/12 for i in range(12)]],.03,mat(glasses,.4),cyclic=True)
                            tube([(-.07,-.72,.08),(.07,-.72,.08)],.028,mat(glasses,.4)); grp()
    def set(s,t=0,x=0,y=0,z=0,rz=0,look=(0,0),mood='flat',talk=False,L=(0,12,0),R=(0,12,0),head=(0,0,0),walk=0,lean=0,wide=1,sq=1,o=None,seed=0):
        "arms: (forward lift, outward lift, elbow bend) in degrees"
        s.root.set(x,y,z+(abs(math.sin(t*walk*math.pi))*.1 if walk else 0),rz=rz,sz=sq,sx=1/math.sqrt(sq)); br=math.sin(t*3.2+seed)*.012
        s.body.set(0,0,0,rx=lean,sz=1+br)
        for (e,a,f),(u,w,b) in zip(s.arm,(L,R)): a.set(rx=-u,ry=-e*w); f.set(rx=-b)
        for e,l in zip((-1,1),s.legs): l.set(rx=e*28*math.sin(t*walk*math.pi) if walk else 0)
        n=random.Random(int(t*8)+seed*31).choice([.15,.5,.9,.35,.7]) if talk else 0
        s.head.set(0,0,0,rx=head[0]-(4*math.sin(t*11+seed) if talk else 0),ry=head[1],rz=head[2]); s.face.set(look,mood,n if o is None else o,blinks(t,seed),wide)
def talkhands(t,s=0): a=math.sin(t*7+s); return (55+18*a,18,55-20*a)
BOSS=dict(top='#23262f',leg='#23262f',hair='#1b1512',skin='#c98d63',tie='#d8392f')
KID=dict(top='#4a86c8',hair='#3a2518',style='hood',hood='#4a86c8')
RED=dict(top='#8d55b8',hair='#e0652c',style='curly',skin='#e8b590',glasses='#1d1a16')
GRAN=dict(top='#d9a63b',leg='#6a4a78',hair='#d5d9e2',style='bun',skin='#f0c6a6',glasses='#a2553a',apron='#f1ece0')
COP=dict(top='#2b4a86',leg='#1d2a4a',hair='#4a3020',cap='#2b4a86',badge_=True,shoe='#1a1a22')
