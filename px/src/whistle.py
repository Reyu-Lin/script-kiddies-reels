from toon import *
def cereal():
    box(0,0,0,2.3,.8,3.3,mat('#e0364a',.4),.05); grp(); box(0,-.41,.25,2.0,.04,1.5,mat('#ffcf3a',.5),.03); box(0,-.41,2.05,2.0,.04,.9,mat('#f7f3ea',.5),.03); grp(); text('OAT RINGS',0,-.45,2.5,.42,mat('#2a4aa0',.5)); grp()
    for i in range(7): a=i*.9; tube([(-.55+.2*i%1.2+.16*math.cos(q),-.46,.65+.18*(i%4)+.16*math.sin(q)) for q in[j*6.283/12 for j in range(12)]],.06,mat('#c98a45',.6),cyclic=True)
def whistle(c='#3a8ae0'):
    m=mat(c,.35); cyl(0,0,-.3,.42,.6,m,rot=(90,0,0),bev=.06); box(-.62,0,.02,.95,.5,.34,m,.06); grp(); box(-.12,0,.33,.3,.42,.12,'#10141f',.01); tube([(.42,0,0),(.62,0,.1),(.7,0,.32)],.05,mat('#c9ced4',.3,0,.6))
def outside():
    basement('#e0a84a','#8a5a38'); warm(1.05); box(0,-.4,1.0,9,2.6,.16,mat('#6a8a9a',.5),.04); grp()
    with rig(-.4,-.1,1.16) as B: cereal()
    grp()
    with rig(.9,-1.2,3.2) as w: whistle()
    def upd(t):
        cam((1.2,-16,4.2),(0,0,3.0),6.8-.4*ease(t/2.6)); u=seg(t,.5,1.15); B.set(0,0,0,rz=-8,ry=12*math.sin(t*30)*(t<.5)); w.show(t>.45); w.set(-1.0*(1-u)+.1,0,.6+1.6*4*u*(1-u)*.6-1.0*u,ry=-400*(1-ease(u))+8*math.sin(t*4),k=1.1)
    return upd
def inside():
    box(0,2.2,-7,16,.2,18,mat('#2a3a52',.95),0); grp()
    # phone handset at the bottom, line up to the exchange, far city at the top
    with rig(-.2,-.2,-3.15) as hs: limb([(-1.2,0,.1),(0,0,.42),(1.2,0,.1)],.24,mat('#1b1f2a',.4)); [cyl(e*1.2,0,-.25,.46,.4,mat('#1b1f2a',.4),bev=.08) for e in(-1,1)]
    grp()
    with rig(-1.4,-.7,-1.95) as w: whistle()
    grp(); box(0,.6,-1.0,3.6,.9,2.5,mat('#4a5a78',.5),.08); box(0,.1,-.8,3.2,.08,2.1,mat('#1d2438',.5),.04); grp(); f=Face(-.75,.0,.45,.62); grp(); L={}
    for k,x,c in(('busy',.55,'#ff4d3a'),('free',1.15,'#5dff8a')):
        with rig(x,-.02,.45) as on: sph(0,0,0,.2,mat(c,.4,4),(1,.5,1))
        with rig(x,-.0,.45) as off: sph(0,0,0,.2,mat('#3a4256',.5),(1,.5,1))
        L[k]=(on,off)
    grp()
    with rig(0,-.02,-.6) as mt: box(0,0,0,2.6,.05,.55,mat('#f1ece0',.5),.03)
    grp()
    # world on top
    G_=[]
    with rig(0,.4,3.35) as gl: sph(0,0,0,.95,mat('#3a8ae0',.5)); [sph(a,b,c,r,mat('#5dbb63',.6),(1,.5,.8)) for a,b,c,r in((-.35,-.72,.3,.42),(.4,-.75,-.1,.4),(-.1,-.75,-.5,.28))]
    grp(); tube([(0,.3,-2.5),(.0,.3,-1.0)],.07,mat('#e9d9a8',.5)); tube([(0,.5,1.4),(.5,.3,1.9),(-.3,.3,2.3),(0,.4,2.6)],.07,mat('#e9d9a8',.5)); grp(); N=[]
    for i in range(10):
        with rig() as n: sph(0,-.3,0,.1,mat('#ffe27a',.4,3)); 
        N.append(n)
    D=[]
    for i in range(6):
        with rig() as n: sph(0,-.2,0,.12,mat('#5dff8a',.4,3))
        D.append(n)
    warm(1.05)
    def upd(t):
        cam((.9,-17,1.2),(0,0,.1),8.7); blow=2.6<t<4.4; freed=t>4.4; call=t>6.4
        w.show(t>2.2 and t<6.2); w.set(-1.2*(1-ease(seg(t,2.2,2.6))) if t<5.8 else -1.6*ease(seg(t,5.8,6.2)),0,0,*shake(t,1.5) if blow else (0,0,0)); 
        for i,n in enumerate(N): u=(t*1.6+i/10)%1; n.show(blow); n.set(-1.2+1.2*min(1,u*2.5) if u<.4 else .12*math.sin(u*60),0,-2.55+.25*math.sin(u*40) if u<.4 else -2.5+(u-.4)/.6*1.6)
        for i,n in enumerate(D): u=(t*.9+i/6)%1; n.show(call); n.set(.35*math.sin(u*9),0,-2.2+5.2*u)
        for k,(a,b) in L.items(): on=(k=='busy')!=freed; a.show(on); b.show(not on)
        f.set((0,-1) if t<2.6 else (0,-.6) if blow else (0,0),'flat' if t<2.6 else 'fear' if blow else 'smile',0,blinks(t)); hs.set(0,0,0); gl.set(rz=t*14)
        upd.pts={'w':(-1.3,-1,-1.7),'ex':(1.5,-.1,.9),'free':(1.15,-.1,.6),'m':(0,-.1,-.32),'g':(.6,-.4,3.3)}; upd.v=0
    return upd
def l1(d,t,p): title(d,['A CEREAL TOY','GOT FREE CALLS'],36,{1:YE})
def l2(d,t,p):
    txt(d,p['m'],f'$ {9.12+int(t*4)*.05:.2f}' if t<4.4 else '$ 0.00',V16,(200,52,44) if t<4.4 else (40,130,70),None)
    if .2<t<2.2: tag(d,135,112,'THE LONG DISTANCE LINE','EVERY MINUTE COSTS',p['ex'],seg(t,.2,.7))
    if 2.6<t<4.4: tag(d,135,112,'THE WHISTLE: 2600 HZ','"THIS LINE IS FREE"',p['w'],seg(t,2.6,3.0))
    if 4.5<t<6.4: tag(d,135,112,'THE NETWORK BELIEVES IT','THE METER STOPS',p['free'],seg(t,4.5,5.0))
    if t>6.5: tag(d,135,112,'CALL ANYWHERE. FREE.','FIXED LONG AGO. SORRY.',None,seg(t,6.5,7.1))
def sound(m):
    m.music('local3',0,40,.14); [m.put(nz(.06,2000,7000)*ex(.06,60),i*.055,.35) for i in range(8)]; popsfx_=lambda t,f:m.put(edge(tone([f,f*1.5],.2,9)),t,.3); popsfx_(.5,700); popsfx_(1.15,900)
    b=2.6; m.put(edge(tone([350,440],2.2),.05,.05),b+.1,.1); [m.put(click(),b+.3+i*.33,.8) for i in range(6)]
    x=tt(1.75); m.put(edge(np.sin(PI2*2600*x+.8*np.sin(PI2*24*x))*.7+nz(1.75,2000,6000)*.12,.03,.05),b+2.62,.3); m.put(click(),b+4.4,1.2); m.put(thud(120,.3,12),b+4.4,.8); m.put(bell(),b+4.45,.5)
    [m.put(edge(tone([a,c],.09)),b+6.4+i*.13,.3) for i,(a,c) in enumerate(((697,1209),(770,1336),(852,1477),(941,1336),(697,1477),(770,1209),(852,1336)))]; m.put(edge(tone([440,480],1.0)),b+7.6,.12)
main('whistle',[Shot(2.6,outside,l1),Shot(9.4,inside,l2)],sound,ws=.55)
