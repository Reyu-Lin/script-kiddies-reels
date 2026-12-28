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
    L=machine(x); a=act(x-.98,SCI,k=.98); b=act(x+.98,SC2,k=.98)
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
        with rig(-.2,-.36,-.0) as tp: box(0,0,-.12,1.9,.02,.24,mat('#fff6c8',.4),0)
        grp()
        with rig(.75,-.42,-.0) as hd:
            with at(m=Matrix.Translation((.55,-.15,-.75))@Euler((math.radians(-10),math.radians(-28),0)).to_matrix().to_4x4()@Matrix.Scale(.95,4)): hand(skin='#e8b590',sleeve='#f1ece0',curl=(.3,.45,.55,.65),thumb=.5)
        grp(); W_=[]
        for j,(w,wx,wz) in enumerate((('First',-.98,1.04),('actual',-.2,1.04),('case',.55,1.04),('of',-1.12,.66),('bug',-.62,.66),('being',.08,.66),('found',.85,.66))):
            with rig(wx,-.16,wz) as q: text(w,0,0,0,.37,mat('#26365a',.7))
            W_.append((q,wx,wz)); grp()
        with rig(0,-.3,0) as pe: limb([(0,0,0),(.12,-.05,.2)],.03,mat('#22262f',.5)); limb([(.12,-.05,.2),(.75,-.3,1.2)],.07,mat('#ffcf3a',.5))
    def u(t,i,v):
        a=ease(seg(v,1.9,2.5)) if i==5 else 1; b=ease(seg(v,2.75,3.2)) if i==5 else 1; tp.show(a>0); tp.set(2.4*(1-a),-.1*(1-a),0); hd.show(i==5 and 0<a and b<1); hd.set(2.4*(1-a)+3*b,0,-1.2*b)
        f.set((.9,0) if a<1 else (-.3,.9) if i==6 else (0,0),'fear' if a<1 else 'flat',.35 if a<.99 and i==5 else 0,blinks(t)); g=(14 if a<1 else 4)*math.sin(t*(12 if a<1 else 3)); l.set(ry=g); r.set(ry=-g)
        n=(v-.9)/.36 if i==6 else -1; [q[0].show(n>j) for j,q in enumerate(W_)]; k=int(max(0,min(6,n))); fr=max(0,min(1,n-k)); pe.show(i==6 and 0<=n<7.4); pe.set(W_[k][1]-.3+.6*fr,0,W_[k][2]-.05+.1*abs(math.sin(t*22)))
    return u
def Mu(x):
    frame(x,2.0,2.95,2.3,1.9,'#d9a63b'); box(x,1.86,3.1,1.95,.06,1.55,mat('#f7f0dc',.7),.01); grp()
    with rig(x,1.7,3.85) as m_: R,l,r,f=mth(1.15)
    a=act(x-.85,KID,y=-.6,k=.8); b=act(x+.85,dict(top='#d9a63b',leg='#6a4a78',hair='#7a3a20',style='long',skin='#f0c6a6'),y=-.6,k=.8)
    area(x,-1.5,6.4,1.4,260,'#fff0c0',(x,1.8,3.7))
    def u(t,i,v):
        f.set((0,0),'smug',0,blinks(t)); l.set(ry=3*math.sin(t*3)); r.set(ry=-3*math.sin(t*3)); w=v>2.0 or i==8
        a.set(t,mood='smile' if not w else 'sad',look=(.3,1) if not w else (0,-.7),L=(150,16,10) if not w else (10,14,10),R=(150,16,10) if not w else (10,14,10),z=hop(t,3,.12) if not w else 0,seed=1); b.set(t,mood='smile',look=(-.3,1) if not w else (-.9,0),R=(20,14,20) if not w else (70,-10,60),seed=2)
    return u
Story('moth',['THE FIRST BUG','WAS A REAL BUG'],(1,),["In 1947, a computer filled a whole room.","One day, it stopped working. Nobody knew why.","They checked the code. They checked the wires.","Then they found him.","A moth. Stuck inside the machine.","So they did what scientists do. They taped him into the notebook.","And they wrote: first actual case of bug being found.","He is now in a museum. Your bugs are not that famous.","Full game and free demo on itch dot io."],[A,Bk,Bo,Mu],[0,0,0,1,1,2,2,3,3],[('oficina2',0,20,.16)],gaps=[.25,.2,.35,.35,.35,.25,.35,.2,0],walls=['#5a6a7a','#3a4a3a','#8a7a5a','#7a3a4a'],cams={3:(3.1,5.4),4:(3.1,4.8),5:(2.9,5.6),6:(2.9,5.4),7:(2.85,6.4),8:(2.6,6.4)},
 lab2=cap2(l0=('HARVARD, 1947',),l6=('SEPTEMBER 9, 1947','15:45')),sfx=lambda m,T:(m.put(edge(nz(T[1],200,1800)*(np.sin(PI2*7*tt(T[1]))>0),.1,.02),0,.05),m.put(click(),T[1],1.3),m.put(thud(60,.6,6),T[1],1),popsfx(m,T[3],500),m.put(edge(nz(.4,1500,6000),.05,.1),T[5]+2.1,.35),[m.put(edge(nz(.22,1800,6500),.03,.08),T[6]+.92+j*.36,.2) for j in range(7)])).go()
