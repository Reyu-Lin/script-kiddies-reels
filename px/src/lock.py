from how import *
KEY=[.55,.9,.35,.75,.5]     # cut heights
def keyshape(n=5):
    m=mat('#ffcf3a',.3,.05,.4); box(0,0,-.32,4.0,.16,.34,m,.02); [box(-1.55+i*.72,0,-.02,.72,.16,KEY[i],m,.03) for i in range(5)]; cyl(3.0,0,-.95,1.0,.18,m,rot=(90,0,0),bev=.03) if 0 else None; grp()
def outside():
    basement('#7a4a3a','#5a4038'); warm(1.1); box(0,.9,-1,7,.6,12,mat('#a8522e',.5,bump=2),.05); [box(e*1.75,.55,.5+j*3.3,2.6,.1,2.6,mat('#8f4426',.5),.08) for e in(0,) for j in(0,)]; grp(); cyl(0,.35,2.05,1.15,.3,mat('#d9a63b',.3,0,.5),rot=(90,0,0),n=48,bev=.05); cyl(0,.1,2.05,.72,.3,mat('#c9922e',.3,0,.5),rot=(90,0,0),n=48,bev=.05); box(0,-.08,1.85,.16,.06,.8,'#17130f',.02); grp()
    with rig(0,-1.6,2.2) as k:
        box(0,.6,-.32,.12,1.7,.5,mat('#ffcf3a',.3,.05,.4),.02); [box(0,.15+i*.28,.12,.12,.2,.08+.1*(i%3),mat('#ffcf3a',.3,.05,.4),.02) for i in range(4)]; box(0,-.45,-.42,.18,.8,.95,mat('#ffcf3a',.3,.05,.4),.2)
        with at(m=Matrix.Translation((.34,-1.25,-1.35))@Euler((math.radians(-12),math.radians(-14),0)).to_matrix().to_4x4()@Matrix.Scale(1.05,4)): hand(curl=(.55,.6,.68,.78),thumb=.5)
    def upd(t): cam((2.4,-15,4.4),(.1,0,2.0),6.0-.4*ease(t/2.2)); k.set(.3*(1-ease(seg(t,0,.8))),-1.4*(1-ease(seg(t,.2,1.0)))+.9*ease(seg(t,1.1,1.7)),0)
    return upd
def inside():
    box(0,2.2,-9,18,.2,20,mat('#3a2a3a',.95),0); g=hatch('#d8a94a'); h2=hatch('#b8862e')
    # housing on top, plug below, pin shafts open
    X=[-1.44+i*.72 for i in range(5)]; edges=[-2.35]+[x+s for x in X for s in(-.2,.2)]+[2.35]
    for a,b in zip(edges[::2],edges[1::2]): box((a+b)/2,.3,1.25,b-a,1.3,2.2,g,.0)
    box(0,.3,3.45,4.7,1.3,.4,g,.03); grp(); box(0,.9,1.25,4.7,.1,2.3,mat('#4a3a4a',.8),0); grp()
    with rig(0,0,.0) as pl:
        for a,b in zip(edges[::2],edges[1::2]): box((a+b)/2,.3,.35,b-a,1.3,.84,h2,0)
        box(0,.3,-1.6,4.7,1.3,.95,h2,.03); box(0,.9,-.7,4.7,.1,1.9,mat('#4a3a4a',.8),0)
    grp(); K=None
    with rig(0,-.1,-.3) as K: keyshape(); box(2.6,0,-.36,1.4,.2,.42,mat('#ffcf3a',.3,.05,.4),.03)
    P=[]
    for i,x in enumerate(X):
        with rig(x,-.1,0) as lo: cyl(0,0,0,.17,1.24-(-.32+KEY[i])+.0,mat('#5dc8ff',.3,.05,.3),bev=.05)
        with rig(x,-.1,0) as up: cyl(0,0,0,.17,.62,mat('#ff5a7a',.3,.05,.3),bev=.05)
        with rig(x,-.1,0) as sp: tube([(.12*math.cos(a),.12*math.sin(a),a/37.7) for a in[j*6.283/8 for j in range(49)]],.028,mat('#e4e8ee',.25,0,.7))
        P.append((lo,up,sp,1.24-(-.32+KEY[i]))); grp()
    warm(1.1)
    def prof(x):
        "key top height under a pin when the key tip has travelled; x = pin position relative to the key"
        j=(x+1.91)/.72; i=int(math.floor(j)); 
        if j<0: return -.32-.3+max(0,(j+.6))*.0
        if i>4: return -.0-.3
        f=j-i; a=KEY[max(0,i-1)] if f<.2 and i>0 else KEY[i]; b=KEY[i]; return -.32+(a+(b-a)*min(1,f/.2)) if 1 else 0
    def upd(t):
        cam((.7,-17,2.0),(0,0,.9),8.4-.2*ease(t/8)); wrong=False; u=ease(seg(t,.3,2.6)); kx=4.7*(1-u); K.set(kx,0,0); turn=ease(seg(t,5.4,6.0))
        for i,(lo,up,sp,l) in enumerate(P):
            r=X[i]-kx; base=prof(r) if r>-1.91 else -.62; lo.set(0,0,base); top=base+l; up.set(0,0,top); sp.set(0,0,top+.62,sz=max(.12,(3.42-top-.62)))
            if turn>0: lo.show(turn<.5)
        pl.show(True); K.set(kx,0,0,sz=max(.18,abs(math.cos(math.pi*turn/2))) if turn<1 else .18); 
        upd.pts={'s':(-1.44,-.2,2.9),'l':(2.0,-.3,1.24),'p':(.72,-.3,.8)}; upd.turn=turn
    return upd
def l1(d,t,p): title(d,['HOW A LOCK KNOWS','YOUR KEY'],34,{1:YE})
def l2(d,t,p):
    L(d,t,p,[(.2,2.5,120,30,'SPRINGS PUSH','5 LITTLE PINS DOWN','s'),(2.7,4.9,170,30,'THE RIGHT KEY LINES UP','EVERY GAP AT ONCE','l'),(5.3,7.4,135,30,'ONLY THEN','IT TURNS',None),(7.5,11,135,30,'A PASSWORD IS THE SAME','ONE WRONG PIN = NO',None)])
    if 2.8<t<5.3:
        x0,y=p['l']; [d.line((x,y,x+4,y),fill=(120,255,190)) for x in range(22,250,8)] if int(t*5)%2 else None
def sound(m):
    m.music('sotano2',0,70,.12); m.put(edge(nz(.6,2500,8000),.05,.1),1.1,.12); [m.put(click(),1.15+i*.1,.8) for i in range(6)]; b=2.2
    for i in range(14): m.put(click(),b+.7+i*.135,.8); m.put(tone([2100+130*(i%5)],.05,34),b+.7+i*.135,.2)
    m.put(tone([1568,2093],.5,5),b+2.75,.35); m.put(thud(120,.25,14),b+5.5,1.1); m.put(click(),b+5.5,1.2); m.put(click(),b+5.95,1.2); m.put(thud(85,.4,9),b+5.98,1)
if __name__=='__main__': main('lock',[Shot(2.2,outside,l1),Shot(9.8,inside,l2)],sound,ws=.55)
