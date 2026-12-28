from toon import *
from trojan_v import virus
# The virus nobody wanted: a shy virus tries to infect the desktop crew and gets a hug.
def build():
    basement('#c9864a','#7a4d38'); warm(1.0); shelf(.9,1.9,5.0,2.4,seed=8); plant(-1.7,1.4,0,3.6); grp()
    with rig(0,-1.6,0) as v:
        f=virus(c='#8a5ad8')
        with rig(0,-.62,-.02) as sg: box(0,0,0,1.5,.06,.36,mat('#f7f3ea',.6),.02)
    grp(); C_,cf=c_crt(0,.4,0,k=.92); Fl,ff=c_floppy(0,-.5,0,k=.85); Mo,mo=c_mouse(0,-2.1,0,k=.8); grp(); H=[]
    for i in range(6):
        with rig() as h: [sph(e*.11,0,.08,.15,mat('#ff5a7a',.4,.6),(1,.5,1)) for e in(-1,1)]; cyl(0,0,-.26,.03,.3,mat('#ff5a7a',.4,.6),.22,rot=(0,0,0))
        H.append(h)
    def upd(t):
        cam((.9,-19,4.0),(0,0,2.1),7.2-.6*ease(seg(t,8,10))); 
        # virus shuffles in, roars, nobody reacts, cries, gets hugged
        x=-3.6*(1-ease(seg(t,.1,1.3)))-.2; roar=2.2<t<3.3 or 4.6<t<5.6; cry=t>6.6; hug=t>8.3
        k=1.35 if roar else 1; v.set(x,0,hop(t,4,.12) if t<1.3 else 0,k=k*(boing(t-2.2,.15) if roar else 1)*(1 if not hug else .96)); sg.show(t<6.9); (t>6.3) and sg.set(0,-.1,0,rx=-70*ease(seg(t,6.3,6.6)))
        f.set((0,0) if not cry else (0,-1) if not hug else (0,.5),'sad' if t<2.1 else 'mad' if t<3.4 else 'flat' if t<4.5 else 'mad' if t<5.7 else 'sad' if t<8.9 else 'smile',.95 if roar else 0,(blinks(t) and not roar) or (6.9<t<8.2 and int(t*5)%2==0))
        near=ease(seg(t,7.4,8.3)); C_.set(1.55-.55*near,0,0,rz=-10*near,sz=boing(t-8.3,.1)); Fl.set((-1.6+.75*near)/.85,-.2*near,hop(t,4,.12)/.85 if 7.4<t<8.3 else 0,rz=18*near); Mo.set((1.5-.75*near)/.8,(.2*near),hop(t,4,.12)/.8 if 7.4<t<8.3 else 0,rz=-22*near)
        for i,(q,s) in enumerate(((cf,-1),(ff,1),(mo,-1))):
            if t<2.2: q.set((s,-.3),'flat',0,blinks(t,i))
            elif t<3.6: q.set((s,-.2),'flat',0,blinks(t*2,i))
            elif t<4.6: q.set((s if t<3.9 else -s if i else 0,.2),'smug',0,blinks(t,i))
            elif t<6.6: q.set((s,-.2),'flat',0,blinks(t,i))
            elif t<7.4: q.set((s,-.4),'sad',0,False)
            else: q.set((s*.8,-.3),'smile',0,hug and t>8.8)
        for i,h in enumerate(H): u=t-8.5-i*.22; h.show(0<u<1.5); h.set(-.9+i*.36+.12*math.sin(u*5+i),-2.6,2.2+1.5*u,k=min(1,max(.05,u*4)))
        upd.pts={'v':(x,-1.6,1.9),'s':(x,-2.3,.17*(k if roar else 1))}
    return upd
def lab(d,t,p):
    if t<2.1: title(d,['THE VIRUS','NOBODY WANTED'],40,{0:YE})
    if t<6.3: d.text((round(p['s'][0]-d.textlength("I'M SCARY",font=V16)/2),round(p['s'][1]-10)),"I'M SCARY",font=V16,fill=(200,52,44))
    if 2.25<t<3.4: bubble(d,p['v'][0],120,['RAWR!'],(p['v'][0],166),f=F16)
    if 4.65<t<5.7: bubble(d,p['v'][0],112,['I DELETE','HOMEWORK!'],(p['v'][0],162))
    if 6.7<t<8.2:
        for i in range(4): u=(t*1.6+i/4)%1; x=p['v'][0]+(-22 if i%2 else 18); d.rectangle((x,300+40*u,x+3,304+40*u),fill=(120,200,255),outline=(20,40,80))
def sound(m):
    m.music('sotano3',0,10,.17,7.3); m.music('titulo',7.6,4,.2)
    [m.put(thud(300,.05,50),.15+i*.125,.4) for i in range(9)]
    def roar_(d,f=190): x=tt(d); return edge(np.sign(np.sin(PI2*np.cumsum(f*(1+.5*np.sin(PI2*3*x)))/44100))*.35+.3*nz(d,300,2500),.02,.12)
    m.put(roar_(.9,330),2.2,.35); [m.put(click(),3.6+i*.25,.4) for i in range(3)]; m.put(roar_(.8,380),4.6,.35); q=tt(.6); m.put(edge(np.sin(PI2*np.cumsum(np.linspace(600,220,len(q)))/44100),.02,.1),6.3,.3)
    for i in range(3): y=tt(.28); m.put(edge(np.sin(PI2*np.cumsum(520+120*np.sin(PI2*9*y))/44100),.03,.08),6.9+i*.45,.22)
    [m.put(thud(200,.06,40),7.45+i*.13,.5) for i in range(6)]; [m.put(tone([660+110*i,990+165*i],.4,6),8.5+i*.2,.22) for i in range(6)]
ENDY[0]=44
main('virus1',[Shot(12.0,build,lab)],sound,ws=.5)
