from play import *
# loop: prints money, spends it on ink, prints money...
TT=9.6; C_=4.8
def build():
    basement('#4a6a9a','#5a4a42'); warm(1.05); box(0,.2,0,6,2.4,1.5,mat('#8a5a38',.5,bump=3),.05); grp()
    with rig(-.95,0,1.5) as PR: box(0,0,0,2.3,1.6,1.4,mat('#d9cfb8',.5),.14); box(0,-.35,1.36,1.8,.8,.2,mat('#3a3f4b',.4),.06); box(0,-.83,.16,1.5,.1,.14,'#17130f',.02); grp(); pf=Face(0,-.82,.82,.85)
    with rig(1.35,.1,1.5) as SH: box(0,0,0,1.6,1.4,1.9,mat('#2f9a8a',.5),.08); box(0,-.1,1.9,1.9,1.7,.2,mat('#ff5a6a',.5),.05); [box(-.72+i*.36,-.78,1.5,.36,.35,.4,mat(['#ff5a6a','#f7f3ea'][i%2],.6),.03,(28,0,0)) for i in range(5)]; box(0,-.72,.5,1.1,.05,.6,mat('#1b2030',.5),.03); grp(); sf_=Face(0,-.74,1.12,.55)
    grp()
    with rig() as BL: box(0,0,0,1.15,.06,.6,mat('#6fb27a',.6),.02); box(0,-.04,.12,.34,.02,.34,mat('#f3ead0',.6),.05); 
    grp()
    with rig() as IK: box(0,0,0,.5,.45,.75,mat('#3ad0ff',.4,.05),.08); box(0,-.24,.1,.34,.02,.25,mat('#f7f3ea',.5),.02); feet(.14,l=.08); kf=Face(0,-.25,.52,.3)
    grp()
    def upd(t):
        a=2*PI/TT; cam((.9+.2*math.sin(a*t),-19,4.8),(0,0,2.75),7.2); u=t%C_
        q=seg(u,.4,1.4); b=u<2.9 and u>.4; BL.show(b)
        if u<1.4: BL.set(-.95,-.75-.75*q,1.72-.1*q,rx=-65*q*0,sz=max(.1,q))
        else: w=ease(seg(u,1.5,2.5)); BL.set(-.95+2.3*w,-1.5+.7*seg(u,2.5,2.9),1.6+1.6*4*w*(1-w)*.6+.45*w,k=1-.55*seg(u,2.4,2.9),ry=360*w)
        i=u>2.9; IK.show(i); w=ease(seg(u,3.2,4.3)); IK.set(1.35-2.3*w,-1.3+1.0*seg(u,4.3,4.75),1.6+.0+4*w*(1-w)*1.6+1.35*w,k=boing(u-2.9,.2)*(1-.6*seg(u,4.35,4.75)),ry=-360*w); kf.set((0,0),'smile',.5 if 3.2<u<4.3 else 0,blinks(t))
        PR.set(*(shake(t,.03) if .3<u<1.4 else (0,0,0)),sz=1-.08*math.exp(-6*(u%C_))*(1) if u<.6 else 1); pf.set((-.0,-.6) if u<1.4 else (.9,.1),'mad' if u<1.4 else 'smile' if u<2.9 else 'fear' if u<4.3 else 'smile',.4 if u<1.4 and int(t*9)%2 else 0,blinks(t)); sf_.set((-.9,.2) if u<2.4 else (0,0),'smug',0,blinks(t,2)); SH.set(sz=boing(u-2.9,.1) if u>2.9 else 1)
        upd.pts={'s':(1.35,-.8,2.3)}
    return upd
def lab(d,t,p):
    u=t%C_
    if t<C_-.4: title(d,['THE PERFECT','BUSINESS MODEL'],20,{1:YE})
    x,y=p['s']; txt(d,(x,y),'INK $1',V16,WH)
    if .5<u<2.4: tag(d,70,130,'+$1',None,None,1)
    if 2.9<u<4.5: tag(d,205,130,'-$1',None,None,1)
def sound(m):
    m.music('local2',0,60,.15)
    for k in range(2):
        b=k*C_; m.put(edge(nz(1.0,150,1700)*(.5+.5*np.sin(PI2*12*tt(1.0))),.03,.05),b+.4,.4); popsfx(m,b+1.5,420,.3); m.put(tone([1320,1760],.3,8),b+2.6,.35); m.put(tone([1976,2637],.35,8),b+2.75,.3); popsfx(m,b+3.2,520,.3); m.put(thud(130,.15,18),b+4.4,.9); m.put(click(),b+4.5,1)
PI=math.pi
ENDY[0]=338
main('moneyprinter',[Shot(TT,build,lab)],sound,ws=.55)
