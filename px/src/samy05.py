from story import *
SM=dict(top='#2a2f3d',leg='#3a3a4a',hair='#17130f',style='spike',skin='#d8a070')
def hrt(k=1):
    m=mat('#ff4d6d',.4,.5)
    with at(k=k): [sph(e*.1,0,.08,.14,m,(1,.5,1)) for e in(-1,1)]; cyl(0,0,-.24,.02,.28,m,.2)
def S0(x):
    VS=[]
    for j,(a_,sp) in enumerate(((.4,GRAN),(1.35,KID))):
        g=act(x+a_,sp,y=-1.7,k=.43)
        with rig(x+a_,-1.9,1.62) as h: hrt(1.7)
        VS.append((g,h)); grp()
    a=act(x-.7,SM); deskpc(x+1.45,.3,0,w=1.5,k=3.6,scr='#8fc4ff')
    def u(t,i,v):
        for j,(g,h) in enumerate(VS):
            w=v-.5-j*2.4; on=i==2 and w>0; hh=w-.75; g.root.show(on); h.show(on and hh>0); g.set(t,x=2.6*(1-ease(w/.6)) if on else 0,mood='smile',look=(-.8,.5) if hh<0 else (0,0),walk=4 if 0<w<.6 else 0,L=(20,14,20) if hh<0 else (150,20,20),R=(20,14,20) if hh<0 else (150,20,20),z=hop(t,3,.12) if hh>0 else 0,seed=j+5); h.set(0,0,.08*math.sin(t*4+j),k=boing(hh,.35)*min(1,max(.01,hh/.12)))
        a.set(t,mood='sad' if i==0 else 'smug',look=(.6,.2) if i else (0,-.2),L=(20,14,20),R=(140,14,30) if i==1 else (60+12*math.sin(t*36),0,40) if i==2 else (20,14,20))
    return u
def S1(x):
    sp=[KID,RED,GRAN,BOSS,COP,dict(top='#c85a7a',hair='#7a3a20',style='long',skin='#e8b590'),dict(top='#4aa06a',hair='#1d1a22',style='mohawk',skin='#a8714c'),dict(top='#3a8a9a',hair='#c9ced4',style='bald',skin='#c98d63'),dict(top='#e07a3a',hair='#f0c04a',style='spike'),dict(top='#8a5a8a',hair='#5a3018',style='bun',skin='#f0c6a6')]
    A=[]; P=[(0,-1.9),(-1.15,-1.3),(1.15,-1.3),(-1.9,-.3),(-.62,-.3),(.62,-.3),(1.9,-.3),(-1.2,.8),(0,.8),(1.2,.8)]
    [box(x,y,0,6,1.0,h,mat('#4a4a7a',.7),.03) for y,h in((-.25,.7),(.85,1.6))]
    for j,(a,b) in enumerate(P): A.append(act(x+a,sp[j],y=b,z=0 if j<3 else .7 if j<7 else 1.6,k=.72))
    grp(); H=[]
    for j,(a,b) in enumerate(P):
        with rig(x+a,b-.3,(0 if j<3 else .7 if j<7 else 1.6)+2.75) as h: [sph(e*.1,0,.08,.14,mat('#ff4d6d',.4,.6),(1,.5,1)) for e in(-1,1)]; cyl(0,0,-.24,.02,.28,mat('#ff4d6d',.4,.6),.2)
        H.append(h)
    def u(t,i,v):
        n=[1,1,1,1+int(v*3.4),10,10,10,10,10][min(i,8)]
        for j,(a,h) in enumerate(zip(A,H)): on=j<n; a.root.show(on); h.show(on); a.set(t,mood='smile',look=(0,0),L=(150,20,20),R=(150,20,20),z=hop(t+j*.13,2.5,.12),seed=j); h.set(0,0,.1*math.sin(t*4+j),k=1.1)
    return u
def S2(x):
    a=act(x,SM,k=1.1); r=random.Random(9); HT=[]
    for j in range(64):
        q=j/64; X=r.uniform(-1.9,1.9); Y=-1.5+r.uniform(-.25,.25) if j%3 else .3; Z=.25+q*1.75+r.uniform(0,.2)
        with rig(x+X,Y,Z) as h: hrt(1.7)
        HT.append((h,.15+q*2.5,r.uniform(-25,25))); grp()
    with rig(x+.98,-1.45,-.35) as b_: box(0,0,1.9,.6,.45,1.0,mat('#e8c98a',.6),.1); sph(0,0,3.05,.3,mat('#6a9a3a',.7),(1,.8,.4))
    def u(t,i,v):
        for h,t0,ro in HT: w=v-t0; h.show(i==5 and w>0); d=max(0,1-w/.45); h.set(0,0,6*d*d,ry=ro)
        a.set(t,mood='smile' if i==4 else 'fear',look=(.7,-.2) if i==4 else (0,0),wide=1 if i==4 else 1.2,R=(85,15,30) if i==4 else (150,20,20),L=(20,14,20) if i==4 else (150,20,20)); b_.show(i==4)
    return u
def S3(x):
    a=act(x-.4,SM); c1=act(x+1.35,BOSS,y=.2); c2=act(x-1.9,dict(BOSS,skin='#e8b590',glasses='#0c0c10'),y=.2)
    def u(t,i,v): a.set(t,mood='fear' if i<7 else 'smile',look=(.7,0) if i<7 else (0,0),L=(150,20,20) if i<7 else (20,14,20),R=(150,20,20) if i<7 else (150,20,20)); c1.set(t,mood='mad' if i<7 else 'flat',look=(-.7,0)); c2.set(t,mood='mad' if i<7 else 'flat',look=(.7,0))
    return u
Story('samy05',['1,000,000 FRIENDS','IN 20 HOURS'],(0,),["In 2005, a guy named Samy wanted more friends.","So he wrote a tiny piece of code on his profile.","If you visited it, you became his friend. And your page did the same to everyone else.","One became two. Two became ten.","He went out for a burrito.","He came back to almost one million friend requests.","The whole site had to shut down.","The Secret Service came. He got three years of probation. Now he does security.","Full game and free demo on itch dot io."],[S0,S1,S2,S3],[0,0,0,1,2,2,1,3,3],[('neon2',0,20,.17)],gaps=[.2,.2,.3,.35,.5,.4,.35,.25,0],walls=['#5a4a8a','#3a5a9a','#d99a5a','#6a6a7a'],cams={3:(2.35,6.8),6:(2.35,6.8)},
 lab2=cap2(l3=('BUT MOST OF ALL,','SAMY IS MY HERO')),sfx=lambda m,T:([popsfx(m,T[3]+j/3.4,300*2**(j/12),.3) for j in range(9)],m.put(nz(.1,900,5000)*ex(.1,40),T[4]+.9,.6),sting(m,T[5]+.3),[popsfx(m,T[2]+1.25+j*2.4,500+120*j,.35) for j in(0,1)],[popsfx(m,T[5]+.6+j*.08,300+12*j,.14) for j in range(31)],m.put(siren(1.8),T[7],.1))).go()
