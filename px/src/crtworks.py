from toon import *
SKU=['0011111100','0111111110','1111111111','1100110011','1100110011','1111001111','0111111110','0010110100','0010110100']
def outside():
    basement('#4a5f86','#7a4d38'); warm(1.05); box(0,-.2,1.0,9,2.8,.16,mat('#8a5a38',.5,bump=3),.04); grp()
    C,cf=c_crt(0,-.2,1.16,k=1.45); grp(); r=random.Random(2)
    def upd(t): cam((1.2,-15,4.4),(0,0,2.9),6.4-.7*ease(t/2.2)); cf.set((0,0) if t<1.1 else (.3,.5),'smile',0,blinks(t)); C.set(sz=1+.01*math.sin(t*20))
    return upd
NC,NR=10,9
def inside():
    "side view: gun at the bottom, beam going up to the glass where the picture is drawn"
    box(0,2.2,-7,16,.2,18,mat('#33264f',.95),0); g=hatch('#9fb4cc'); 
    # glass bell seen in section
    for s in(-1,1): limb([(s*.55,0,-3.6),(s*.55,0,-1.9)],.13,g); limb([(s*.55,0,-1.9),(s*2.25,0,.55)],.13,g); limb([(s*2.25,0,.55),(s*2.3,0,.95)],.13,g)
    grp(); 
    with rig(0,0,-3.75) as gun: cyl(0,0,0,.36,.9,mat('#c9ced4',.3,0,.5)); cyl(0,0,.9,.24,.4,mat('#ff8a3a',.4,.8),.1); [box(-.2+i*.2,0,-.35,.06,.06,.35,mat('#d8b04a',.3,0,.6),.01) for i in range(3)]
    grp()
    for s in(-1,1):
        with rig(s*.95,-.05,-1.95): [tube([(0+.0,0,0)]*1+[(.28*math.cos(a),.28*math.sin(a),0) for a in[j*6.283/12 for j in range(13)]][1:],.05,mat('#e08a3a',.35,0,.4),cyclic=True) if 0 else cyl(0,0,-.35+j*.12,.3,.09,mat('#e08a3a',.4,.1,.3)) for j in range(6)]
        grp()
    # screen grid of dots (tilted towards us)
    box(0,.25,.9,4.7,.12,3.9,mat('#141a24',.4),.12); grp(); D=[]
    for i in range(NR):
        for j in range(NC):
            on=SKU[i][j]=='1'
            with rig(-1.98+j*.44,.12,4.35-i*.4) as d: box(0,0,-.15,.34,.08,.3,mat('#6dffb4' if on else '#26463c',.4,1.8 if on else 0),.05)
            D.append((d,i,j))
    grp(); beam=[]
    for i in range(16):
        with rig() as b: sph(0,-.2,0,.085,mat('#ffe27a',.4,4))
        beam.append(b)
    with rig() as spot: sph(0,-.05,0,.2,mat('#ffffff',.4,6),(1,.5,1))
    warm(1.0)
    TR=.95
    def upd(t):
        cam((.7,-18,1.0),(0,0,.45),9.5-.3*ease(t/9)); fast=t>7.0
        if not fast: s=max(0,t-1.0)/TR; i=int(s); u=s-i
        else: s=(t-7.0)*14; i=int(s)%NR; u=s-int(s)
        vis=t>1.0; i=min(i,NR-1) if not fast else i; tx=-1.98+3.96*u; tz=4.35-i*.4; a=Vector((0,-.1,-2.45)); mid=Vector((0,-.1,-1.9)); q=Vector((tx,-.1,tz))
        for k,b in enumerate(beam): b.show(vis); w=((k/16)+t*3)%1; b.set(*(mid.lerp(q,(w-.12)/.88) if w>.12 else a.lerp(mid,w/.12)))
        spot.show(vis); spot.set(*q)
        for d,r,c in D: d.show(fast or (vis and (r<i or (r==i and c<=u*NC))))
        upd.pts={'gun':(.2,-.2,-3.0),'coil':(1.1,-.3,-1.7),'spot':tuple(q),'scr':(1.4,-.2,2.0)}
    return upd
def l1(d,t,p): title(d,['HOW AN OLD','SCREEN DRAWS'],40,{1:YE})
def l2(d,t,p):
    if .3<t<2.4: tag(d,186,336,'THE GUN','SHOOTS ELECTRONS',p['gun'],seg(t,.3,.7))
    if 2.5<t<4.6: tag(d,196,330,'COILS','BEND THE BEAM',p['coil'],seg(t,2.5,2.9))
    if 4.7<t<6.9: tag(d,135,236,'ONE LINE AT A TIME','LEFT TO RIGHT',None,seg(t,4.7,5.1))
    if t>7.0: tag(d,135,236,'FULL SPEED','60 PICTURES A SECOND',None,seg(t,7.0,7.4))
def sound(m):
    m.music('sotano2',0,60,.12); m.put(click(),.4,.9); d=m.T; m.put(edge(tone([7800],d),.3,.3),0,.012)
    b=2.2
    for i in range(6): x=tt(.85); m.put(edge(np.sin(PI2*np.cumsum(np.linspace(420+50*i,840+50*i,len(x)))/44100)*(.6+.4*np.sin(PI2*30*x)),.01,.03),b+1.0+i*.95,.1,0); m.put(click(),b+1.0+i*.95,.6)
    x=tt(4.2); m.put(edge(np.sin(PI2*60*x)*.6+np.sin(PI2*120*x)*.4,.05,.2),b+7.0,.25); m.put(thud(70,.5,7),b+7.0,1); m.put(tone([784,1175],.4,5),b+7.05,.35)
main('crtworks',[Shot(2.2,outside,l1),Shot(10.2,inside,l2)],sound,ws=.55)
