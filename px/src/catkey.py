from play import *
# the cat walks on the keyboard and hacks the bank
def kitty(c='#ff9a4a',b='#fff0dc'):
    m=mat(c,.75); w=mat(b,.75); R=None
    sph(0,0,.72,.62,m,(1.35,.85,.8)); L_=[]
    grp()
    for x,y in((-.5,-.25),(.5,-.25),(-.5,.25),(.5,.25)):
        with rig(x,y,.5) as l: limb([(0,0,0),(0,0,-.38)],.14,m); sph(0,-.05,-.42,.16,w)
        L_.append(l)
    grp()
    with rig(.85,-.12,1.25) as H:
        sph(0,0,0,.52,m,(1.1,.95,.95)); [cyl(e*.3,0,.32,.2,.38,m,.02,n=4,rot=(0,e*14,45)) for e in(-1,1)]; grp(); f=Face(.05,-.5,-.02,.62)
    grp()
    with rig(-.8,.05,.85) as T: tube([(0,0,0),(-.35,0,.15),(-.5,0,.6),(-.35,0,1.0)],.12,m)
    return L_,H,f,T
def s():
    basement('#4a6a8a','#5a4a42'); warm(1.05); box(0,-.1,0,6,2.6,1.4,mat('#8a5a38',.5,bump=3),.05); grp(); C,cf=c_crt(0,.55,1.42,k=1.05); grp()
    with rig(0,-1.0,1.42) as KB: box(0,0,0,3.9,.95,.16,mat('#d9cfb8',.5),.05); [box(-1.7+i*.31,-.28+j*.28,.16,.25,.22,.08,mat('#f7f3ea',.5),.02) for i in range(12) for j in range(3)]
    grp()
    with rig() as K: L_,H,f,T=kitty()
    with rig(.35,-1.15,1.45) as BX:
        cb=mat('#c99a68',.85,bump=3); box(0,-.62,0,2.7,.08,.95,cb,.01); box(0,.62,0,2.7,.08,.95,cb,.01); [box(e*1.35,0,0,.08,1.3,.95,cb,.01) for e in(-1,1)]; [box(e*1.6,-.1,.82,.55,1.2,.06,cb,.01,(0,e*28,0)) for e in(-1,1)]; box(0,-.67,.2,.5,.02,.5,mat('#e8d0a0',.8),0)
    grp(); M=[]; r=random.Random(3)
    for i in range(34):
        with rig(0,0,0,r.uniform(-50,50)) as b: box(0,0,0,.6,.34,.12,mat('#6fb27a',.6),.02); box(0,0,.01,.14,.35,.12,'#f3ead0',0)
        M.append((b,r.uniform(-2.2,2.2),r.uniform(-2.4,-1.5),r.uniform(0,1.4))); grp()
    return dict(C=C,cf=cf,K=K,L=L_,H=H,f=f,T=T,M=M,BX=BX)
A=((.9,-19,5.0),(0,0,3.05),7.6)
def st(x0,x1,m='flat',look=(.3,0),walk=True,cm='flat',money=False,sit=False):
    def g(v,c):
        u=min(1,v/1.9); x=x0+(x1-x0)*u; w=walk and u<1; c['K'].set(x,-1.15,1.62 if not sit else 1.55,rz=0 if x1>=x0 else 0); 
        for i,l in enumerate(c['L']): l.set(ry=26*math.sin(v*11+(i%2)*PI+(i//2)*PI/2)*w,rx=0)
        c['H'].set(0,0,.04*math.sin(v*11)*w,rz=0); c['f'].set(look,m,0,blinks(v)); c['T'].set(ry=10*math.sin(v*3)); c['cf'].set((max(-.8,min(.8,x*.5)),-.6),cm,.5 if cm=='fear' else 0,blinks(v,4))
        c['BX'].show(sit); c['BX'].set(sz=boing(v,.25) if sit else 1)
        for b,bx,by,d in c['M']:
            z=6.5-(v-d*.9)*5; b.show(money and v>d*.9); b.set(bx,by,max(.06+.1*(d%.4),z))
    return g
PI=math.pi
TX=['','8GJ','8GJ;;WQ','8GJ;;WQ/P0','8GJ;;WQ/P0LLLL']
def typ(a,b): return lambda d,v,p:tag(d,135,100 if a==0 else 44,('8GJ;;WQ/P0LLLL#7'[:max(1,int(a+(b-a)*min(1,v/1.9)))]),None,None,1)
ks=lambda n:(lambda m,t:[m.put(key(),t+.1+i*1.8/n,1.0) for i in range(n)])
B=[dict(d=2.2,cam=A,fn=st(-3.6,-1.5),draw=typ(0,5),sfx=ks(5)),
 dict(d=2.1,cam=A,fn=st(-1.5,-.5),draw=typ(5,11),sfx=ks(7)),
 dict(d=2.1,cam=A,fn=st(-.5,.15,look=(0,0)),draw=typ(11,16),sfx=ks(6)),
 dict(d=1.9,cam=A,fn=st(.15,.15,walk=False,look=(0,.6),cm='fear'),cap=('PASSWORD ACCEPTED',),cy=44,sfx=lambda m,t:ding(m,t+.2)),
 dict(d=1.9,cam=A,fn=st(.15,.15,walk=False,look=(0,0),cm='fear'),cap=('WELCOME TO CITY BANK',),cy=44,sfx=lambda m,t:ding(m,t+.2)),
 dict(d=2.6,cam=A,fn=st(.15,.15,walk=False,look=(0,.8),cm='fear',money=True),cap=('TRANSFER COMPLETE',),cy=44,sfx=lambda m,t:[m.put(tone([1900,2850],.15,16),t+.1+j*.06,.14) for j in range(26)]),
 dict(d=2.4,cam=A,fn=st(.15,.15,walk=False,look=(0,0),m='flat',sit=True),cap=('HE BOUGHT A BOX.','HE LOVES THE BOX.'),cy=44,sfx=lambda m,t:m.put(edge(tone([620,930],.4,3)),t+.3,.3))]
Play('catkey',['MY CAT','HACKED A BANK'],{},s,B,('local2',12,.16),hl=(1,),ty=26,tdur=2.15).go()
