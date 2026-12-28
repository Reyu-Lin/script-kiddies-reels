import sys; from kit import *
reset(); RED,BLU,P,N=[float(a) for a in sys.argv[2:6]]
W2=5.6; D=2.2; ZU,ZL=-2.35,-4.6; H=2.02; G='#d62f3a'
con='#5f7480'
def lvl(z,wall,floor,pw,col):
    box(0,D+.05,z,W2+1.2,.1,H+.25,mat(wall,.9,bump=6),0); box(0,D/2,z-.13,W2+.5,D+.1,.13,mat(floor,.7,bump=5),.01)
    for s in(-1,1): area(s*1.4,.8,z+H-.1,1.2,pw,col)
lvl(ZU,'#6d8f86','#8b6a4c',46,'#ffd7a0'); lvl(ZL,'#7b6f95','#6d5a50',46,'#ffcfa6')
# brick patches
random.seed(4)
for z in (ZU,ZL):
    for _ in range(26): x=random.uniform(-2.6,2.6); box(x,D-.0,z+.1+.125*random.randint(1,14),.26,.05,.1,random.choice(['#a65443','#8a4234','#b86a52'])if z==ZL else random.choice(['#557870','#7ea39a']),.01)
# soil, rocks
soil=mat('#5a3a28',.95,bump=4)
box(0,D/2+.1,-9,12,D,4.27,soil,.03); [box(s*(W2/2+1.7),D/2+.05,-9,3.0,D+.1,8.9,soil,.04) for s in(-1,1)]
random.seed(12)
for _ in range(60):
    x=random.uniform(-3.5,3.5); z=random.uniform(-7.4,-.5)
    if abs(x)<2.95 and z>-4.85: continue
    sph(x,-.02,z,random.uniform(.05,.17),random.choice(['#8d7460','#74523c','#a08a75','#46301f']),(1.2,.5,.85),rot=(0,random.uniform(0,90),0))
bo='#efe6d0'; [tube([(-1.1+.0,-.03,-5.6),(-.5,-.03,-5.5)],.04,bo)]; [sph(x,-.03,z,.065,bo) for x,z in((-1.12,-5.55),(-1.12,-5.66),(-.48,-5.45),(-.48,-5.56))]; 
box(1.3,-.02,-6.0,.6,.2,.36,'#8a5a2c',.03); box(1.3,-.03,-5.84,.63,.2,.05,mat('#d9b45a',.3,0,.9),.01)
# street
box(0,1.0,-.25,14,3.0,.25,mat('#7f8794',.28,bump=3),.02); box(0,-.52,-.25,14,.1,.27,'#b7b4aa',.02)
for i in range(-6,7): box(i*1.05+.3,.6,0,.012,2.2,.004,'#454c58',0)
random.seed(3)
for x,w,h,c in((-3.0,2.0,2.7,'#8b4a48'),(-1.15,1.7,3.3,'#4d6a86'),(.7,2.0,2.5,'#94694a'),(2.75,2.1,3.1,'#5c5480')):
    box(x,3.1,0,w-.03,1,h,mat(c,.9,bump=6),.03); box(x,2.6,h-.1,w+.08,.2,.14,'#d8c9ad',.02)
    for i in range(int(w/.55)):
        for j in range(int(h/.75)): 
            if j*.75+1.0<h-.2: box(x-w/2+.32+i*.55,2.59,.5+j*.75,.3,.03,.42,mat('#ffcf7a',.5,.9) if random.random()<.45 else mat('#26324f',.2),.005)
# phone booth
with at(-1.65,1.15,0,18):
    r=mat('#c3272f',.4); box(0,0,0,.86,.8,.09,r,.02); box(0,0,1.62,.92,.86,.2,r,.05); [box(a,b,.05,.07,.07,1.6,r,.015) for a in(-.38,.38) for b in(-.35,.35)]; box(0,.36,.05,.76,.03,1.6,mat('#a9c9d6',.1,.15),0); box(-.38,0,.05,.02,.66,1.55,mat('#a9c9d6',.1,.15),0)
    text('PHONE',0,-.44,1.72,.17,mat('#fff',.5,.8)); box(.05,.25,.75,.34,.16,.5,'#22252c',.03); [box(-.03+.07*i,.16,.9+.07*j,.045,.02,.045,'#d9d9d9',.005) for i in range(3) for j in range(3)]
    tube([(.16,.18,1.12),(.24,-.0,.7),(.17,-.12,.5),(.14,-.14,.62)],.012,'#c9ced4'); limb([(.14,-.14,.62),(.13,-.15,.38)],.035,'#15171c'); [sph(.14,-.17,z,.05,'#15171c') for z in(.63,.37)]
    point(0,-.05,1.5,22,'#fff0c8',.1)
donut(-.72,.35,.01,2.0,True); 
def glove(x,y,z,r): 
    with at(x,y,z,r,1.5): sph(0,0,.03,.08,G,(1,1.2,.45)); [limb([(dx,.06,.03),(dx*1.4,.16,.03)],.024,G) for dx in(-.05,-.017,.017,.05)]; limb([(.07,0,.03),(.13,.05,.03)],.024,G); box(0,-.12,.0,.13,.08,.06,'#f5efe6',.02)
glove(-2.15,.12,.005,40)
steps([(-1.15,.42,.004,95),(-.2+.0,.5,.004,92),(.25,.42,.004,95),(.72,.5,.004,92),(1.15,.55,.004,88)],k=1.35); puddle(-1.1,.72,.0,.35,5)
tent(1,-2.45,.45,0,6,1.15); tent(2,-.42,.72,0,-4,1.15); tent(3,.35,.95,0,-5,1.15)
# hatch
cyl(1.75,.65,0,.4,.012,'#0c0d11'); cyl(1.2,1.25,.01,.4,.06,mat('#6b7683',.4,0,.5),rot=(0,0,0)); cyl(1.2,1.25,.07,.3,.01,mat('#4d5661',.4,0,.5)); [tube([(1.75+s*.2,.6,.05),(1.75+s*.2,.75,-2.3)],.03,mat('#c9a23a',.4,0,.4)) for s in(-1,1)]; [tube([(1.55,.62+.014*i,-.25-.24*i),(1.95,.62+.014*i,-.25-.24*i)],.022,mat('#c9a23a',.4,0,.4)) for i in range(9)]
# police
with at(2.55,1.75,0,-12):
    box(0,0,.16,1.5,.8,.75,mat('#eef0f0',.3),.1); box(0,-.41,.3,1.3,.02,.2,mat('#1b2a4a',.3),.01); text('POLICE',0,-.43,.4,.17,'#fff'); [cyl(a,-.38,.0,.15,.12,'#15171c',rot=(90,0,0)) for a in(-.45,.45)]
    box(-.13,0,.92,.2,.2,.12,mat('#ff2e2e',.3,RED),.04); box(.13,0,.92,.2,.2,.12,mat('#2e6bff',.3,BLU),.04); point(-.15,-.4,1.35,RED*9,'#ff2e2e',.1); point(.15,-.4,1.35,BLU*13,'#2e6bff',.1)
# ---- A: both gloves, donuts, dry
with at(-1.75,0,ZU):
    with at(.0,1.2,0): table(1.25,.6,.6,'#7a4c2e')
    with at(-.38,1.3,.6,14): crt('#4dff8a',2.2,.75,5)
    with at(.0,1.7,0): chair('#3d4f7c')
    with at(.12,1.62,.06): person('#5fae6b','#3a3f58',SK[4],'#1d1410','curly',hands=[(-.1,-.42,.8),(.2,-.42,.8)],gloves=(G,G),look=-12)
    box(.4,1.05,.6,.34,.26,.05,'#f3d9e2',.01); donut(.34,1.03,.63); donut(.49,1.06,.63)
    frame(.75,D-.02,1.0,.4,.5,'#e2a04a'); shelf(-.35,D-.1,1.35,.8,'#5a3a26',6); badge('A',-.74,.0,1.72)
    rackx=None
# ---- B: umbrella, puddle, donut, bare hands
with at(.62,0,ZU):
    with at(.0,1.45,0): sofa(1.35,'#b5533f')
    with at(-.05,1.42,.03): person('#e6b93f','#4a3d33',SK[0],'#b5522a','short',hands=[(-.22,-.36,.64),(.16,-.36,.86)],look=18,glasses='#22252c'); 
    with at(-.05,1.42,.03): donut(.16,-.43,.86,1.0,False,(75,0,0))
    umbrella(.8,.6,.62,'#3f9bd0',(12,38,0),.95); puddle(.72,.45,.0,.34,2)
    text('NO  COPS',.72,D-.03,1.22,.2,mat('#ff5a7a',.4,5)); badge('B',-.78,.0,1.72)
# ladder side rack
with at(2.5,1.85,ZU,-10): rack()
# ---- C: two gloves (one off beside him), donut, dry
with at(-1.95,0,ZL):
    with at(0,1.05,0,10): beanbag('#d8683c')
    with at(0,.95,-.06,10): person('#3e6fb0','#2d2f3a',SK[1],'#e8c04a','beanie',hands=[(-.2,-.34,.72),(.24,-.34,.62)],gloves=(None,G),look=22,brow=.4)
    with at(0,.95,-.06,10): box(-.2,-.44,.7,.2,.14,.07,'#24262e',.03)
    glove(.62,.45,.005,-30); cyl(-.62,.62,0,.2,.32,'#a9794a',bev=.01); donut(-.62,.62,.32,1.15); frame(.2,D-.02,.95,.62,.45,'#d96a5a'); badge('C',-.55,.0,1.72)
# ---- D: one glove, wet, donut with bite
with at(-.12,0,ZL):
    with at(.0,1.05,0): table(1.15,.6,.56,'#6f4a30')
    with at(.0,1.62,0): person('#8f4f9e','#2f3b52',SK[3],'#2b1b14','long','stand',hands=[(-.27,-.36,.84),(.24,-.36,.8)],gloves=(G,None),look=-4,brow=-.2)
    cash(-.2,1.08,.56,4); cash(-.35,.95,.56,2,15); cash(.1,1.0,.56,1,-10); donut(.4,.95,.565,1.1,True); puddle(.02,.72,.0,.32,8); steps([(.36,.42,.004,-60),(.75,.3,.004,-75)],k=1.1)
    point(0,.7,1.5,14,'#ffd9a0')
    badge('D',-.62,.0,1.72)
# ---- E: phone, raincoat, puddle; no donut, no gloves
with at(1.75,0,ZL):
    with at(.05,1.35,0,-12): armchair('#4f7d58')
    with at(.05,1.3,.04,-12): person('#2c2f3a','#2c2f3a',SK[0],'#22252c','fedora',hands=[(-.2,-.36,.62),(.27,-.12,1.18)],look=-8,brow=-1,extra=lambda:[box(s*.1,-.25,-.045,.16,.03,.09,'#0c0d11',.025) for s in(-1,1)])
    with at(.05,1.3,.04,-12): limb([(.31,-.1,1.12),(.33,-.03,1.34)],.035,'#d9cfb8')
    box(-.62,1.45,0,.34,.34,.5,'#7a4c2e',.02); phone(-.62,1.45,.5,'#2f3b52',10)
    cyl(.8,1.6,0,.13,.03,'#5a4632'); cyl(.8,1.6,0,.018,1.55,'#5a4632'); raincoat(.78,1.45,1.3); puddle(.78,1.15,.0,.26,3)
    frame(-.35,D-.02,1.12,.42,.42,'#4f9d8a'); badge('E',-.78,.0,1.72)
area(-3,-9,8,5,820,'#bcd0ff',(0,0,-1)); area(3,-10,-1,6,430,'#ffe6cc',(0,0,-2))
render(sys.argv[1],(0,-24,5.9),(0,0,-1.75),10.2,spp=int(N),pct=P,world='#1b2a55',ws=.8)
