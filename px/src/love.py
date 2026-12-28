from play import *
V=Voice('love',["In May 2000, the whole world got a love letter.","The subject line said: I love you.","People opened it. Of course they did.","It was not love. It was a worm.","It mailed itself to every contact you had.","Millions of computers got it in a few days.","Even the Pentagon shut down its email.","So remember. Nobody loves you by attachment.","Full game and free demo on itch dot io."],gap=[.15,.2,.35,.35,.2,.3,.35,.3,0])
T=V.t; TT=V.end+.4
def heart(k=1,c='#ff4d6d',bad=False):
    m=mat(c,.4,.15)
    with at(0,0,0,0,k): [sph(e*.33,0,.32,.46,m,(1,.6,1)) for e in(-1,1)]; cyl(0,0,-.62,.02,.95,m,.72,.02)
def env():
    box(0,0,0,2.6,.16,1.7,mat('#f7f3ea',.5),.06); grp(); limb([(-1.2,-.1,1.6),(0,-.12,.75),(1.2,-.1,1.6)],.035,mat('#c9bfa4',.6)); grp()
    with at(0,-.14,.72,0,.42): heart()
def worm():
    m=mat('#e0364a',.4,.1); 
    for i in range(4): sph(-.75+i*.42,.0,.3+.12*(i%2),.34,m)
    grp(); sph(.95,0,.85,.55,m); grp(); return Face(.95,-.5,.9,.62)
def build():
    basement('#c86a8a','#6a4a5a'); warm(1.05); warm(1.05,24); box(0,-.5,1.3,3.6,1.5,.14,mat('#8a5a38',.5,bump=3),.03); [box(e*1.6,-.5,0,.18,1.3,1.3,'#6a4228',.02) for e in(-1,1)]; grp()
    C,cf=c_crt(0,-.45,1.44,k=1.05,c='#d9cfb8'); grp()
    with rig(0,-1.7,1.9) as E_: env()
    grp()
    with rig(0,-1.9,1.75) as W_: wf=worm()
    K=Actor(-1.0,-2.6,0,k=.82,**KID); grp()
    # wall of screens
    box(24,2.0,-1,12,.1,16,mat('#2a2f4a',.9),0); S=[]
    for i in range(30):
        x=24-1.95+.98*(i%5); z=.4+1.12*(i//5)
        with rig(x,1.0,z): box(0,.1,0,.9,.6,.95,mat('#d9cfb8',.5),.06); box(0,-.21,.16,.7,.04,.58,mat('#15181f',.3),.02)
        with rig(x,.68,z+.16) as a: box(0,0,0,.68,.05,.56,mat('#8fe8c0',.3,.6),.02)
        with rig(x,.66,z+.16) as b:
            box(0,0,0,.68,.05,.56,mat('#2a1018',.4),.02)
            with at(0,-.06,.28,0,.24): heart(c='#ff3a5a')
        S.append((a,b,math.hypot((i%5)-2,(i//5)-1))); grp()
    G=Actor(24,-1.6,0,k=1.0,top='#4a6a4a',leg='#3a4a3a',hair='#4a3020',cap='#4a6a4a',badge_=True)
    with rig(24.85,-1.95,1.4) as pl: plug('#e0364a')
    with rig(0,-1.5,3.0) as q_: pass
    def upd(t):
        s=0 if t<T[4]-.05 or t>=T[7]-.05 else 1; x=0 if s==0 else 24; cam((x+.9,-19,4.4),(x,0,2.85 if s==0 else 3.1),7.4)
        a=ease(seg(t,.4,.9)); op=ease(seg(t,T[2]+.9,T[2]+1.25)); w=t>T[3]-.1 and t<T[4]; end=t>=T[7]-.05
        E_.show((.4<t<T[3]-.1)); E_.set(0,-.2*a,1.1*a*0+.25*math.sin(t*3)*.4+.9*a,k=boing(t-.45,.3)*min(1,a+.05)*(1+.25*op),rz=0)
        cf.set((0,.3) if t<T[3] else (0,-.6),'smile' if t<T[3] or end else 'fear',0 if t<T[3] or end else .7,blinks(t,2)); C.set(*(shake(t,.04) if w else (0,0,0)))
        W_.show(w); W_.set(-.1+.3*math.sin(t*4),0,.75+hop(t,3,.25),k=1.1*boing(t-T[3]+.1,.3),rz=0); wf.set((0,0),'mad',.5+.4*(int(t*8)%2),False)
        K.set(t,mood='flat' if t<.5 else 'smile' if t<T[3] else 'fear' if not end else 'smug',look=(.6,.7) if t<T[3] else (.6,.3) if not end else (0,0),R=(20,14,20) if t<T[2]+.5 else (140,-5,20) if t<T[3] else (120,20,60) if not end else (90,-20,90),L=(0,12,0) if t<T[3] or end else (120,20,60),wide=1.15 if w else 1,head=(0,8,0) if t<T[3] and t>.6 else (0,0,0))
        rad=(t-T[4])/(T[6]-T[4])*4.4; off=t>T[6]+1.3
        for a_,b_,r in S: inf=r<rad; a_.show(not inf and not off); b_.show(inf and not off)
        g=t-T[6]; G.root.show(g>-.1); pl.show(g>1.2 and s==1); g>-.1 and G.set(t,mood='fear' if g<1.2 else 'smug',look=(.3,.3) if g<1.2 else (0,0),R=(20,14,20) if g<1.1 else (75,10,40),z=-3.6*(1-ease(seg(g,-.1,.25))),L=(150,20,20) if g<1.1 else (0,12,0)); pl.set(0,0,.25,rz=30)
        upd.pts={'e':(0,-2,4.6)}
    return upd
def lab(d,t,p):
    if t<T[1]-.05: title(d,['THE MOST DANGEROUS','VIRUS WAS A','LOVE LETTER'],26,{2:YE})
    if T[1]<t<T[2]: tag(d,135,40,'FROM: YOUR BOSS','SUBJECT: ILOVEYOU',None,seg(t,T[1],T[1]+.7))
    V.cap(d,t,352,skip=(8,))
def sound(m):
    V.put(m); m.music('titulo',0,10,.16,T[3]-.1); m.music('tension',T[3]-.1,0,.2,T[7]); m.music('sotano3',T[7],4,.16)
    popsfx(m,.45,420); m.put(bell(.8),.5,.4); m.put(edge(nz(.3,1500,7000),.02,.1),T[2]+.95,.3); sting(m,T[3]-.1)
    for i in range(22): popsfx(m,T[4]+.1+i*(T[6]-T[4])/22,300+20*i,.16)
    m.put(click(),T[6]+1.25,1.3); q=tt(.7); m.put(edge(np.sin(PI2*np.cumsum(300*np.exp(-q*4))/44100),.01,.1),T[6]+1.28,.5)
import px; ENDY[0]=322; px.ENDT=round(TT-T[8],2)
if __name__=='__main__': main('love',[Shot(round(TT*12)/12,build,lab)],sound,ws=.5)
