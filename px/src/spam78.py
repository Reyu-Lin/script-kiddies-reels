from story import *
SAL=dict(top='#c9a56a',leg='#5a4a3a',hair='#5a3018',style='short',skin='#e8b590',tie='#d8322a')
def env(k=1):
    with at(k=k): box(0,0,0,1.0,.08,.66,mat('#f7f3ea',.5),.03); limb([(-.44,-.06,.6),(0,-.07,.28),(.44,-.06,.6)],.025,mat('#c9bfa4'))
def S0(x):
    a=act(x-.6,SAL,k=1.1); deskpc(x+1.6,.4,0,w=1.5,k=3.4,scr='#ffb84d'); grp(); E=[]
    for j in range(16):
        with rig() as e: env(.75)
        E.append(e)
    r=random.Random(2); P=[(r.uniform(-2.4,2.4),r.uniform(3.6,7.2)) for _ in E]
    def u(t,i,v):
        snd_=i==2; a.set(t,mood='smile' if i<2 else 'smug',look=(.6,.3) if i<2 else (0,0),R=(140,14,30) if i==1 else (80,20,20),L=(20,14,20)); 
        for j,(e,(px_,pz)) in enumerate(zip(E,P)): q=(v-.2-j*.07)/.6; e.show(snd_ and q>0); q=min(1,max(0,q)); e.set(x+1.6+(px_-1.6)*q,-1.0-.05*j,2.4+(pz-2.4)*q+math.sin(t*3+j)*.06,k=.4+.6*q,rz=0)
    return u
def S1(x):
    sp=[BOSS,RED,COP,dict(top='#4aa06a',hair='#1d1a22',style='bald',skin='#a8714c')]; A=[act(x-1.65+i*1.1,s,y=-.9 if i%2 else 0,z=0 if i%2 else .45,k=.85) for i,s in enumerate(sp)]; box(x,.3,0,6,.9,.45,mat('#4a4a6a',.7),.03)
    def u(t,i,v): [a.set(t,mood='mad',look=(0,0),L=(150,20,20+20*math.sin(t*9+j)),R=(150,20,20+20*math.cos(t*9+j)),talk=(int(t*4)+j)%2==0,seed=j) for j,a in enumerate(A)]
    return u
def S2(x):
    a=act(x,SAL,k=1.1,y=.2,z=.3); box(x,-.9,0,4.6,1.0,1.1,mat('#8a5a38',.5,bump=3),.04); C=[]
    for j in range(22):
        with rig(x-1.9+(j%8)*.54,-1.0+.0*j,1.1+(j//8)*.27) as c: box(0,0,0,.48,.32,.25,mat('#6fb27a',.6),.03); box(0,-.17,0,.12,.02,.25,'#f3ead0',0)
        C.append(c)
    def u(t,i,v): a.set(t,mood='smile' if i==4 else 'smug',look=(0,-.3) if i==4 else (0,0),L=(160,20,10) if i==4 else (75,0,75),R=(160,20,10) if i==4 else (75,0,75)); [c.show(i>4 or v>.15+j*.05) for j,c in enumerate(C)]
    return u
def S3(x):
    k_=act(x,KID,y=.3); E=[]; r=random.Random(5)
    for j in range(46):
        with rig(x+r.uniform(-2.5,2.5),-1.6+r.uniform(-.5,.9),.05+j*.075,r.uniform(-40,40)) as e: env(.8)
        E.append(e)
    def u(t,i,v): k_.set(t,mood='fear',wide=1.15,look=(0,.2),L=(160,20,10),R=(160,20,10)); [e.show(v>j*.045) for j,e in enumerate(E)]
    return u
Story('spam78',['THE FIRST SPAM','EMAIL EVER'],(1,),["In 1978, one salesman had an idea.","There was a new thing called email. Nobody was selling anything on it. Weird.","So he wrote one message, and he sent it to almost four hundred people.","They were furious. It was a military network.","But he sold about thirteen million dollars of computers.","And that is the whole problem. It worked.","So now you get this. Every day. Forever.","Full game and free demo on itch dot io."],[S0,S1,S2,S3],[0,0,0,1,2,2,3,3],[('oficina3',0,6,.17)],gaps=[.2,.2,.3,.3,.35,.45,.3,0],walls=['#c9864a','#6a4a5a','#4f7a6a','#4a5a8a'],
 lab2=cap2(l0=('MAY 3, 1978',),l4=('$13,000,000',)),sfx=lambda m,T:([popsfx(m,T[2]+.2+j*.07,400+20*j,.16) for j in range(16)],blip(m,T[3]+.1,20,200,.3,5),[m.put(tone([1900,2850],.15,16),T[4]+.15+j*.05,.14) for j in range(22)],[m.put(edge(nz(.08,900,5000),.01,.03),T[6]+j*.045,.2) for j in range(46)])).go()
