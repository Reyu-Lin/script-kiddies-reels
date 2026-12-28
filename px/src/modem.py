from toon import *
def outside():
    basement('#4a5f86','#7a4d38'); warm(1.1); box(0,-.2,1.2,9,2.6,.16,mat('#8a5a38',.5,bump=3),.04); box(0,.9,0,9,.2,1.2,'#5a3a26',0); grp()
    R,f=c_modem(0,-.2,1.36,k=1.35); tube([(1.6,.4,1.7),(2.4,.8,1.6),(3.0,1.2,2.4),(3.2,2.0,3.2)],.07,mat('#e9d9a8',.5)); grp()
    with rig(-2.05,.6,1.36,20,1): 
        with at(k=3.0): phone(0,0,0)
    def upd(t):
        lights(R,t); y=t>1.0; cam((1.2,-15,4.6),(-.2,0,2.7),7.0-.4*ease(t/2.4)); s=shake(t,.05) if y else (0,0,0); R.set(*s,sz=boing(t-1.0,.25) if y else 1); f.set((0,0) if y else (.4,.2),'fear' if y else 'flat',1.0-.25*(int(t*12)%2) if y else 0,False,1.15 if y else 1)
    return upd
Z0=3.1
def inside():
    box(0,2,-7,16,.2,16,mat('#2f2450',.95),0); box(0,1.0,-4.2,5.0,.3,8.4,mat('#2f6b58',.6),.05); grp(); h=hatch('#4b5266'); [box(s*2.35,.4,-4.2,.4,1.4,8.4,h,.03) for s in(-1,1)]; box(-1.5,.4,3.9,2.0,1.4,.45,h,.03); box(1.5,.4,3.9,2.0,1.4,.45,h,.03); box(-1.5,.4,-4.4,2.0,1.4,.45,h,.03); box(1.5,.4,-4.4,2.0,1.4,.45,h,.03); grp()
    for x in(-1.7,-1.2,1.2,1.7): tube([(x,.78,3.4),(x*.9,.78,2.0),(x*1.1,.78,.4),(x*.7,.78,-3.6)],.04,mat('#d8b04a',.4,0,.4))
    grp()
    with rig(0,.2,1.15) as chip:
        box(0,0,-.7,2.1,.7,1.4,mat('#1b2030',.4),.08); grp(); [box(s*1.12,.1,-.52+i*.24,.2,.3,.1,mat('#cfd4da',.3,0,.6),.01) for s in(-1,1) for i in range(5)]; grp(); cf=Face(0,-.38,.02,.62)
    grp()
    with rig(1.55,.3,-1.2) as sp: cyl(0,0,-.1,.62,.3,mat('#22283a',.5),rot=(90,0,0)); grp()
    with rig(1.55,.05,-1.2) as cone: cyl(0,0,-.05,.46,.14,mat('#6a7488',.6),.2,rot=(90,0,0)); sph(0,-.08,0,.17,mat('#2a3044',.5),(1,.5,1))
    grp(); bits=[]
    for i in range(7):
        with rig() as b: box(0,-.2,-.24,.46,.2,.48,mat('#6dffb4' if i%3!=1 else '#ffc83a',.4,1.3),.05); text('1' if i%3!=1 else '0',0,-.31,.0,.42,'#10251c')
        bits.append(b); grp()
    W_=[]
    for i in range(64):
        with rig() as b: sph(0,-.25,0,.085,mat('#6fd3ff',.4,1.6))
        W_.append(b)
    grp(); rings=[]
    for i in range(3):
        with rig(1.55,-.3,-1.2) as b: tube([(math.cos(a),0,math.sin(a)) for a in[j*6.283/20 for j in range(20)]],.045,mat('#ffe27a',.4,2),cyclic=True)
        rings.append(b)
    warm(1.0)
    def upd(t):
        cam((.9,-17,1.4),(0,0,-.2),8.6-.3*ease(t/9)); on=t>2.6; chip.set(0,0,0,sx=1+.05*math.sin(t*20)*on,sz=1-.05*math.sin(t*20)*on); cf.set((0,.8) if t<1.6 else (0,-.7),'flat' if not on else 'fear',.7+.3*math.sin(t*30) if on else 0,blinks(t))
        for i,b in enumerate(bits):
            u=(t*.42+i/7)%1; z=5.0-2.9*u; b.set(.0+.12*math.sin(i*9),0,z); b.show(t>.1 and z>1.9)
        for i,b in enumerate(W_):
            z=.35-i*.078; r=(t-2.7)*2.6; f_=2.6 if int(t*1.4)%2 else 4.2; b.show(on and -z+.35<r); b.set(.75*math.sin(z*f_+t*16),0,z)
        k=.12*math.sin(t*40)*on; cone.set(0,k,0); 
        for i,b in enumerate(rings): u=(t*1.7+i/3)%1; b.show(on and t>4.6); b.set(k=.5+.7*u)
        upd.pts={'bits':(0,-.3,2.6),'chip':(-.85,-.4,2.3),'wave':(0,-.4,-2.0),'sp':(1.55,-.3,-1.2)}
    return upd
def l1(d,t,p): title(d,['WHY YOUR OLD','MODEM SCREAMED'],44,{1:YE})
def l2(d,t,p):
    if .3<t<2.5: tag(d,186,40,'FROM THE PC','ONES AND ZEROS',p['bits'],seg(t,.3,.8))
    if 2.6<t<4.6: tag(d,96,40,'THE CHIP','TURNS THEM INTO SOUND',p['chip'],seg(t,2.6,3.1))
    if 4.7<t<6.8: tag(d,100,40,'THE SCREAM','TWO MODEMS SAYING HELLO',p['sp'],seg(t,4.7,5.2))
    if 6.9<t<9.0: tag(d,135,42,'OLD PHONE LINES','ONLY CARRIED SOUND',None,seg(t,6.9,7.3))
    if t>9.1: tag(d,135,42,'ONE SONG','10 MINUTES',None,seg(t,9.1,9.5))
def sound(m):
    m.music('sotano4',0,8,.12)
    for i,(a,b) in enumerate(((697,1209),(770,1336),(852,1477),(941,1336),(697,1477),(770,1209))): m.put(edge(tone([a,b],.09)),.12+i*.14,.4)
    def scr(d):
        x=tt(d); s=np.zeros(len(x)); k=[(0,.35,lambda y:np.sin(PI2*2100*y)),(.35,.7,lambda y:np.sin(PI2*1300*y)+np.sin(PI2*2250*y)),(.7,1.0,lambda y:np.sin(PI2*(1800+500*np.sign(np.sin(PI2*18*y)))*y))]
        for a,b,f in k: q=(x>=a)&(x<b); s[q]=f(x[q])*.5
        q=x>=1.0; s[q]=.5*modem(d)[q]*1.6; return edge(s,.01,.05)
    m.put(scr(1.4),1.0,.42); b=2.4
    for i in range(7): m.put(click(),b+.3+i*.34,.55); m.put(tone([1200 if i%3 else 900],.03),b+.3+i*.34,.2)
    m.put(scr(6.6),b+2.7,.2,.3); m.put(thud(90,.3,12),b+2.65,.8)
main('modem',[Shot(2.4,outside,l1),Shot(11.0,inside,l2)],sound,ws=.55)
