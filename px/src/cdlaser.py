from how import *
def outside():
    basement('#4a5a86','#7a4d38'); warm(1.1); box(0,.4,.4,9,3,.16,mat('#8a5a38',.5,bump=3),.04); grp(); box(0,.9,.56,4.4,2.4,4.6,mat('#d9cfb8',.5),.14); box(0,-.35,3.4,3.9,.1,1.0,mat('#cfc4a8',.5),.05); [box(0,-.33,1.0+i*.34,3.4,.06,.12,'#b3a98f',.02) for i in range(5)]; box(1.5,-.42,3.55,.4,.1,.16,mat('#efe7d4',.4),.03); grp()
    with rig(0,-.4,3.75) as tr:
        box(0,.0,0,3.2,2.6,.14,mat('#efe7d4',.45),.04); grp(); disc(.14,-0.0)
    def upd(t): cam((1.6,-15,8.0),(0,-.6,3.0),6.6-.4*ease(t/2.4)); u=ease(seg(t,.9,1.9)); tr.set(0,-1.35*(1-u)+1.35*u,0)
    return upd
def disc(z,y):
    cyl(0,y,z,1.18,.05,mat('#e6eaf2',.12,0,.55),n=64,bev=.01); [tube([(r*math.cos(a),y+r*math.sin(a),z+.055) for a in[i*6.283/40 for i in range(40)]],.02,mat(c,.25,.35),cyclic=True) for r,c in((.5,'#ff8ad8'),(.66,'#8ab4ff'),(.82,'#7dffc8'),(.98,'#ffe07a'))]; cyl(0,y,z+.02,.36,.05,mat('#c9ced4',.3)); cyl(0,y,z+.03,.16,.06,mat('#17181d'))
def inside():
    "side view: the disc is the big slab on top with pits underneath; laser from below"
    cut('#2f3a5a',8.8,4.7,'#8a93a8'); BIT='0110100111010010110100'
    with rig() as S_:
        for k in(0,1):
            for i,c in enumerate(BIT):
                x=i*.62+k*len(BIT)*.62; box(x,-.1,1.7,.62,.9,1.0,mat('#c9d4ee',.25,0,.3),0); 
                if c=='1': box(x,-.1,1.35,.62,.9,.36,mat('#c9d4ee',.25,0,.3),0)
    grp(); box(0,-.1,2.68,9,.95,.24,mat('#ff8ad8',.4,.2),0) if 0 else None
    with rig(0,-.2,-3.6) as lz: box(0,.1,0,1.5,.9,1.0,mat('#22283a',.4),.08); cyl(0,.1,1.0,.36,.3,mat('#c9ced4',.3,0,.5)); grp()
    f=Face(0,-.42,-3.08,.55); grp(); cyl(0,-.1,-1.6,.95,.18,mat('#9ad8ff',.1,.3),bev=.08); grp()
    with rig(1.55,-.2,-1.0) as sn: box(0,0,0,.7,.7,.7,mat('#ffcf3a',.4),.06)
    grp(); B=[]; R_=[]
    for i in range(18):
        with rig() as b: sph(0,-.3,0,.1,mat('#ff3a4a',.4,5))
        B.append(b)
    for i in range(12):
        with rig() as b: sph(0,-.3,0,.09,mat('#ff9aa4',.4,3))
        R_.append(b)
    grp(); O=[]
    for i in range(9):
        with rig(-1.75+i*.44,-.5,-.3) as o0: pass
        O.append(o0)
    warm(1.05)
    def upd(t):
        cam((.7,-17,1.0),(0,0,.0),8.7); sp=.9 if t<6.4 else 7.0; x=t*sp if t<6.4 else 6.4*.9+(t-6.4)*7; per=len(BIT)*.62; S_.set(-4.2-(x%per)); i=int(((4.2+(x%per))/.62)+.5)%len(BIT); one=BIT[i]=='1'
        top=1.35 if one else 1.7
        for k,b in enumerate(B): u=((k/18)+t*1.6)%1; z=-2.4+(top+2.4)*u; w=.0 if z<-1.5 else 0; b.set(w,0,z)
        for k,b in enumerate(R_): u=((k/12)+t*1.6)%1; b.show(not one and t>.3); b.set(1.55*u,0,top-(top+.35)*u)
        sn.set(k=1.15 if not one else 1); f.set((0,.8),'smile',0,blinks(t)); upd.pts={'l':(-.4,-.5,-2.5),'p':(-.6,-.6,1.4),'s':(1.6,-.6,-.4)}; upd.one=one
    return upd
def l1(d,t,p): title(d,['HOW A CD','STORES A SONG'],34,{1:YE})
def l2(d,t,p): L(d,t,p,[(.2,1.8,96,34,'A TINY LASER','LOOKS UP','l'),(1.9,4.0,110,34,'THE DISC IS FULL OF BUMPS','THINNER THAN A HAIR','p'),(4.1,6.3,160,34,'FLAT: LIGHT COMES BACK','BUMP: IT DOES NOT','s'),(6.5,8.4,135,34,'4 MILLION BITS','EVERY 3 SECONDS',None),(8.5,11,135,34,'ONE SCRATCH AND','THE SONG GOES SONG GOES SONG',None)])
def sound(m):
    m.music('neon3',0,8,.13); m.put(edge(nz(.9,300,2600)*(.6+.4*np.sin(PI2*40*tt(.9))),.05,.05),.95,.2); m.put(click(),1.9,1.); b=2.4
    x=tt(6.4); m.put(edge(np.sin(PI2*(180*x+22*x*x)),.3,.1),b,.05); [m.put(tone([1400 if i%3 else 1000],.04,20),b+1.5+i*.31,.22) for i in range(16)]; x=tt(4.2); m.put(edge(nz(4.2,2000,8000)*.4+.3*np.sin(PI2*620*x),.1,.2),b+6.4,.07)
    for k in range(6): [m.put(tone([f,f*1.5],.13,6),b+8.6+k*.36+i*.09,.25) for i,f in enumerate((523,659,784))]
if __name__=='__main__': main('cdlaser',[Shot(2.4,outside,l1),Shot(10.8,inside,l2)],sound,ws=.55)
