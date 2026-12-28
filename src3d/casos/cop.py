import sys; from kit import *
reset(); RED,BLU,P,N=[float(a) for a in sys.argv[2:6]]
D=2.1; box(0,D+.05,-6,8,.1,14,mat('#54618c',.9,bump=5),0); box(0,D-.03,-2.9,8,.05,.22,'#d9cfe0',.02); box(0,-3,-3.05,8,10.4,.15,mat('#8a5f43',.55,bump=3),0)
for i in range(-5,6): box(i*.75,-3,-2.898,.012,10.4,.004,'#553725',0)
cyl(0,.55,-2.9,1.3,.02,mat('#c4633f',.95,bump=25),bev=0); cyl(0,.55,-2.895,1.05,.02,mat('#f0dfb4',.95,bump=25),bev=0)
fr=mat('#b5473c',.35,0,.1)
def bunk(x,levels):
    top=levels[-1]
    for a in(-1.28,1.28):
        for b in(.75,1.95): box(x+a,b,-2.9,.1,.1,top+2.9+.55,fr,.03); sph(x+a,b,top+.6,.07,mat('#d9b45a',.3,0,.8))
    for z in levels: box(x,.72,z-.02,2.5,.07,.2,fr,.02); box(x,1.35,z-.02,2.5,1.25,.08,'#7a4c2e',.01); box(x,1.35,z+.06,2.42,1.12,.2,'#f4eee1',.07)
def sleeper(sk,hr,blk,style='short',flip=1,mouth='o',extra=None,bump_=18):
    # head at local -x*flip
    f=flip; box(-.8*f,1.3,.26,.62,.85,.16,'#ffffff',.07); m=mat(blk,.95,bump=bump_)
    sph(.2*f,1.32,.36,.42,m,(1.55,1.0,.62)); box(.2*f,1.26,.22,1.3,1.16,.2,m,.08); box(-.38*f,1.24,.36,.2,1.1,.13,'#fbf7ee',.05)
    with at(m=Matrix.Translation((-.72*f,1.1,.56))@Matrix.Rotation(math.radians(-58*f),4,'Y')@Matrix.Rotation(math.radians(-14*f),4,'Z')):
        sph(0,0,0,.27,sk); [tube([(s*.05,-.257,.012),(s*.1,-.25,-.014),(s*.15,-.225,.012)],.012,'#17130f') for s in(-1,1)]; sph(0,-.265,-.05,.037,sk); [sph(s*.265,0,-.02,.052,sk,(.6,1,1.2)) for s in(-1,1)]; [sph(s*.15,-.21,-.08,.045,'#d98a77',(1,.35,.6)) for s in(-1,1) if sk in(SK[0],SK[3])]
        if mouth=='o': sph(0,-.247,-.14,.042,'#4a1f1b',(1,.5,1))
        else: tube([(-.05,-.247,-.12),(0,-.256,-.14),(.05,-.247,-.12)],.01,'#6b2f28')
        H=mat(hr,.8); fr_=lambda c:c.z<(.32 if c.y<-.25 else .32-1.15*(c.y+.25))
        if style in('short','stache','shades'): sph(0,.01,.012,.273,H,(1.03,1.02,1.03),fr_,thick=.028)
        if style=='long': sph(0,.02,0,.274,H,(1.07,1.05,1.07),lambda c:c.y<-.1 and c.z<.34,thick=.035); limb([(.24,-.05,-.05),(.3,-.1,-.25),(.25,-.15,-.42)],.07,H)
        if style=='bald': sph(0,.21,-.02,.12,H,(1.5,.6,.8))
        if style=='beanie': sph(0,.01,.03,.276,mat(hr,.95),(1.03,1.03,1.08),lambda c:c.z<.33-.25*c.y,thick=.03); sph(0,.02,.36,.075,'#fff')
        if style=='stache': [sph(s*.05,-.268,-.095,.045,H,(1.3,.5,.55),rot=(0,s*18,0)) for s in(-1,1)]
        if style=='shades': sph(0,.0,.0,.283,mat('#d62f6a',.8),(1.02,1.0,1.0),lambda c:abs(c.z)>.2,thick=.012)
        if extra: extra()
def shoes(x,y,z,c,rough=.7,r=0,tall=0):
    for s in(-1,1):
        with at(x+s*.12,y,z,r+s*5): m=mat(c,rough); sph(0,-.04,.07,.105,m,(.85,1.55,.62)); sph(0,.07,.1,.08,m,(.95,1,1.0)); box(0,-.02,0,.16,.32,.03,'#f3efe6' if rough>.3 else '#0a0a0c',.012); tall and cyl(0,.07,.1,.08,tall,m)
L=[-2.05,-.25,1.55]; R_=[-1.0,.85]
bunk(-1.42,L); bunk(1.42,R_)
yw=lambda t,x,z: badge(t,x,.62,z,1.0)
with at(-1.42,0,L[2]): sleeper(SK[0],'#b5522a','#4aa3a0','short')          # A
with at(1.42,0,R_[1]): sleeper(SK[2],'#1a120d','#e6b93f','long',-1)        # B
with at(-1.42,0,L[1]): sleeper(SK[3],'#e8e0d0','#d96a5a','bald',mouth='u')   # C
with at(1.42,0,R_[0]): sleeper(SK[4],'#22150f','#5d7fd0','short',-1,mouth='u')           # D
with at(-1.42,0,L[0]): sleeper(SK[1],'#2b1b14','#8a6fae','shades')   # E
yw('A',-2.45,L[2]+.05); yw('B',.42,R_[1]+.05); yw('C',-2.45,L[1]+.05); yw('D',.42,R_[0]+.05); yw('E',-2.45,L[0]+.05)
# A: donuts and coffee
box(-.55,.95,L[2]+.3,.0,.0,.0,'#fff',0) if 0 else None
with at(-1.0,.9,L[2]+.62): box(0,0,0,.4,.3,.05,'#f3d9e2',.01); donut(-.1,0,.04); donut(.1,0,.04,ice='#7a4a2a')
# B: police cap trophy + wanted poster
with at(2.62,.72,R_[1]+.66,-8,1.1): cyl(0,.05,0,.17,.1,'#16203c',.19); cyl(0,.05,.08,.26,.09,mat('#1b2a52',.6),.2,.04); sph(0,-.12,.02,.16,mat('#0a0c12',.15),(1.1,.75,.14)); sph(0,-.15,.12,.045,mat('#ffd34a',.2,.3,1),(1,.4,1.2))
# C: flashlight in hand + notebook hanging
with at(-.72,.63,L[1]-.32): box(0,0,0,.26,.03,.34,'#f7f0dc',.006,(0,8,0)); [box(0.0,-.02,.06+.05*i,.18,.004,.012,'#6a7488',.001,(0,8,0)) for i in range(5)]; tube([(0,0,.33),(.0,.05,.42)],.008,'#22252c')
# E: handcuffs hanging
def cuffs(x,y,z):
    st=mat('#dfe4ea',.18,.05,1); [tube([(x+dx+.085*math.cos(a),y,z+dz+.085*math.sin(a)) for a in[i*6.283/14 for i in range(14)]],.018,st,cyclic=True) for dx,dz in((-.12,-.1),(.12,-.16))]; tube([(x-.05,y,z-.04),(x,y,z+.0),(x+.05,y,z-.09)],.012,st)
cuffs(-.62,.62,L[0]-.06)
# D: teddy, walkie antenna under pillow
with at(1.55,.92,R_[0]+.66,10): t='#a8714c'; sph(0,0,.13,.13,t); sph(0,-.02,.32,.105,t); [sph(s*.08,0,.41,.04,t) for s in(-1,1)]; sph(0,-.11,.3,.045,'#e8cfa8'); [sph(s*.04,-.115,.345,.014,'#111') for s in(-1,1)]; [sph(s*.13,-.04,.18,.05,t,(1,1,1.4),rot=(0,s*30,0)) for s in(-1,1)]; [sph(s*.09,-.12,.05,.06,t) for s in(-1,1)]
with at(2.3,.62,R_[0]+.44,0,1.35): box(0,0,-.12,.15,.1,.34,'#15171c',.02,(0,22,0)); cyl(.1,0,.18,.014,.32,'#15171c',rot=(0,22,0)); sph(.02,-.055,.12,.018,mat('#ff3b30',.3,8)); [box(-.03,-.056,-.03+.03*i,.09,.006,.01,'#59606e',.001,(0,22,0)) for i in range(4)]

def pair(c,rough,tall,sole,lace=None):
    for s in(-1,1):
        with at(s*.13,0,0,s*4):
            m=mat(c,rough); sph(0,-.09,.085,.1,m,(.85,1.35,.72)); sph(0,.075,.1,.092,m,(.9,1.05,1.0)); cyl(0,.09,.1,.078,.1+tall,m,.082,.02); cyl(0,.09,.19+tall,.062,.012,'#1a1614'); box(0,-.045,0,.17,.37,.035,sole,.015)
            if lace: [box(0,-.02-.045*i,.158-.012*i,.1,.012,.012,lace,.003,(25,0,0)) for i in range(3)]
for (x,z,f),k in zip([(-1.42,L[2],1),(1.42,R_[1],-1),(-1.42,L[1],1),(1.42,R_[0],-1),(-1.42,L[0],1)],[('#e8453b',.6,.02,'#ffffff','#ffffff'),('#f7b6cc',.95,0,'#fff0f5'),('#9a6236',.8,.16,'#4a2f1c','#f0d9a0'),('#0c0d12',.05,.02,'#050506'),('#4fae5c',.6,.02,'#ffffff','#ffffff')]):
    with at(x+.92*f,.98,z+.27,78*f,1.42): pair(*k)
    if k[0]=='#f7b6cc':
        with at(x+.92*f,.98,z+.27,78*f,1.42): [sph(s*.13+e*.035,-.13,.2,.032,mat('#f7b6cc',.95),(.7,.6,2.0)) for s in(-1,1) for e in(-1,1)]
# desk under the right bunk
with at(1.42,1.2,-2.9): table(2.0,.7,.62,'#6f4a30')
with at(.95,1.35,-2.28,10): crt('#4dff8a',2.2,.9,6)
with at(1.75,1.35,-2.28,-10): crt('#4dff8a',2.2,.9,4)
floppy(1.32,1.0,-2.27,r=12); mug(1.36,1.25,-2.28,'#e8c04a'); 
with at(-.05,.25,-2.88,20): cat('#3b3b46',False,'#cfcfd8',10)
pizza(.75,-.1,-2.88,-14)
# window
window(1.42,D-.02,2.15,1.6,1.15,'#1c2c5c'); sph(1.82,D-.06,2.9,.18,mat('#fff3d0',.5,3),(1,.1,1))
frame(-1.5,D-.02,3.0,.0,.0,'#fff') if 0 else None
area(1.4,1.6,2.9,1.5,RED*26,'#ff2a2a',(0,-1,-1.5)); area(1.4,1.6,2.9,1.5,BLU*34,'#2a5cff',(0,-1,-1.5))
point(-.0,.6,3.4,40,'#ffd59a',.25)
area(-3,-9,6,5,980,'#b9c8ff',(0,0,0)); area(3,-9,0,6,640,'#ffe2c0',(0,0,-1))
render(sys.argv[1],(0,-24,5.8),(0,0,-.03),10.2,spp=int(N),pct=P,world='#26346a',ws=.7)
