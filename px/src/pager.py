from how import *
def pgr(k=1,c='#22262f'):
    with at(k=k): box(0,0,0,1.5,.5,1.0,mat(c,.4),.12); box(-.1,-.27,.42,1.0,.04,.38,mat('#a8c890',.4,.35),.03); box(.55,-.27,.5,.2,.05,.2,mat('#e0364a',.4),.04)
def outside():
    basement('#8a5a6a','#7a4d38'); warm(1.1); box(0,-.6,0,12,5,.9,mat('#8a5a38',.5,bump=3),.05); grp()
    with rig(0,-.6,.95) as P: pgr(1.75)
    def upd(t): b=int(t*5)%2; cam((.9,-14,5.2),(0,-.6,2.2),5.6-.3*ease(t/2.2)); P.set(.05*math.sin(t*60)*(t>.3)*b,0,0,ry=1.5*math.sin(t*55)*b); upd.pts={'s':(-.17,-1.15,2.03)}
    return upd
def city():
    cut('#22305a',8.8,4.7,'#8a93a8'); warm(.7); area(0,-9,3,8,420,'#cfe0ff',(0,0,0))
    # tower
    m=mat('#e0564a',.5); [limb([(e*.7,.2,-.6),(e*.12,.2,3.2)],.06,m) for e in(-1,1)]; [limb([(-.7+.155*i*1.0,.2,-.6+i*1.0),(.7-.155*(i+1),.2,.4+i*1.0)],.035,m) for i in range(4)]; [limb([(.7-.155*i,.2,-.6+i*1.0),(-.7+.155*(i+1),.2,.4+i*1.0)],.035,m) for i in range(4)]; grp(); sph(0,.1,3.35,.18,mat('#ffcf3a',.4,4)); grp(); RG=[]
    for i in range(4):
        with rig(0,.3,3.3) as r: tube([(math.cos(a),0,math.sin(a)) for a in[k*6.283/40 for k in range(40)]],.03,mat('#ffcf3a',.4,3),cyclic=True)
        RG.append(r)
    box(0,.1,-1.0,4.6,.9,.18,mat('#8a5a38',.5,bump=3),.03); box(0,.1,-3.0,4.6,.9,.18,mat('#8a5a38',.5,bump=3),.03); grp(); PG=[]
    for i,(x,z) in enumerate(((-1.45,-.85),(0,-.85+.0),(1.45,-.85),(-1.45,-2.85),(0,-2.85),(1.45,-2.85))):
        with rig(x,-.35,z) as p: pgr(.82,['#22262f','#2f6bff','#8a5a9a','#35806a','#c8453a','#5a4a3a'][i]); 
        with rig(x-.08,-.62,z+.36) as g: box(0,0,0,.8,.03,.3,mat('#6dffb4',.4,1.8),.03)
        PG.append((p,g,x,z)); grp()
    def upd(t):
        cam((.7,-17,1.0),(0,0,0),8.8); on=t>.4
        for i,r in enumerate(RG): u=(t*.55+i/4)%1; r.show(on and t<7.4); r.set(k=.2+4.4*u)
        for i,(p,g,x,z) in enumerate(PG): h=i==4 and t>4.6 and t<9.2; p.set(.04*math.sin(t*60)*h,0,.12*abs(math.sin(t*16))*h); g.show((h and int(t*6)%2==0) or (i==4 and t>=9.2))
        upd.pts={'t':(0,-.1,3.3),'a':(-1.45,-.8,-.2),'b':(-.08,-.8,-2.34)}
    return upd
def l1(d,t,p): title(d,['HOW A PAGER','FOUND YOU'],22,{1:YE}); x,y=p['s']; txt(d,(x,y),'CALL MOM',F16,(24,34,18),None)
def l2(d,t,p):
    L(d,t,p,[(.4,2.6,135,96,'THE TOWER SHOUTS','"NUMBER 4471!"','t'),(2.8,4.5,125,175,'EVERY PAGER','IN TOWN HEARS IT','a'),(4.7,6.9,135,265,'ONLY 4471','WAKES UP','b'),(7.1,9.1,135,175,'NOBODY KNEW','WHERE YOU WERE',None),(9.3,12,135,175,'143 MEANT "I LOVE YOU"','COUNT THE LETTERS',None)])
    if t>=9.2: x,y=p['b']; txt(d,(x,y),'143',F16,(20,40,30),None)
def sound(m):
    m.music('neon3',0,40,.12); [m.put(edge(tone([2730],.07,0),.003,.01),.3+i*.1+(i//4)*.12,.25) for i in range(14)]; b=2.2
    [m.put(edge(tone([700,1050],.5,3),.03,.1),b+.5+i*1.1,.16) for i in range(6)]; [m.put(edge(tone([2730],.07,0),.003,.01),b+4.7+i*.1+(i//4)*.14,.25) for i in range(16)]; m.put(tone([523,784],.8,3),b+9.4,.35)
ENDY[0]=250
main('pager',[Shot(2.2,outside,l1),Shot(11.4,city,l2)],sound,ws=.45)
