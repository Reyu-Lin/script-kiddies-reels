from cz import *
reset(); OUT,RED,BLU,P,N=args(); D=2.3; W=5.6; Z2=3.0; ZT=5.75
wall=mat('#7a5a8c',.9,bump=4); fl=mat('#8c6444',.55,bump=4); con=mat('#c9a06a',.6,bump=5)
box(0,D+.05,0,W,.1,ZT,wall,0); box(0,D+.02,0,W,.06,.5,'#5d4470',.01); box(0,D+.02,Z2,W,.06,.4,'#5d4470',.01)
for x in(-W/2-.09,W/2+.09): box(x,D/2,-.2,.18,D+.2,ZT+.35,con,.03)
box(0,D/2-.03,-.2,W+.42,D+.24,.2,con,.03); box(0,D/2,Z2-.18,W,D+.05,.18,con,.02); box(0,D/2-.03,ZT,W+.42,D+.24,.18,con,.03)
box(0,D/2,0,W,D,.03,fl,0); box(0,D/2,Z2,W,D,.03,fl,0)
def dead(s=1):
    with at(k=s): crt('#23060a',.5,1,0); text('NO SIGNAL',0,-.195,.27,.085,mat('#ff5a4a',.4,4))
def station(x,z,b,t='#4a4e5c'):
    with at(x+.3,1.72,z): table(.86,.6,.66,t)
    with at(x+.36,1.76,z+.66,-12,1.05): dead()
    badge(b,x-.68,.0,z+2.12)
K=1.2; F2=Z2+.03; F1=.03; X=[-1.86,0,1.86]
def seat(x,z,c,*a,**k):
    with at(x-.22,.95,z): chair(c)
    with at(x-.22,.95,z+.05,k.pop('r',8),K): person(*a,**k)
R=lambda c='#c9ced4':mat(c,.22,0,.9)
def scissors(k=1,c='#e2603f'): tube([(-.05,0,0),(.045,0,.24*k)],.013,R()); tube([(.05,0,0),(-.045,0,.24*k)],.013,R()); [tube([(s*.075+.045*math.cos(a),0,-.05+.045*math.sin(a)) for a in[i*.785 for i in range(8)]],.014,c,cyclic=True) for s in(-1,1)]
for x,b in zip(X,'ABC'): station(x,F2,b)
station(X[0],F1,'D'); station(X[1],F1,'E')
UP=[(-.18,-.36,.64),(.32,-.28,.92)]
# A gardener with shears
seat(X[0],F2,'#3a3f4b','#4f9a5c','#3d4f7c',SK[1],'#c9a24a','cap',hands=UP,shoe='#6b4a2c')
with at(X[0]-.22,.95,F2+.05,8,K): 
    with at(.33,-.32,.98): tube([(-.07,0,-.12),(.05,0,.34)],.02,R()); tube([(.07,0,-.12),(-.05,0,.34)],.02,R()); [tube([(s*.07,0,-.1),(s*.11,0,-.26)],.026,'#c43c33') for s in(-1,1)]
plant(X[0]+.72,.7,F2,1.2)
# B hairdresser
seat(X[1],F2,'#3a3f4b','#22262f','#22262f',SK[0],'#e25b9a','long',hands=UP,shoe='#ffffff',brow=.2)
with at(X[1]-.22,.95,F2+.05,8,K): 
    with at(.33,-.33,1.0): scissors(1.05,'#e25b9a')
    box(-.18,-.4,.67,.05,.03,.2,'#3a8fb0',.01)
# C cook with a knife and a sandwich
seat(X[2],F2,'#3a3f4b','#f4f1ea','#5d6470',SK[4],'#2a1a12','bald',hands=UP,shoe='#22252c',brow=-1,belly=1.12)
with at(X[2]-.22,.95,F2+.05,8,K):
    with at(.33,-.33,.98): box(0,0,.0,.035,.05,.14,'#3b2415',.01); box(.012,0,.14,.09,.014,.3,R('#dfe4ea'),.004)
    cyl(0,.0,1.5,.2,.2,'#ffffff',.23,.05); sph(0,0,1.72,.24,'#ffffff',(1,1,.5))
box(X[2]+.45,1.45,F2+.66,.3,.22,.05,'#e8c48a',.03); box(X[2]+.45,1.45,F2+.71,.32,.24,.02,'#57a35c',.01); box(X[2]+.45,1.45,F2+.73,.3,.22,.05,'#e8c48a',.03)
# D electrician with pliers
seat(X[0],F1,'#3a3f4b','#f0a32e','#2f3b52',SK[2],'#f2c230','beanie',hands=UP,shoe='#6b4a2c')
with at(X[0]-.22,.95,F1+.05,8,K):
    with at(.33,-.33,.98): [tube([(s*.03,0,.0),(-s*.03,0,.12),(-s*.012,0,.25)],.022,R('#9aa3b0')) for s in(-1,1)]; [tube([(s*.03,0,.02),(s*.08,0,-.08),(s*.07,0,-.2)],.026,'#c43c33') for s in(-1,1)]
with at(X[0]+.62,.62,F1,-10): box(0,0,0,.5,.28,.24,'#c43c33',.03); box(0,0,.24,.5,.05,.05,'#8f2f35',.02); tube([(-.13,0,.27),(0,0,.4),(.13,0,.27)],.02,'#22252c')
# E grandma knitting, red wool runs off to the floor
seat(X[1],F1,'#5b2f2f','#b99ad6','#8a6f9e',SK[3],'#e9e7e6','bun',hands=[(-.13,-.36,.74),(.13,-.36,.74)],glasses='#8d6b2f',shoe='#c86b7e',brow=.2,tilt=8)
with at(X[1]-.22,.95,F1+.05,8,K): box(0,-.36,.52,.32,.05,.26,mat('#e2352f',.95,bump=40),.02); [tube([(s*.17,-.42,.66),(-s*.11,-.44,.92)],.011,R('#e8e6e0')) for s in(-1,1)]
RW='#e2352f'; sph(X[1]+.52,.55,F1+.13,.14,mat(RW,.95,bump=30))
# ---- corner: the one machine that still works
with at(X[2]+.2,1.6,F1): table(1.35,.8,.62,'#4a4e5c')
with at(X[2]+.38,1.62,F1+.62,-10): gamecrt(1.25,1.8)
with at(X[2]+.2,1.28,F1+.62,-4,1.0): keyb()
with at(X[2]-.62+.12,1.02,F1,0): pass
# hub box on the wall + cable: up out, down to the floor, cut
box(2.35,D-.06,F1+1.75,.5,.14,.42,'#e8e2d2',.03); [box(2.2+.1*i,D-.14,F1+1.82,.05,.02,.05,mat(['#5dff8a','#ff4d4d','#ff4d4d','#ff4d4d'][i],.4,5),.005) for i in range(4)]
cb=mat('#2f8fe0',.4); Cz=-.17
tube([(2.35,D-.14,F1+1.78),(2.62,D-.2,F1+1.5),(2.66,1.2,F1+.7),(2.62,.3,F1+.05),(2.3,.1,F1+.05),(1.9,.32,F1+.055),(1.5,.16,F1+.055),(1.14,.28,F1+.055)],.05,cb)
tube([(.62,.2,F1+.055),(.2,.3,F1+.055),(-.4,.12,F1+.055),(-1.2,.3,F1+.055),(-2.0,.14,F1+.055),(-2.62,.3,F1+.055),(-2.66,1.4,F1+.2),(-2.66,D-.1,F1+.7),(-2.66,D-.1,Z2+.6)],.05,cb)
random.seed(3)
for sx,x,y in((-1,1.12,.28),(1,.64,.2)):
    for i,c in enumerate(['#ff8a2a','#5dff8a','#ffffff','#c98d4a','#ff5a7a']): a=random.uniform(-.09,.09); b=random.uniform(-.08,.08); tube([(x,y,F1+.055),(x+sx*.09,y+a*.6,F1+.07+abs(b)*.6),(x+sx*random.uniform(.13,.2),y+a,F1+.07+abs(b)*1.4)],.014,mat(c,.4,.3))
# the cat sits on the live end, one paw up on the desk
with at(1.42,.34,F1+.07,20,1.45): oc(-10)
# ---- clues
paws([(.95,-.02,F1+.01,70),(1.02,.55,F1+.01,60)],FE,1.0)
tube([(X[1]+.52,.5,F1+.05),(.72,.42,F1+.03),(.88,.12,F1+.03),(.8,-.02,F1+.03)],.016,RW)
# street: magnified evidence
box(0,-4.6,-.32,14,10,.12,mat('#8b919c',.75,bump=3),0); [box(i*1.4,-4.6,-.198,.012,10,.004,'#6a7080',0) for i in range(-5,6)]
S_=-.2
with at(-1.3,-1.55,S_,-6,1.15):
    tube([(-.7,.1,.09),(-.3,-.02,.09),(.1,.06,.09)],.085,cb); [tube([(.1,.06,.09),(.24,.06+a,.12+b),(.42+.05*i,.06+2.2*a,.1+2*b)],.024,mat(c,.4,.2)) for i,(c,a,b) in enumerate([('#ff8a2a',-.08,0),('#5dff8a',.06,.05),('#ffffff',.0,.1),('#c98d4a',.1,0),('#ff5a7a',-.03,.05)])]
tent(1,-1.45,-1.02,S_,0,1.3)
with at(.25): tube([(-.3,-1.6,S_+.03),(-.1,-1.4,S_+.03),(.12,-1.65,S_+.03),(.3,-1.42,S_+.03),(.12,-1.3,S_+.03),(-.08,-1.5,S_+.05),(.1,-1.75,S_+.03),(.42,-1.7,S_+.03)],.03,RW); tent(2,.3,-1.02,S_,0,1.3)
paws([(1.62,-1.72,S_+.012,20),(1.95,-1.42,S_+.012,10)],FE,2.5); tent(3,1.78,-1.02,S_,0,1.3)
with at(-2.1,-4.9,S_,58,1.25): person('#b08a5a','#4a4038',SK[0],'#6b5236','fedora','walk',hands=[(-.2,-.42,.78),(.3,-.1,.6)],tilt=12,shoe='#3b2a1c',brow=-1,belly=1.08); cyl(-.2,-.6,.72,.035,.3,'#22252c',.035,rot=(80,0,0))
with at(1.9,-3.7,S_,-32,1.3): dog('#6b4a2c'); box(0,-.02,.18,.32,.26,.16,mat('#1b2a4a',.6),.05); text('POLICE',0,-.16,.26,.085,'#fff')
# sign, lights
box(0,.0,ZT+.18,3.0,.16,.58,'#17131f',.05); text('CYBER CAFE',0,-.1,ZT+.475,.42,mat('#ff7fd0',.4,3.2)); frame(-1.0,D-.02,Z2+1.75,.4,.5,'#f1c84b'); frame(.95,D-.02,Z2+1.75,.4,.5,'#4aa3a0'); frame(-.95,D-.02,1.75,.4,.5,'#e2603f')
for z in(ZT-.05,Z2-.22): area(-1.4,.8,z,1.3,46,'#ffe0b4'); area(1.4,.8,z,1.3,46,'#ffe0b4')
area(-3.2,-9,10,5,820,'#b9c8ff',(0,0,3)); area(3,-10,6,6,520,'#ffe6cc',(0,0,2.5)); area(-5.4,-3,3.4,2.2,RED*85,'#ff2a2a',(0,0,2.4)); area(5.4,-3,3.4,2.2,BLU*115,'#2a5cff',(0,0,2.4))
render(OUT,(0,-24,9.6),(0,0,2.72),11.4,spp=N,pct=P,world='#26346a',ws=.6)
