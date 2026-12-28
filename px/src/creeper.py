from story import *
def big(x,n=3):
    F_=[]
    for i in range(n):
        xx=x+(i-(n-1)/2)*1.9; box(xx,.9,0,1.7,1.3,4.6,mat('#3f6a7a',.5),.06); box(xx,.22,2.5,1.35,.06,1.4,mat('#1d2a30',.5),.04); [cyl(xx+e*.36,.15,3.2,.27,.08,mat('#c9ced4',.3,0,.4),rot=(90,0,0)) for e in(-1,1)]; grp()
    return F_
def crp(k=.8):
    m=mat('#5dbb4a',.5); sph(0,0,.62,.6,m,(1,.9,1)); [limb([(e*.3,.0,.25),(e*.5,-.1,.05)],.1,m) for e in(-1,1)]; grp(); [cyl(e*.25,0,1.1,.1,.3,m,.02) for e in(-1,1)]; grp(); return Face(0,-.55,.68,.75)
def rp():
    m=mat('#e0364a',.4); sph(0,0,.66,.64,m,(1,.9,1)); grp(); box(0,-.1,1.12,1.0,1.0,.16,mat('#22262f',.5),.05); box(0,-.1,1.25,.7,.7,.3,mat('#22262f',.5),.05); feet(.28,l=.1); grp(); f=Face(0,-.58,.62,.72); limb([(.6,-.1,.5),(1.0,-.3,.9),(1.0,-.3,2.0)],.06,mat('#c9a56a',.5)); tube([(1.0+.4*math.cos(a),-.3,2.4+.4*math.sin(a)) for a in[i*.4 for i in range(16)]],.05,mat('#c9ced4',.3),cyclic=True); return f
def S0(x):
    big(x)
    with rig(x,-1.2,0) as c:
        with at(k=1.25): f=crp()
    def u(t,i,v):
        g=.0; c.set(-3.2*(1-ease(seg(t,.4,1.4))) if i<1 else 0,0,hop(t,3,.25)); f.set((0,0),'smug' if i>=2 else 'smile',.5*(int(t*8)%2) if i==2 else 0,blinks(t))
    return u
def S1(x):
    big(x); 
    with rig(x,-1.2,0) as c: f=crp()
    with rig(x,-1.0,0) as c2: f2=rp()
    def u(t,i,v):
        a=t*1.5; X=lambda q:1.1*math.sin(q); vv=math.cos(a); c.set(X(a),0,hop(t,4,.25),rz=30*vv); f.set((.8*vv,0),'fear' if i>=4 else 'smug',.6,False)
        c2.show(i>=4); q=a-.62; c2.set(X(q),.35,hop(t+.1,4,.2),rz=30*math.cos(q)); f2.set((.8*math.cos(q),0),'mad',.3,False)
    return u
def S2(x):
    big(x)
    with rig(x,-1.2,0) as c2: f2=rp()
    with rig(x,-1.55,0) as c:
        with at(k=.62): f=crp()
    def u(t,i,v):
        z=hop(t,2,.12); c2.set(-.55,0,z); f2.set((.8,.7) if int(v/1.6)%2==0 else (0,0),'smug',0,blinks(t)); w=6*math.sin(t*5); c.set(.45+.05*math.sin(t*5),.12,1.98+z,ry=w); f.set((-.8,-.6) if int(v/1.6)%2==0 else (0,0),'smile',.5*(int(t*7)%2) if v%3.2>1.9 else 0,blinks(t,1))
    return u
Story('creeper',['THE FIRST VIRUS','WANTED TO PLAY'],(1,),["In 1971, a tiny program did something new.","It jumped from one computer to another.","And it left a message. I'm the creeper. Catch me if you can.","That was it. It broke nothing. It just wanted to play.","So somebody wrote a second program, to catch it.","They called it the Reaper.","And that is how antivirus was born. One guy, chasing his friend's joke.","Full game and free demo on itch dot io."],[S0,S1,S2],[0,1,0,1,1,1,2,2],[('sotano1',0,30,.17)],gaps=[.2,.25,.3,.3,.25,.45,.3,0],walls=['#6a5a4a','#5a5a7a','#6a5a4a'],capy=404,cams={i:(1.75,5.2) for i in range(8)},
 lab2=cap2(l0=('CAMBRIDGE, USA. 1971',),l2=("I'M THE CREEPER :",'CATCH ME IF YOU CAN')),sfx=lambda m,T:([popsfx(m,.5+i*.33,300+60*i,.25) for i in range(3)],[m.put(thud(180+30*(i%2),.08,30),T[3]+i*.17,.35) for i in range(36)],sting(m,T[5]+.1))).go()
