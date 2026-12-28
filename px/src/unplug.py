from toon import *
CUT=[4.6,5.55,6.5,7.45,8.4,12.2]
def build():
    basement(); warm(1.05); area(13,-6,6,4,1500,'#ffe2b8',(15,0,1)); socket(16.2,2.05,1.0); grp()
    S_,sf=c_server(0,.8); F_,ff=c_floppy(-1.6,-2.0,k=.92); M_,mf=c_mouse(.35,-3.4,k=.95); D_,df=c_modem(-2.0,.9,3.0,k=.72); box(-2.0,1.0,0,1.6,1.3,3.0,mat('#8a5a38',.6,bump=3),.05); grp(); C_,cf=c_crt(1.95,-1.0,k=.82)
    # cable from the server to the far socket, its plug pulled out on the floor
    tube([(1.1,1.2,.3),(2.2,1.3,.1),(5,.3,.08),(8,1.0,.08),(11,-.2,.08),(13.2,.2,.08)],.09,mat(INK,.6)); grp()
    with rig(13.4,.2,.28,-70): plug('#1d2230')
    grp(); V_,vf=c_vac(16.3,-.6,k=1.15); tube([(16.9,.6,.8),(17.6,1.0,.4),(17.0,1.5,.9),(16.2,1.6,1.65)],.08,mat('#e0483a',.5)); grp()
    with rig(16.2,1.75,1.72): plug('#e0483a')
    FF=[ff,mf,df,cf]
    def upd(t):
        dead=t>1.7; lights(S_,t,not dead); lights(D_,t,True)
        for i,(R,f) in enumerate(((F_,ff),(M_,mf),(D_,df),(C_,cf))):
            if not dead: R.set(0,0,hop(t+i*.13,2,.1),sz=1); f.set((0,0),'smile',0,blinks(t,i))
            elif t<3.0: k=boing(t-1.75,.22); R.set(0,0,0,sz=k,sx=2-k); f.set([(1,.8),(-.2,1),(1,.5),(-1,.6)][i],'fear',.9 if t<2.7 else .5,False,1.1)
        if dead:
            u=ease(seg(t,1.75,2.3)); S_.set(0,-.1*u,0,rx=7*u,sz=1-.05*u); sf.set((0,-1),'sad',0,t>2.0)
        else: S_.set(0,0,0,sz=1+.012*math.sin(t*14)); sf.set((0,0),'smile',0,blinks(t,3))
        if t>=3.0:
            # suspicion goes round: floppy>mouse>modem>monitor>floppy
            L=[(1,-.6),(-1,.5),(1,-.1),(-1,-.1)]
            for i,f in enumerate(FF): f.set(L[i],'mad',0,False); 
            for i,R in enumerate((F_,M_,D_,C_)): w=ease(seg(t,3.0+i*.22,3.2+i*.22)); R.set(0,0,0,rz=[14,-18,12,-14][i]*w)
        if t<CUT[0]: k=ease(t/4.6); cam((1.5,-19,5.0),(.0,0,2.35-.1*k),10.4-.5*k)
        elif t<CUT[4]:
            i=[j for j in range(4) if t>=CUT[j]][-1]; p=[(-1.75,-2.0,1.1),(.35,-3.4,.75),(-2.0,.6,3.6),(1.95,-1.4,1.3)][i]; cam((p[0]+.6,p[1]-9,p[2]+1.1),p,4.0); v=t-CUT[i]; R=(F_,M_,D_,C_)[i]; f=FF[i]
            back=[(-1,.4),(1,.6),(-1,-.8),(1,.2)][i]; f.set([(1,-.2),(-1,.3),(1,0),(-1,0)][i] if v<.42 else (0,0) if v<.55 else back,'mad' if v<.42 else 'fear',0 if v<.42 else .55); 
            if v>.42: R.set(*shake(t,.025,i),rz=[14,-18,12,-14][i])
        else:
            u=ease(seg(t,CUT[4]+.15,CUT[4]+3.1)); x=2.4+13.3*u; cam((x+.6,-17,3.6),(x,0,1.7),6.6)
            if t>CUT[5]: cam((16.6,-13,3.0),(16.0,-.5,1.75),5.2)
        run_=t<CUT[5]+.35; v=t-CUT[5]
        V_.set(*(shake(t,.05,9) if run_ else (0,0,0)),sz=1 if v<.35 else boing(v-.35,.15)); vf.set((0,.2) if v<.35 else (-1,0) if v<1.0 else (1,0) if v<1.5 else (0,0),'smile' if v<.35 else 'fear' if v<1.6 else 'smug',.0,False,1 if v<.35 or v>1.6 else 1.1)
    return upd
def lab(d,t,p):
    if t<4.6: title(d,['WHO UNPLUGGED','THE SERVER?'],40,{1:YE})
def sound(m):
    d=1.75; x=tt(d); m.put(edge(.5*np.sin(PI2*110*x)+.3*np.sin(PI2*220*x),.2,.02),0,.18); m.music('oficina1',0,8,.22,1.72)
    q=tt(.9); m.put(edge(np.sin(PI2*np.cumsum(330*np.exp(-q*3.2))/44100),.01,.1),1.7,.6); m.put(click(),1.7,1.2); m.put(thud(60,.5,7),2.2,.9)
    for i in range(4): m.put(edge(tone([520+90*i,780+135*i],.12,8)),2.0+i*.05,.25,-.5+i*.3); m.put(key(),3.0+i*.22,.9); m.put(thud(130,.1,25),3.02+i*.22,.5)
    m.music('tension',3.0,0,.25,12.2)
    for i in range(4): m.put(thud(75,.45,8),CUT[i],1.); m.put(edge(tone([660+i*70],.07)),CUT[i]+.43,.4); m.put(edge(nz(.35,2000,6000)*np.sin(PI2*14*tt(.35)),.02,.05),CUT[i]+.5,.06)
    # vacuum gets louder as we approach, then stops
    a,b=CUT[4]+.4,CUT[5]+.35; x=tt(b-a); v=(nz(b-a,150,3500)*.6+.4*np.sin(PI2*(118+3*np.sin(PI2*5*x))*x)+.25*np.sin(PI2*236*x))*np.linspace(0,1,len(x))**2; m.put(edge(v,.05,.02),a,.55,.2)
    q=tt(.5); m.put(edge(np.sin(PI2*np.cumsum(236*np.exp(-q*4))/44100),.01,.1),b,.4); m.put(edge(tone([700],.07)),b+.62,.3); m.put(edge(tone([700],.07)),b+1.12,.3); m.put(bell(.8),b+1.3,.5)
ENDY[0]=44
main('unplug',[Shot(15.4,build,lab)],sound,ws=.55)
