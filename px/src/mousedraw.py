from play import *
# the cursor draws a wobbly line on a big screen; the mouse guesses; it is a police car
P=[(-1.7,.35),(-1.7,.85),(-1.05,.95),(-.7,1.5),(.65,1.5),(1.0,.95),(1.7,.85),(1.7,.35),(1.35,.35),(1.25,.08),(.95,-.02),(.65,.08),(.55,.35),(-.55,.35),(-.65,.08),(-.95,-.02),(-1.25,.08),(-1.35,.35),(-1.7,.35)]
Q=[(-.25,1.5),(-.25,1.78),(.25,1.78),(.25,1.5)]
def dens(P,n):
    L=[0]; 
    for a,b in zip(P,P[1:]): L.append(L[-1]+math.dist(a,b))
    o=[]
    for i in range(n):
        s=L[-1]*i/(n-1); k=max(j for j in range(len(L)-1) if L[j]<=s+1e-9); u=(s-L[k])/(L[k+1]-L[k]); o.append((P[k][0]+(P[k+1][0]-P[k][0])*u,P[k][1]+(P[k+1][1]-P[k][1])*u))
    return o
D1=dens(P,84); D2=dens(Q,14); T0,T1,T2=1.2,7.6,8.7
def build():
    basement('#4f7a9a','#7a4d38'); warm(1.05); box(0,.6,2.35,5.0,1.0,3.9,mat('#d9cfb8',.5),.16); box(0,.05,2.7,4.5,.1,3.2,mat('#f4f7fa',.4,.5),.05); box(0,-.3,0,6,2.6,1.5,mat('#8a5a38',.5,bump=3),.05); box(0,.4,1.5,1.6,1.0,.9,mat('#d9cfb8',.5),.08); grp()
    dots=[]
    for i,(x,z) in enumerate(D1+D2):
        with rig(x*1.05,-.04,z*1.25+3.2) as d: cyl(0,0,-.03,.075,.05,mat('#17181d',.6),rot=(90,0,0),n=12)
        dots.append(d)
    grp(); LG=[]
    for e,c in((-1,'#ff2a3a'),(1,'#2a6bff')):
        with rig(e*.14,-.1,1.64*1.25+3.2) as l: box(0,0,-.13,.24,.05,.26,mat(c,.4,4),.02)
        LG.append(l)
    grp()
    with rig(0,-.2,0) as cu: tube([(0,0,0),(.0,0,-.42),(.1,0,-.32),(.18,0,-.5),(.26,0,-.46),(.18,0,-.28),(.32,0,-.28),(0,0,0)],.035,mat('#17130f'),smooth=False)
    grp(); M_,mf=c_mouse(-.95,-1.5,1.5,k=.92); Fl,ff=c_floppy(1.15,-1.35,1.5,k=.62); point(-1.5,-2,4,.01,'#fff'); 
    with rig() as rl: point(-1.2,-2.4,4.2,900,'#ff2a2a',.3)
    with rig() as bl: point(1.2,-2.4,4.2,900,'#2a5aff',.3)
    def upd(t):
        cam((.8,-19,5.6),(0,0,3.35),8.6-.35*ease(t/9)); n=int(len(D1)*seg(t,T0,T1)); m=int(len(D2)*seg(t,T1+.35,T2)); al=t>T2+.1
        for i,d in enumerate(dots): d.show(i<n if i<len(D1) else i-len(D1)<m)
        pt=(D1[max(0,min(len(D1)-1,n))] if t<T1+.2 else D2[max(0,min(len(D2)-1,m))]); cu.set(pt[0]*1.05+.04,0,pt[1]*1.25+3.2-.04); f=int(t*6)%2; LG[0].show(al and f==0); LG[1].show(al and f==1); rl.show(al and f==0); bl.show(al and f==1)
        look=(max(-1,min(1,(pt[0]+.9)*.6)),.9); M_.set(*(shake(t,.05) if al else (0,0,0)),sz=boing(t-T2-.1,.25) if al else 1); mf.set(look if not al else (0,0),'flat' if t<3 else 'smile' if t<T2 else 'fear',.9 if al else 0,blinks(t) and not al,1.2 if al else 1); ff.set((-look[0]*.3-.4,.9) if not al else (0,0),'flat' if t<T2 else 'fear',.9 if al else 0,blinks(t,2) and not al,1.2 if al else 1); Fl.set(*(shake(t+1,.05) if al else (0,0,0)))
        upd.pts={'m':(-.95,-1.9,2.85),'f':(1.15,-1.6,3.1)}
    return upd
def lab(d,t,p):
    if t<2.0: title(d,['THE MOUSE IS','DRAWING SOMETHING'],16,{1:YE})
    for a,b,k,s in((2.1,3.5,'m','A HAT?'),(3.6,5.0,'f','A BATHTUB.'),(5.1,6.5,'m','A SHOE!'),(6.6,8.0,'f','A FANCY SHOE.')):
        if a<t<b: x,y=p[k]; bubble(d,x,y-30,[s],(x,y+2),u=(t-a)/.4)
    if t>T2+.3 and t<T2+2: txt(d,(W/2,30),'IT IS THE POLICE',F16,YE,ow=2)
def sound(m):
    m.music('sotano2',0,4,.17,T2); d=T1-T0; x=tt(d); m.put(edge(nz(d,1800,6000)*(.4+.6*np.abs(np.sin(PI2*3.2*x))),.02,.05),T0,.07); m.put(edge(nz(.9,1800,6000),.02,.05),T1+.35,.07)
    for a,f in((2.1,420),(3.6,300),(5.1,420),(6.6,300)): blip(m,a,4,f,.4,int(a*9))
    sting(m,T2+.05); m.put(siren(2.6),T2+.1,.3)
ENDY[0]=20
main('mousedraw',[Shot(T2+2.9,build,lab)],sound,ws=.5)
