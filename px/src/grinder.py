from how import *
# password hashing as a meat grinder: goes in as words, comes out as sausage, no way back
def build():
    basement('#c98a9a','#8a6a5a'); warm(1.05); box(0,-.3,0,7,2.4,1.0,mat('#8a5a38',.5,bump=3),.05); grp()
    cyl(0,.1,1.0,.8,.9,mat('#c9ced4',.3,0,.5),.55); box(0,.1,1.85,2.4,1.3,1.5,mat('#c9ced4',.3,0,.5),.4); cyl(0,.1,3.3,.55,.9,mat('#c9ced4',.3,0,.5),1.15); grp(); f=Face(.1,-.6,2.75,.95); grp(); cyl(-1.35,.1,2.2,.5,.5,mat('#aab2bc',.3,0,.5),rot=(0,90,0)); grp()
    with rig(1.35,.1,2.55) as cr: limb([(0,0,0),(.35,0,0)],.1,mat('#8a93a5',.3,0,.5)); limb([(.35,0,0),(.35,0,-1.0)],.1,mat('#8a93a5',.3,0,.5)); limb([(.35,0,-1.0),(.35,-.5,-1.0)],.15,mat('#e0364a',.4))
    grp(); IN=[]
    for i,c in enumerate('FLUFFY12'):
        with rig() as b: box(0,-.1,-.25,.5,.5,.5,mat(['#5dc8ff','#ffcf3a','#ff8ab0','#8af0b0'][i%4],.45),.08)
        IN.append(b); grp()
    OUT=[]
    for i in range(16):
        with rig() as b: sph(0,-.1,0,.23,mat('#e0787a',.4) if i%2 else mat('#c95a62',.4),(1.15,1,1))
        OUT.append(b); grp()
    def upd(t):
        go=1.6<t<6.0 or 8.6<t<9.6; cam((.9,-18,4.4),(0,0,2.85),8.2); cr.set(rx=0,ry=0) ; a=(t-1.6)*420 if 1.6<t<6 else 0; cr.set(rx=a)
        f.set((0,1) if t<1.6 else (0,0) if t<6.2 else (0,1) if t<8.6 else (0,0),'smile' if t<1.6 else 'mad' if go and t<7 else 'smug',.4+.4*(int(t*8)%2) if go else 0,blinks(t))
        for i,b in enumerate(IN):
            u=(t-1.2-i*.42)/.55; x=-1.75+i*.5; 
            if t<1.2+i*.42: b.show(True); b.set(x*.98,-.4,5.55+.06*math.sin(t*3+i))
            else: b.show(u<1); q=min(1,max(0,u)); b.set(x*.98*(1-q),-.4+.5*q,5.55+.5*4*q*(1-q)-1.5*q*q,k=1-.55*q,ry=200*q)
        for i,b in enumerate(OUT):
            s=(t-2.2)*4.2-i; back=8.3<t; b.show(s>0); d=min(s,15-i+ .5); path=min(9.5,max(0,d*.36)); 
            if path<1.0: p_=(-1.6-path*.25,-.35,2.25-path*1.0)
            else: p_=(-1.85+(path-1.0)*.5,-1.1,1.25+.02*(i%2))
            b.set(*p_)
        sh=8.6<t<9.7
        if sh: f.set((0,0),'mad',.0,False)
        upd.pts={'o':(-1.2,-1.3,1.4),'i':(0,-.6,4.4),**{f'L{i}':((-1.75+i*.5)*.98,-.75,5.55+.06*math.sin(t*3+i)) for i in range(8)}}
    return upd
def lab(d,t,p):
    for i,c in enumerate('FLUFFY12'):
        if t<1.2+i*.42: x,y=p[f'L{i}']; txt(d,(x,y),c,F16,(24,18,30),None)
    if t<1.5: title(d,['WHERE YOUR','PASSWORD GOES'],20,{1:YE})
    if 1.8<t<4.2: tag(d,135,24,'A GOOD WEBSITE NEVER','KEEPS YOUR PASSWORD',None,seg(t,1.8,2.4))
    if 4.4<t<6.6: tag(d,135,24,'IT KEEPS THE SAUSAGE','"9F3A7C0B..."',None,seg(t,4.4,4.9))
    if 6.8<t<9.8: tag(d,135,24,'HACKERS STEAL SAUSAGES','YOU CANNOT UN-GRIND ONE',None,seg(t,6.8,7.5))
    if t>9.9: tag(d,135,24,'UNLESS IT WAS "123456"','THAT ONE THEY KNOW',None,seg(t,9.9,10.5))
def sound(m):
    m.music('oficina2',0,70,.13)
    for i in range(8): popsfx=edge(tone([500+50*i,760+70*i],.1,14)); m.put(popsfx,1.2+i*.42,.3); m.put(thud(150,.12,24),1.65+i*.42,.8)
    x=tt(4.4); m.put(edge(nz(4.4,120,1600)*(.5+.5*np.sin(PI2*2.33*x))**1.5,.05,.1),1.6,.4); m.put(edge(np.sin(PI2*(90+18*np.sin(PI2*2.33*x))*x),.05,.1),1.6,.14); m.put(thud(70,.5,7),6.75,.9); m.put(edge(tone([140,185],.4)),9.9,.35)
import px; ENDY[0]=330
main('grinder',[Shot(12.6,build,lab)],sound,ws=.55)
