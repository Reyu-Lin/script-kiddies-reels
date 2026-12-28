from play import *
SKU=['01111110','11111111','10011001','10011001','11100111','01111110','01011010']
N=54
def sheet(s=1):
    box(0,0,0,1.0,.02,1.25,'#f7f3ea',0)
    for i,l in enumerate(SKU):
        for j,c in enumerate(l):
            if c=='1': box(-.36+j*.103,-.018,.98-i*.115-.05,.1,.012,.112,'#1a1420',0)
def build():
    basement('#6f9ab0','#8a6a50'); warm(1.05); window(1.45,2.05,3.5,1.4,1.5,'#7ab0e0'); box(0,.7,0,3.0,1.7,1.5,mat('#6a7a8a',.6),.05); grp()
    with rig(0,.6,1.5) as pr:
        box(0,0,0,2.5,1.5,1.15,mat('#d9cfb8',.5),.12); box(0,-.3,1.1,2.0,.7,.2,mat('#3a3f4b',.4),.05); box(0,-.78,.1,1.3,.08,.1,'#1a1712',.02); grp(); pf=Face(0,-.78,.68,.72)
    grp(); Mo,mo=c_mouse(-1.4,-1.7,0,k=.85); Fl,ff=c_floppy(1.25,-1.6,0,k=.85); grp(); r=random.Random(8); S_=[]
    with rig(1.9,1.2,.3) as pg: pass
    for i in range(N):
        with rig() as s: sheet()
        tx=r.uniform(-2.1,2.1); ty=r.uniform(-3.0,-1.0); S_.append((s,2.0+i*.17 if i<8 else 3.36+(i-8)*.105,tx,ty,r.uniform(-40,40),.03+i*.052*(1-abs(tx)/3.6),r.uniform(0,6))); grp()
    def upd(t):
        cam((.9,-19,5.0),(0,0,2.75-.0*t),8.2-.3*ease(t/10)); go=t>1.9; stop=False
        pr.set(*(shake(t,.035) if go else (0,0,0))); pf.set((0,-.6) if t<1.9 else (0,0) if t<6.4 else (1,0),'flat' if t<1 else 'smug',0 if not go else .3+.5*(int(t*10)%2),blinks(t) and not go,1.05 if go else 1)
        pull=5.2<t<6.4
        Mo.set(0,0,hop(t,3,.15) if 2.4<t<5 else 0,rz=20); mo.set((.6,.6) if t<7.4 else (0,1),'smile' if t<2.0 else 'fear',0 if t<2.4 else .7,False,1 if t<2.4 else 1.15)
        Fl.set(-.0,.0,0 if t<5 else hop(t,3,.1)*(t<7),rz=-20); ff.set((-.6,.6),'smile' if t<2 else 'fear' if t<5.0 else 'mad' if t<6.4 else 'fear',0 if t<2.4 else .5,False)
        for i,(s,t0,tx,ty,a,z,ph) in enumerate(S_):
            v=t-t0; s.show(v>0)
            if v>0:
                if v<.12: s.set(0,-.35,1.6-.9*(v/.12)*0-.0,rx=-10)
                q=min(1,v/1.0); zz=1.62+1.2*q-(1.62+1.2-z)*q*q if q<1 else z; s.set(tx*q+.12*math.sin(v*7+ph)*(1-q),-.35+(ty+.35)*q,zz,rx=-88*ease(q*1.1) if q<1 else -88,rz=a*q)
        upd.pts={'p':(0,-.3,2.7)}
    return upd
def lab(d,t,p):
    if t<1.9: title(d,['PLEASE PRINT','MY HOMEWORK'],34,{1:YE})
    if 5.0<t<6.3: tag(d,135,40,'FLOPPY PULLED THE PLUG',None,None,seg(t,5.0,5.3))
    if 6.5<t<8.4: tag(d,135,40,'IT IS NOT PLUGGED IN','IT NEVER WAS',None,seg(t,6.5,7.1))
def sound(m):
    m.music('oficina2',0,20,.16,5.0); m.music('tension',5.2,2,.22)
    def zip_(d): x=tt(d); return edge(np.sin(PI2*340*x)*.4+np.sign(np.sin(PI2*510*x))*.2+.5*nz(d,900,5200)*(np.sin(PI2*85*x)>0),.01,.03)
    m.put(click(),.9,.9); t=1.95
    while t<11: d=.17 if t<3.36 else .095; m.put(zip_(d*.8),t,.32); t+=d if t>=3.36 else .17
    for i in range(20): m.put(edge(nz(.12,1500,7000),.02,.07),3+i*.4,.12)
    m.put(click(),5.6,1.2); m.put(thud(120,.2,14),5.6,.8); sting(m,6.6)
ENDY[0]=30
main('skulls',[Shot(11.0,build,lab)],sound,ws=.55)
