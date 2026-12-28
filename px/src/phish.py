from how import *
from play import Actor,KID,talkhands
def build():
    # sea of inboxes: a hook with an e-mail bait drops among fish
    box(0,3,-8,18,.2,22,mat('#1f6a9a',.8),0); box(0,1,-8,18,6,3.6,mat('#d9b878',.9,bump=3),.1); r=random.Random(4); area(-4,-7,8,5,1500,'#d8f4ff',(0,0,0)); area(4,-6,4,3,500,'#6ad0ff',(0,0,0)); [ (tube([(x,1.4,-4.4),(x+.2,1.4,-3.5),(x-.15,1.4,-2.7),(x+.1,1.4,-2.0+r.random())],.09,mat('#3aa06a',.6))) for x in(-2.1,-1.7,1.8,2.2)]; grp()
    box(0,2.0,3.55,18,3,.9,mat('#e8f6ff',.4,.3),.1); grp(); box(-1.1,.8,4.1,2.6,1.4,.5,mat('#8a5530',.5),.2); PH=Actor(-1.2,.6,4.1,k=.62,top='#22262f',hair='#1b1512',style='hood',hood='#22262f',skin='#c98d63'); limb([(-.5,.2,5.1),(.8,.0,5.7)],.05,mat('#6a4228',.5)); grp()
    F=[]
    for i,(c,y0) in enumerate((('#ffb02e',-.2),('#ff6a8a',-1.4),('#6df0b0',.9),('#c08aff',-2.3))):
        with rig() as f:
            m=mat(c,.45); sph(0,0,0,.52,m,(1.35,.6,.9)); grp(); cyl(-.95,0,-.35,.02,.7,m,.42,.01,rot=(0,0,0)) if 0 else box(-.88,0,-.3,.42,.12,.6,m,.1,(0,35,0)); grp(); fc=Face(.28,-.31,.12,.5,gap=.32)
        F.append((f,fc,y0)); grp()
    with rig() as H_:
        tube([(0,0,9),(0,0,.85)],.025,mat('#f1ece0')); tube([(0,0,.85),(0,0,.1),(.12,0,-.18),(.38,0,-.12),(.42,0,.12)],.055,mat('#c9ced4',.25,0,.7)); grp()
        with rig(0,-.12,-.25) as ml: box(0,0,0,1.25,.1,.84,mat('#f7f3ea',.5),.04); limb([(-.55,-.07,.78),(0,-.08,.34),(.55,-.07,.78)],.028,mat('#c9bfa4')); sph(.55,-.1,.8,.17,mat('#ff3a4a',.4,.6),(1,.4,1))
    def upd(t):
        cam((.8,-19,2.4),(0,0,1.15),11.2-.3*ease(t/11)); dn=ease(seg(t,.4,1.8)); up=ease(seg(t,8.0,8.9)); hz=5.0-5.3*dn+6.6*up; H_.set(.55+.08*math.sin(t*2),-.6,hz,rz=0); PH.set(t,mood='smug' if t<8.6 else 'smile',look=(.5,-.6),R=(80,10,20),L=(20,14,20))
        for i,(f,fc,y0) in enumerate(F):
            x=(-3.2+((t*(.55+.1*i)+i*1.7)%6.6)) if i else 0; 
            if i==0:   # the curious one
                x=-2.8+2.2*ease(seg(t,1.0,2.6))+.75*ease(seg(t,5.6,6.2)); z=-.15+.06*math.sin(t*4); bite=t>6.2
                if t>8.0: z=hz-.05; x=.2
                f.set(x,-1.0,z,ry=0 if t<8 else -70*min(1,(t-8)*3),sx=1); fc.set((.7,.1) if t<6.2 else (0,0),'flat' if t<2.4 else 'smile' if t<6.2 else 'fear',0 if t<5.7 else .9 if t<6.3 else .6,False,1 if t<6.4 else 1.25)
            else: f.set(x,.6,y0+.1*math.sin(t*3+i),ry=0); fc.set((.5,0),'flat',0,blinks(t,i))
        upd.pts={'m':(.55,-1,hz+.4),'f':(-.6+.75*ease(seg(t,5.6,6.2)),-1.2,.75)}
    return upd
def lab(d,t,p):
    if t<2.0: title(d,['HOW PHISHING','WORKS'],152,{0:YE})
    if 2.1<t<4.2: tag(d,150,86,'"YOUR PARCEL IS WAITING"','"CLICK IN 10 MINUTES!!"',p['m'],seg(t,2.1,2.7))
    if 4.3<t<5.7: bubble(d,96,200,['I HAVE A PARCEL?'],(p['f'][0],p['f'][1]),u=(t-4.3)/.6)
    if 6.3<t<8.0: bubble(d,110,200,['I DID NOT ORDER','ANYTHING.'],(p['f'][0],p['f'][1]),u=(t-6.3)/.7)
    if 8.1<t: tag(d,135,86,'IN A HURRY? THAT IS THE HOOK','CHECK WHO SENT IT',None,seg(t,8.6,9.3)) if t>8.6 else None
def sound(m):
    m.music('sotano3',0,30,.12); d=11.5; m.put(edge(nz(d,120,700)*(.6+.4*np.sin(PI2*.4*tt(d))),.3,.3),0,.12); q=tt(.5); m.put(edge(np.sin(PI2*np.cumsum(np.linspace(900,300,len(q)))/44100),.01,.1),.5,.25); m.put(nz(.35,300,3000)*ex(.35,10),1.0,.4)
    for i in range(14): f=400+60*(i%5); q=tt(.09); m.put(edge(np.sin(PI2*np.cumsum(np.linspace(f,f*2,len(q)))/44100),.01,.02),1.8+i*.63,.13)
    m.put(tone([1318,1760],.4,6),2.1,.3); m.put(click(),6.2,1.3); m.put(thud(150,.2,16),6.2,.9); m.put(edge(nz(.8,600,5000)*np.linspace(.2,1,len(tt(.8))),.02,.05),8.0,.35); m.put(nz(.6,300,4000)*ex(.6,7),8.6,.5); m.put(tone([110,165,220],.9,3),8.65,.4)
import px; ENDY[0]=330
if __name__=='__main__': main('phish',[Shot(11.4,build,lab)],sound,ws=.55)
