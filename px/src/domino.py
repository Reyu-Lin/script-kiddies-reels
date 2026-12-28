from play import *
COL=['#2f6bff','#e04d8a','#ffb02e','#35b56a','#8d55b8','#e0563a']; T0=1.35; DT=.105; GAP=.3
def P_():
    P=[]
    for row in range(3):
        d=1 if row%2==0 else -1
        for i in range(11): P.append((-1.95*d+i*.39*d,6.35-row*1.5,d,T0+(row*11+i)*DT+row*GAP))
    return P
P=P_(); END=P[-1][3]+.55
def build():
    basement('#4f8f8a','#7a4d38'); warm(1.0); R=[]
    for row in range(3): box(0 if row<2 else -.22,.1,6.25-row*1.5,4.75 if row<2 else 4.3,1.1,.1,mat('#7a4d2e',.5,bump=3),.02); grp()
    for i,(x,z,d,t) in enumerate(P):
        with rig(x+.045*d,0,z) as r:
            c=COL[i%6]; box(-.045*d,0,0,.09,.8,1.0,mat(c,.4),.02); box(-.045*d-.05,0,.08,.012,.56,.5,'#f7f3ea',0); box(-.045*d,-.405,.1,.05,.012,.45,'#f7f3ea',0); box(-.045*d,-.405,.68,.05,.012,.26,mat('#c9ced4',.3,0,.5),0)
        R.append(r); grp()
    box(0,.2,-.02,4.6,1.8,.12,'#5a3826',.03); C,cf=c_crt(-.65,.3,.1,k=.9); grp(); box(1.75,.2,.1,.95,1.4,1.95,mat('#d9cfb8',.5),.08); box(1.75,-.52,1.5,.7,.04,.16,'#8f866f',.02); grp()
    with rig(1.95,0,2.05) as bt: cyl(0,0,0,.26,.2,mat('#e0364a',.4,.3),bev=.04)
    grp()
    with rig(1.75,-.52,1.05) as led: sph(0,0,0,.08,mat('#5dff8a',.4,5),(1,.4,1))
    grp()
    with rig(-2.75,-.1,6.9) as h:
        with at(m=Matrix.Translation((-.62,-.1,0))@Euler((math.radians(0),math.radians(90),0)).to_matrix().to_4x4()@Matrix.Scale(.72,4)): hand(curl=(.05,.9,.95,1),thumb=.7)
    def upd(t):
        rw=t>END+2.6; b=ease(seg(t,END+2.6,END+4.0)); 
        cam((1.0,-19,5.2),(0,0,4.2),9.2)
        for i,((x,z,d,t0),r) in enumerate(zip(P,R)):
            u=seg(t,t0,t0+.34); a=78*u**1.7; dz=dx=0
            if i%11==10:
                a=0; v=t-t0
                if v>0: q=min(1,v/.42); a=100*q; dx=.42*q*d; dz=-1.5*q*q if i<32 else 0
                if i==32 and v>0: q=min(1,v/.5); dx=0; a=0; dx=.12*min(1,q*3); dz=(-1.13 if t>END-.05 else -1.0)*q*q; 
            if rw: a*=1-b; dx*=1-b; dz*=1-b
            r.set(dx,0,dz,ry=a*(1 if d>0 else -1))
        h.set(.42*ease(seg(t,.5,1.15))-.9*ease(seg(t,1.5,2.2))-.5*(1-ease(seg(t,0,.4)))+(.9*b if rw else 0),0,0)
        on=END<t<END+3.3; C.on.show(on); C.off.show(not on); led.show(on); bt.set(0,0,-.13 if t>END-.05 and not rw else 0)
        cf.set((0,0) if on else (.3,1),'smile' if on else 'flat',.6 if END<t<END+.7 else 0,(not on) or blinks(t)); C.set(0,0,hop(t-END,3,.12)/1 if END<t<END+1 else 0)
    return upd
def lab(d,t,p):
    if t<3.2: title(d,['33 FLOPPY DISKS','1 POWER BUTTON'],30,{1:YE})
    if END<t<END+2.4: title(d,['IT BOOTS'],30,{0:YE},F24)
def sound(m):
    m.music('oficina4',0,6,.13)
    for i,(x,z,d,t) in enumerate(P): m.put(thud(230+9*(i%11),.07,45),t+.1,.75,x/2.4); m.put(click(),t+.1,.75,x/2.4); m.put(tone([520*2**((i%11)/12*1.2+i//11*.25)],.12,18),t+.1,.12,x/2.4)
    m.put(thud(90,.3,12),END-.05,1.1); m.put(click(),END-.02,1.2)
    for i,f in enumerate((523,659,784,1047)): m.put(tone([f,f*2],.4,5),END+i*.09,.4)
    d=1.4; m.put(edge(nz(d,800,5000)*(np.sin(PI2*22*tt(d))>0)*np.linspace(.2,1,int(d*44100)),.02,.05),END+2.6,.16)
import px; ENDY[0]=30
if __name__=='__main__': main('domino',[Shot(round((END+4.1)*12)/12,build,lab)],sound,ws=.55)
