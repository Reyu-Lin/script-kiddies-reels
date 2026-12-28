from play import *
# Never wake the modem: everyone tiptoes past the sleeping modem; a key drops; it screams.
def build():
    basement('#2c3a6a','#3a3350'); area(-4,-6,8,4,1000,'#8fb0ff',(0,0,1.5)); area(4,-7,3,3,620,'#ffb878',(1,0,1.5)); window(1.45,2.05,3.7,1.1,1.3,'#2a4590'); sph(1.62,2.0,4.6,.2,mat('#fff3c8',.4,2.5),(1,.2,1)); grp()
    box(0,.6,0,2.7,1.5,1.5,mat('#6a4a38',.6,bump=3),.05); grp(); M_,mf=c_modem(-.1,.5,1.5,k=1.05); Fl,ff=c_floppy(0,-1.4,0,k=.8); Mo,mo=c_mouse(0,-1.9,0,k=.72); C_,cf=c_crt(0,-1.6,0,k=.62); grp(); K=[]
    with rig() as ky: box(0,0,0,.42,.42,.3,mat('#f1ead9',.4),.08); text('Z',0,-.23,.16,.3,'#22303f')
    grp()
    with rig() as rl: point(0,-3,4,2600,'#ff3a3a',.4)
    X=9.2
    def upd(t):
        wake=t>X; cam((.9,-19,4.4),(0,0,2.45),7.7-.4*ease(t/9)); lights(M_,t if wake else 0,wake)
        q=1+.045*math.sin(t*2.6); M_.set(*(shake(t,.07) if wake else (0,0,0)),sz=q if not wake else boing(t-X,.35),sx=2-q if not wake else 1); mf.set((0,0),'fear' if wake else 'flat',(.75+.25*(int(t*12)%2)) if wake else .12+.1*max(0,math.sin(t*2.6)),not wake,1.2 if wake else 1)
        rl.show(wake and int(t*6)%2==0)
        def walk(R,f,t0,x0,x1,d,seed):
            u=(t-t0)/d; x=x0+(x1-x0)*u; st=math.floor(u*9); k=(u*9)%1; x=x0+(x1-x0)*(st+ease(k))/9; R.show(0<u<1 or (wake and seed==9)); R.set(x,0,.22*math.sin(math.pi*k),rz=-28 if x1>x0 else 28,ry=6*math.sin(math.pi*k)); f.set((.9 if x1>x0 else -.9,.5),'fear',0,False); return x
        walk(Fl,ff,.2,-3.6,3.6,3.2,1); walk(Mo,mo,2.6,4.4,-4.4,3.2,2)
        if t<8.0: xx=walk(C_,cf,5.0,-4.6,.6,3.0,9) if t>5 else C_.show(False)
        else: C_.show(True); C_.set(.6,0,0,rz=-28 if t<8.5 else 0); cf.set((-.6,-1) if t<X else (-.3,1),'fear',0 if t<X else .7,False,1 if t<8.3 else 1.2)
        # the key falls off the keyboard monitor
        u=t-8.0; ky.show(u>0); z=1.5-5*u*u if u<.5 else .02+.35*abs(math.sin((u-.5)*9))*math.exp(-3*(u-.5)); ky.set(1.45 if u<.5 else 1.45+.2*min(1,u-.5),-2.0,z,ry=u*400 if u<.5 else 0)
        upd.pts={'m':(0,0,3.1)}
    return upd
def lab(d,t,p):
    if t<9.0: title(d,['NEVER WAKE','THE MODEM'],40,{1:YE})
    if t<9.2:
        x,y=p['m']; u=(t*.45)%1
        for i in range(3): v=(u+i/3)%1; txt(d,(x+34+16*v+4*math.sin(v*9),y+8-48*v),'Z',[F8,V16,F16][min(2,int(v*3))],(190,210,255))
def sound(m):
    d=9.2; x=tt(d); m.put(edge((nz(d,200,900)*np.clip(np.sin(PI2*x*2.6/6.283),0,1)),.1,.05),0,.12)
    for t0,n in((.2,9),(2.6,9),(5.0,9)): [m.put(thud(260+20*(i%2),.06,50),t0+(i+1)*3.2/9 if t0<5 else t0+(i+1)*3.0/9,.4) or m.put(tone([1200+80*(i%3)],.05,40),t0+(i+1)*3.2/9,.12) for i in range(n)]
    q=tt(.45); m.put(edge(np.sin(PI2*np.cumsum(np.linspace(1500,500,len(q)))/44100),.02,.02),8.05,.2); [m.put(click(),8.5+i*.33,1.2/(i+1)) for i in range(3)]
    y=tt(3.4); s=np.where(y<.3,np.sin(PI2*2100*y),np.where(y<.6,.5*np.sin(PI2*1300*y)+.5*np.sin(PI2*2250*y),.9*modem(3.4))); m.put(edge(s,.003,.05),9.2,.6); m.put(thud(60,.6,6),9.2,1.2)
ENDY[0]=50
main('quiet',[Shot(12.4,build,lab)],sound,ws=.3,world='#22305a')
