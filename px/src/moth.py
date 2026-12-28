from story import *
SCI=dict(top='#f1ece0',leg='#4a4a5a',hair='#3a2518',style='short',skin='#e8b590',glasses='#2a2f3a'); SC2=dict(top='#f1ece0',leg='#5a3a4a',hair='#8a5a30',style='bun',skin='#f0c6a6')
def mth(k=1):
    b=mat('#c9a56a',.8); 
    with rig(0,0,0,0,k) as R:
        with rig() as L_: sph(-.42,0,.05,.42,b,(1,.12,.8),rot=(0,20,0)); sph(-.45,-.05,.1,.13,mat('#6a4228'),(1,.3,1))
        with rig() as R_: sph(.42,0,.05,.42,b,(1,.12,.8),rot=(0,-20,0)); sph(.45,-.05,.1,.13,mat('#6a4228'),(1,.3,1))
        grp(); sph(0,-.05,0,.2,mat('#8a6a4a',.8),(.8,.8,1.6)); f=Face(0,-.2,.2,.3); [tube([(e*.05,-.05,.3),(e*.2,-.08,.6)],.02,mat(INK)) for e in(-1,1)]
    return R,L_,R_,f
def machine(x):
    for i in range(3): box(x-1.7+i*1.7,1.3,0,1.6,1.2,6.4,mat(['#6a7a6a','#5f6f60','#6a7a6a'][i],.5),.04)
    grp(); r=random.Random(3); L=[]
    for i in range(24):
        with rig(x-2.1+(i%6)*.82,.66,1.6+(i//6)*1.15) as q: sph(0,0,0,.14,mat(['#ffcf3a','#ff5a4a','#5dff8a'][i%3],.4,3),(1,.4,1))
        L.append(q)
    return L
def A(x):
    L=machine(x); a=act(x-1.1,SCI); b=act(x+1.1,SC2)
    def u(t,i,v):
        dead=i>=1; [q.show((int(t*5)*7+j*3)%4!=0 and not dead) for j,q in enumerate(L)]
        a.set(t,mood='smile' if not dead else 'fear',look=(.4,.6) if not dead else (.7,.5),L=(20,14,20) if not dead else (130,20,40),R=(20,14,20) if not dead else (130,20,40),seed=1); b.set(t,mood='smile' if not dead else 'mad',look=(-.4,.6),R=(20,14,20) if not dead else (110,-10,90),seed=2)
    return u
def Bk(x):
    box(x,.8,0,6,1.0,9,mat('#4a5a4a',.6),.05); [cyl(x-1.6+i*.8,.25,3.4+j*1.0,.3,.7,mat('#c98a4a',.35,.05,.5),rot=(0,0,0)) for i in range(5) for j in(-1.2,1.2)]; box(x,.2,2.75,3.8,.3,.12,mat('#e4e8ee',.25,0,.6),.02); box(x,.2,3.65,3.8,.3,.12,mat('#e4e8ee',.25,0,.6),.02); grp()
    with rig(x,-.35,3.1) as m_: R,l,r,f=mth(1.35)
    with rig(x+2.0,-.8,3.0) as tw: [limb([(0,0,e*.05),(-1.1,.2,e*.02+.0)],.05,mat('#c9ced4',.25,0,.7)) for e in(-1,1)]; limb([(0,0,0),(1.5,-.4,-1.0)],.3,mat('#f1ece0',.8)); sph(.1,0,0,.24,mat('#e8b590',.6))
    def u(t,i,v):
        w=22*math.sin(t*16); l.set(ry=w); r.set(ry=-w); f.set((0,0) if i<4 else (.9,0),'smile' if i<3 else 'fear',.0 if i<4 else .5,blinks(t)); u_=ease(v/.8) if i==4 else 0; tw.set(1.6*(1-u_)-.0,0,0); m_.set(*(shake(t,.02) if i==4 else (0,0,0)))
        if i<4: tw.set(3,0,0)
    return u
def Bo(x):
    box(x,-.3,1.0,5.4,2.6,.2,mat('#8a5a38',.5,bump=3),.04)
    with at(m=Matrix.Translation((x,-.2,2.75))@Euler((math.radians(-14),0,0)).to_matrix().to_4x4()):
        box(0,0,-1.5,4.1,.14,3.3,mat('#7a3a2a',.6),.05); box(0,-.08,-1.42,3.9,.06,3.1,mat('#f7f0dc',.7),.02); [box(-.2,-.12,1.3-i*.32,3.0,.01,.03,mat('#9ab0c8',.7),0) for i in range(8)]; grp()
        with rig(-.2,-.2,-.05): R,l,r,f=mth(.95)
        box(-.2,-.36,-.12,1.9,.02,.24,mat('#fff6c8',.4),0)
    def u(t,i,v): f.set((0,0),'flat' if i<6 else 'smug',0,blinks(t)); l.set(ry=4*math.sin(t*3)); r.set(ry=-4*math.sin(t*3))
    return u
Story('moth',['THE FIRST BUG','WAS A REAL BUG'],(1,),["In 1947, a computer filled a whole room.","One day, it stopped working. Nobody knew why.","They checked the code. They checked the wires.","Then they found him.","A moth. Stuck inside the machine.","So they did what scientists do. They taped him into the notebook.","And they wrote: first actual case of bug being found.","He is now in a museum. Your bugs are not that famous.","Full game and free demo on itch dot io."],[A,Bk,Bo],[0,0,0,1,1,2,2,2,2],('obra',4,0,.16) if 0 else [('obra',0,4,.16)],gaps=[.25,.2,.35,.35,.35,.25,.35,.2,0],walls=['#5a6a7a','#3a4a3a','#8a7a5a'],cams={3:(3.1,5.4),4:(3.1,4.8),5:(2.9,5.6),6:(2.9,5.4),7:(2.9,5.2),8:(2.7,5.6)},
 lab2=cap2(l0=('HARVARD, 1947',),l6=('SEPTEMBER 9, 1947','15:45')),sfx=lambda m,T:(m.put(edge(nz(T[1],200,1800)*(np.sin(PI2*7*tt(T[1]))>0),.1,.02),0,.05),m.put(click(),T[1],1.3),m.put(thud(60,.6,6),T[1],1),popsfx(m,T[3],500),m.put(edge(nz(.4,1500,6000),.05,.1),T[5]+2,.2))).go()
