from cz import *
reset(); OUT,RED,BLU,P,N=args(); D=2.1; W=5.5
Z1,Z2,ZT=0,3.05,6.35
wall=mat('#d9cfae',.9,bump=4); con=mat('#4b566e',.8,bump=5)
# shell: identification room above, observation room below
box(0,D+.05,Z2,W,.1,ZT-Z2,wall,0); box(0,D+.05,Z1,W,.1,Z2,mat('#5f7f8c',.9,bump=4),0)
for x in(-W/2-.1,W/2+.1): box(x,D/2,-.2,.2,D+.2,ZT+.35,con,.03)
for z in(Z1-.2,Z2-.2,ZT): box(0,D/2-.03,z,W+.46,D+.24,.2,con,.03)
box(0,D/2,Z2,W,D,.04,mat('#7d6a58',.7,bump=5),0); box(0,D/2,Z1,W,D,.04,mat('#8c6444',.6,bump=5),0)
# height chart
for i in range(9): box(0,D-.01,Z2+.42+i*.29,W,.02,.022 if i%2 else .04,'#6b5f48',0)
for i,t in enumerate(['3','4','5','6','7']): text(t,-2.55,D-.03,Z2+.55+i*.58,.2,'#6b5f48'); text(t,2.55,D-.03,Z2+.55+i*.58,.2,'#6b5f48')
box(0,1.35,Z2+.04,5.3,1.1,.22,mat('#3f4a63',.6),.03)
X=[-2.12,-1.06,0,1.06,2.12]; Y=1.2; F=Z2+.26; K=1.38
def plate(t):
    box(0,-.36,.5,.36,.03,.27,'#15181f',.01); text(t,0,-.385,.64,.25,'#ffffff')
H=[(-.17,-.36,.62),(.17,-.36,.62)]
with at(X[0],Y,F,6,K): person('#3f8f6b','#3d4f7c',SK[0],'#d9702a','curly','stand',hands=H,shoe='#e9e4da'); plate('A')
with at(X[1],Y,F,3,K): person('#e9e4da','#22262f',SK[2],'#14100d','cap','stand',hands=H,brow=-1,shoe='#c43c33'); plate('B')
with at(X[2],Y,F,0,K): person('#c86b7e','#4b5670',SK[1],'#2b1b14','long','stand',hands=H,glasses='#17130f',shoe='#22252c'); plate('C')
with at(X[3],Y,F,-3,K): person('#20222c','#33415f',SK[3],'#2b1c12','hood','stand',hands=H,brow=-1,shoe='#8f2f35'); plate('D')
with at(X[4],Y,F,-6,K): person('#b99ad6','#8a6f9e',SK[3],'#e9e7e6','bun','stand',hands=H,glasses='#8d6b2f',shoe='#c86b7e',brow=.2); plate('E')
with at(X[4],Y,F,-6,K):
    tube([(.2*math.cos(t),-.02+.19*math.sin(t),1.0) for t in[i*.6283 for i in range(10)]],.062,mat('#e2352f',.95,bump=30),cyclic=True); limb([(.1,-.2,.98),(.15,-.25,.84),(.16,-.26,.74)],.055,mat('#e2352f',.95))
# E: orange hairs on the cardigan, wool in the bag
random.seed(4)
with at(X[4],Y,F,-6,K):
    for i in range(9):
        a=random.uniform(-.9,.9); z=random.uniform(.62,.95) if abs(a)>.45 else random.uniform(.84,.95); rr=.205; x=rr*math.sin(a); y=-rr*.92*math.cos(a)-.01; tube([(x-.03,y-.012,z),(x,y-.022,z+.018),(x+.03,y-.01,z-.004)],.006,'#e8781f')
for x in(-1.5,0,1.5): box(x,1.0,ZT-.07,1.0,.22,.07,mat('#fff3d6',.4,2.2),.02)
area(-1.5,.8,ZT-.12,1.3,62,'#fff0d0'); area(1.5,.8,ZT-.12,1.3,62,'#fff0d0')
# ---- observation room
box(0,D-.03,1.55,5.2,.05,1.05,mat('#14203c',.12,.1),.03); [box(x,D-.07,1.5,.07,.05,1.15,'#c9ced4',.01) for x in(-2.6,0,2.6)]; [box(0,D-.07,z,5.3,.05,.07,'#c9ced4',.01) for z in(1.5,2.6)]
# evidence table in front
with at(-.72,.42,.04): table(3.5,.85,.72,'#6f4a30')
for x,n in((-1.2,1),(0,2),(1.2,3)):
    with at(m=Matrix.Translation((-.72+x,.18,.8))@Matrix.Rotation(math.radians(38),4,'X')):
        box(0,.3,0,1.04,.66,.04,mat('#fbf7ee',.6,.12),.02)
        if n==1:
            random.seed(8)
            for i in range(9): t=random.uniform(-.8,.8); cx=random.uniform(-.2,.2); cy=.3+random.uniform(-.12,.12); q=random.uniform(.14,.24); tube([(cx-q*math.cos(t),cy-q*math.sin(t),.06+.006*i),(cx-.05*math.sin(t),cy+.05*math.cos(t),.075+.006*i),(cx+q*math.cos(t),cy+q*math.sin(t),.06+.006*i)],.012,'#e8781f')
        if n==2: tube([(-.36,.14,.06),(-.2,.38,.06),(-.02,.2,.06),(.16,.12,.06),(.24,.32,.06),(.06,.46,.06),(-.1,.34,.085),(.04,.18,.085),(.38,.2,.06)],.028,'#e2352f')
        if n==3: floppy(0,.3,.05,r=8,k=2.5); [sph(-.2+.1*i,.13+.012*i,.09,.032,'#fbf7ee',(1,1,.5)) for i in range(3)]
    tent(n,-.72+x-.36,.72,.76,0,1.0)
# detective from behind the table, looking up
with at(-.72,1.35,.04,0,1.18): person('#b08a5a','#4a4038',SK[0],'#6b5236','fedora','stand',hands=[(-.3,-.32,.72),(.12,-.3,1.02)],tilt=6,shoe='#3b2a1c',brow=-1,belly=1.08); 
with at(-.72,1.35,.04,0,1.18): tube([(.12+.11*math.cos(a),-.34,1.14+.11*math.sin(a)) for a in[i*.6283 for i in range(10)]],.018,'#22252c',cyclic=True)
# ---- corner desk: police computer. nobody is looking.
with at(1.92,.95,.04): table(1.35,.8,.62,'#4a4e5c')
with at(2.12,1.05,.66,-10): gamecrt(1.22,1.7)
with at(1.98,.68,.66,-4,1.05): keyb()
with at(1.42,.98,.66,22,1.12): oc(-6)
with at(1.42,.98,.66): limb([(.1,-.1,.24),(.24,-.22,.2),(.36,-.32,.09)],.05,'#e08b3a'); sph(.38,-.33,.075,.055,FE)
mug(2.52,.62,.66,'#c43c33'); box(1.45,1.0,.04,.34,.5,.46,'#6b7388',.02); [box(1.45,.74,.12+i*.2,.24,.02,.03,'#c9ced4',.006) for i in(0,1)]
with at(2.42,.35,.04,20): cyl(0,0,0,.13,.28,'#3a4150',.16); [sph(.05*i-.05,.0,.3,.06,'#efe6d0') for i in range(3)]
point(-.7,-.1,2.5,62,'#ffdca6',.25); point(1.6,-.1,2.6,34,'#ffdca6',.25)
# roof light + outside
box(0,1.2,ZT+.2,.9,.5,.08,'#22252c',.02); box(-.22,1.2,ZT+.28,.36,.36,.2,mat('#ff2e2e',.3,RED),.06); box(.22,1.2,ZT+.28,.36,.36,.2,mat('#2e6bff',.3,BLU),.06); point(-.3,.7,ZT+.6,RED*12,'#ff2e2e',.12); point(.3,.7,ZT+.6,BLU*16,'#2e6bff',.12)
box(0,-4.6,-.32,14,10,.12,mat('#8b919c',.75,bump=3),0); [box(i*1.4,-4.6,-.198,.012,10,.004,'#6a7080',0) for i in range(-5,6)]
text('POLICE',0,-.19,Z2-.1,.17,'#ffffff')
with at(0,0,-.2):
    with at(-1.05,-3.0,0,5):
        box(0,0,.16,2.5,1.05,.42,mat('#f2f2ee',.25),.12); box(0,-.0,.16,1.0,1.07,.36,mat('#1b2a4a',.3),.03); box(.05,0,.5,1.35,.92,.42,mat('#1b2a4a',.2),.14); box(.05,-.0,.56,1.15,.95,.27,mat('#9fc4dc',.08,.2),.05); box(.05,0,.55,.07,.97,.32,mat('#1b2a4a',.2),.01)
        for a in (-.78,.78): 
            for b in (-.5,.5): cyl(a,b,.02,.21,.16,'#15171c',rot=(90,0,0)); 
            cyl(a,-.55,.12,.1,.12,mat('#c9ced4',.3,0,.8),rot=(90,0,0))
        text('POLICE',.0,-.54,.4,.24,'#ffffff'); box(0,0,.9,.6,.3,.05,'#22252c',.02); R=mat('#ff2e2e',.3,RED); B=mat('#2e6bff',.3,BLU); box(-.17,0,.94,.24,.26,.13,R,.04); box(.17,0,.94,.24,.26,.13,B,.04); sph(-1.24,-.3,.4,.08,mat('#ffe9b0',.3,5)); 
        point(-.2,-.1,1.3,RED*14,'#ff2e2e',.1); point(.2,-.1,1.3,BLU*20,'#2e6bff',.1)

area(-3.2,-9,10,5,820,'#b9c8ff',(0,0,3)); area(3,-10,6,6,520,'#ffe6cc',(0,0,2.5)); area(-5.4,-3,3.4,2.2,RED*85,'#ff2a2a',(0,0,2.6)); area(5.4,-3,3.4,2.2,BLU*115,'#2a5cff',(0,0,2.6))
render(OUT,(0,-24,9.4),(0,0,3.12),10.9,spp=N,pct=P,world='#26346a',ws=.6)
