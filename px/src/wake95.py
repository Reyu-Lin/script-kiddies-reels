from play import *
V=Voice('wake95',["P O V: you wake up in 1995.","You reach for your phone. It is attached to the wall.","You want music. Please wait. Rewinding.","You are lost. This is called a map. It does not talk.","You ask the internet. The internet is asleep, because mom is calling.","So you go outside, and you knock on a door. Like an animal.","And honestly? Best day ever.","Full game and free demo on itch dot io."],gap=[.35,.35,.3,.3,.3,.35,.25,0])
T=V.t; TT=V.end+.4
def build():
    X=[0,14,28,42,56]; [warm(1.05,x) for x in X]
    for x,c in zip(X,('#6a5aa0','#d9a066','#4f8f8a','#7ab0e0','#6a5aa0')): box(x,2.2,-1,13,.2,14,mat(c,.9,bump=2),0); box(x,0,-1.1,13,12,1.1,mat('#5a4032' if x!=42 else '#6a9a5a',.7,bump=2),0)
    grp()
    # bed
    box(0,-.6,0,3.2,2.6,.9,mat('#8a5530',.5),.08); box(0,-.7,.8,3.0,2.5,.5,mat('#3d6b8f',.8),.14); box(0,.55,.9,2.4,.7,.7,mat('#f7f3ea',.8),.2); window(-1.4,2.05,4.4,1.4,1.5,'#ffd48a'); frame(1.35,2.05,4.2,1.0,1.3,'#e04d8a'); K=Actor(0,.15,.55,k=1.0,**dict(KID,top='#f7f3ea',hood=None,style='spike')); box(0,-1.0,1.0,3.0,1.3,1.0,mat('#3d6b8f',.8),.2); grp()
    # wall phone
    box(14.6,1.9,2.4,1.1,.3,1.7,mat('#e0563a',.4),.1); [cyl(14.6+(i%3-1)*.25,1.7,2.75+(i//3)*.24,.08,.06,mat('#f7f3ea'),rot=(90,0,0)) for i in range(9)]; tube([(15.0,1.7,2.5),(15.4,1.2,1.8),(14.8,.8,1.4),(14.2,.4,2.0),(13.9,0,2.6)],.05,mat('#e0563a',.4)); grp(); K2=Actor(13.4,-.3,0,k=1.05,**dict(KID,hood=None,style='spike'))
    with rig(14.0,-.85,2.85) as hs: limb([(0,0,-.32),(.08,0,0),(0,0,.32)],.09,mat('#e0563a',.4)); [sph(0,-.02,z,.16,mat('#e0563a',.4)) for z in(-.35,.35)]
    grp()
    # cassette
    box(28,-.4,0,4.6,1.6,1.5,mat('#8a5a38',.5,bump=3),.05); box(28,-.6,1.55,3.6,.5,2.3,mat('#22262f',.4),.1); box(28,-.88,1.8,3.2,.05,1.75,mat('#e8dcc0',.6),.05); box(28,-.92,2.95,2.7,.04,.4,mat('#e04d8a',.5),.02); grp(); RL=[]
    for e in(-1,1):
        with rig(28+e*.75,-.93,2.35) as r: cyl(0,0,-.03,.42,.08,mat('#22262f',.5),rot=(90,0,0)); [box(0,-.05,-.05,.6,.05,.09,mat('#f7f3ea',.5),.01,(0,a,0)) for a in(0,60,120)]
        RL.append(r)
    with rig(28.2,-1.3,2.35) as pc:
        with at(m=Matrix.Translation((.55,-.4,-.0))@Euler((math.radians(70),0,math.radians(20))).to_matrix().to_4x4()): cyl(0,0,-1.2,.09,2.6,mat('#ffcf3a',.4))
    grp()
    # map, outdoors
    K3=Actor(42,.0,0,k=1.05,**dict(KID,hood=None,style='spike'))
    with rig(42,-1.15,1.45) as mp: [box(-1.05+i*.7,0,0,.7,.05,1.9,mat('#e8dcb0' if i%2 else '#f3ead0',.8),.01,(0,0,12*(1 if i%2 else -1))) for i in range(4)]; tube([(-1.2,-.12,.4),(-.4,-.12,1.2),(.4,-.12,.7),(1.2,-.12,1.5)],.05,mat('#d8322a',.5)); [sph(a,-.1,b,.12,mat('#5dbb63',.6),(1,.3,1)) for a,b in((-.8,1.4),(.2,.3),(.9,.8))]
    [sph(42+e*1.9,1.6,z,r,mat('#4a9a4f',.8)) for e in(-1,1) for z,r in((2.6,1.0),(3.6,.8))]; [cyl(42+e*1.9,1.6,0,.22,2.2,mat('#6a4228',.7)) for e in(-1,1)]; sph(43.2,2.0,6.9,.55,mat('#ffe27a',.4,2),(1,.3,1)); grp()
    # pc asleep + friends' door reuse room 5
    box(56,-.4,0,3.6,1.6,1.4,mat('#8a5a38',.5,bump=3),.05); C,cf=c_crt(56,-.3,1.44,k=1.2); grp(); DR=door(70,2.0,0,'#4a8a6a'); warm(1.05,70); box(70,2.2,-1,13,.2,14,mat('#d9b48a',.9,bump=2),0); box(70,0,-1.1,13,12,1.1,mat('#6a9a5a',.7),0); K4=Actor(69.4,-.6,0,k=1.0,**dict(KID,hood=None,style='spike')); F_=Actor(71.0,-.6,0,k=1.0,**RED)
    grp()
    with rig(70.2,-2.0,.35) as ball: sph(0,0,0,.35,mat('#e0563a',.4)); tube([(.35*math.cos(a),0,.35*math.sin(a)) for a in[i*6.283/16 for i in range(16)]],.03,mat('#f7f3ea'),cyclic=True)
    def upd(t):
        i=max(j for j in range(8) if t>=T[j]-.05 or j==0); s=[0,1,2,3,4,5,5,5][i]; x=[0,14,28,42,56,70][s]; v=t-T[i]; cam((x+.8,-19,4.4),(x,0,2.9 if s not in(2,4) else 2.6),7.4 if s not in(2,4) else 6.0)
        K.set(t,mood='flat' if t<1.2 else 'fear',look=(0,0) if t<1.2 else (.8*math.sin(t*4),.3),o=.6 if t<.8 else None,L=(150,25,20) if t<1.0 else (20,20,10),R=(150,25,20) if t<1.0 else (20,20,10),wide=1.15 if t>1.2 else 1); t<.6 and K.face.set((0,0),'flat',.7,True)
        K2.set(t,mood='smile' if v<1.4 else 'fear',look=(.8,.2),R=(130,-5,60) if s==1 else (0,12,0),L=(0,12,0),x=.25*math.sin(max(0,v-1.6)*6)*(v>1.6)); hs.set(.25*math.sin(max(0,v-1.6)*6)*(v>1.6) if s==1 else 0,0,0)
        for r in RL: r.set(ry=-t*420)
        pc.set(.55,0,0,ry=0,x=.55) if False else pc.set(.55,0,0,ry=-t*420)
        K3.set(t,mood='flat' if v<1.6 else 'sad',look=(0,-.7),L=(62,14,40),R=(62,14,40),head=(8,8*math.sin(t*2),0)); mp.set(0,0,.03*math.sin(t*3),ry=0 if v<1.9 or s!=3 else 180*ease((v-1.9)/.4))
        cf.set((0,0),'flat',.15,True); C.set(sz=1+.02*math.sin(t*3))
        fun=i>=6; K4.set(t,mood='smile',look=(.8,0) if not fun else (0,0),R=(110+25*math.sin(v*18),0,40) if i==5 and v<1.8 else (150,20,20) if fun else (0,12,0),L=(150,20,20) if fun else (0,12,0),z=hop(t,3,.2) if fun else 0); fr=(i==5 and v>2.2) or fun; F_.root.show(fr); F_.set(t,mood='smile',look=(-.8,0) if not fun else (0,0),L=(150,20,20) if fun else (0,12,0),R=(150,20,20) if fun else (0,12,0),z=hop(t+.2,3,.2) if fun else 0,seed=3); ball.show(fun); ball.set(.3*math.sin(t*5),0,1.6*abs(math.sin(t*4)))
        upd.i=i
    return upd
def lab(d,t,p):
    if t<T[1]-.05: title(d,['POV: YOU WAKE UP','IN 1995'],34,{1:YE})
    V.cap(d,t,352,skip=(7,))
    if T[4]<t<T[5]-.05:
        u=(t*.45)%1
        for i in range(3): q=(u+i/3)%1; txt(d,(178+16*q+4*math.sin(q*9),120-48*q),'Z',[F8,V16,F16][min(2,int(q*3))],(190,210,255))
def sound(m):
    V.put(m); m.music('local4',0,10,.16); [m.put(tone([1050],.08),.1+i*.16,.25) for i in range(4)]; [m.put(edge(tone([1700,2100],.5)*(np.sin(PI2*20*tt(.5))>0),.01,.02),T[1]-.1,.12)]
    d=T[3]-T[2]; m.put(edge(nz(d,1500,6000)*(.6+.4*np.sin(PI2*14*tt(d))),.05,.05),T[2],.1); m.put(edge(nz(.4,1500,7000),.05,.1),T[3]+.1,.25); knock(m,T[5]+.8); popsfx(m,T[5]+2.2,300); [m.put(thud(130,.15,18),T[6]+.1+i*.39,.8) for i in range(6)]
import px; ENDY[0]=322; px.ENDT=round(TT-T[7],2)
if __name__=='__main__': main('wake95',[Shot(round(TT*12)/12,build,lab)],sound,ws=.5)
