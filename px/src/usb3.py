from play import *
# a plug that never fits the first time
TR=[1.1,2.3,3.5]; IN=5.0
def build():
    box(0,2.2,-1,14,.2,14,mat('#4a5a8a',.9,bump=2),0); warm(1.05); box(0,1.0,0,5.6,2.0,9,mat('#d9cfb8',.5),.1); box(0,-.02,2.6,3.9,.1,3.0,mat('#8a93a5',.35,0,.4),.12); box(0,-.1,3.2,2.9,.1,1.3,'#0c0e14',.05); box(0,-.16,3.3,2.5,.12,.32,mat('#f7f3ea',.4),.02); grp()
    [box(-.9+i*.6,-.24,3.27,.32,.06,.12,mat('#ffcf3a',.3,.1,.5),.01) for i in range(4)]; sf=Face(0,-.12,5.15,1.0); grp()
    with rig(0,-1.6,.0) as P:
        with rig(0,0,1.5) as S_:
            box(0,0,0,2.7,.8,1.15,mat('#c9ced4',.25,0,.55),.04); [box(e*.6,-.42,.62,.42,.04,.3,'#22262f',.02) for e in(-1,1)]; grp(); box(0,0,-2.3,3.1,1.1,2.35,mat('#2f6bff',.4),.18); grp(); pf=Face(0,-.58,-1.0,1.0); grp()
    def upd(t):
        cam((.9,-18,4.4),(0,0,2.55),8.6-.4*ease(t/6)); z=-1.1; rz=0; hit=0
        for i,a in enumerate(TR): 
            z=z+.9*ease(seg(t,a-.35,a))-.9*ease(seg(t,a+.12,a+.45)); hit=max(hit,1 if 0<=t-a<.2 else 0); rz+=180*ease(seg(t,a+.5,a+.85)) if i<2 else 0
        fit=ease(seg(t,IN-.4,IN)); z+=1.75*fit; P.set(*(shake(t,.05) if hit else (0,0,0))); P.set(0+ (shake(t,.05)[0] if hit else 0),0,z); S_.set(rz=rz)
        angry=t>TR[1]; pf.set((0,1) if t<IN else (0,0),'flat' if t<TR[0] else 'fear' if t<TR[1] else 'mad' if t<IN else 'smile',.7 if hit else 0,blinks(t)); sf.set((0,-1) if t<IN else (0,0),'smug' if t<IN else 'fear' if t<IN+.7 else 'smile',.8 if IN<t<IN+.7 else 0,blinks(t,2))
    return upd
def lab(d,t,p):
    if t<TR[0]: title(d,['THE LAW OF','USB PLUGS'],24,{1:YE})
    for i,(a,s) in enumerate(zip(TR,('WRONG WAY','STILL WRONG','HOW??'))):
        if a<t<a+.95: txt(d,(W/2,36),s,F24 if len(s)<8 else F16,YE,ow=2)
    if TR[2]+1.0<t<IN: txt(d,(W/2,36),'IT WAS THE FIRST WAY',V16,WH,ow=2)
    if t>IN+.1: txt(d,(W/2,36),'ALWAYS',F24,YE,ow=2)
def sound(m):
    m.music('oficina4',0,10,.15)
    for i,a in enumerate(TR): m.put(thud(140,.15,20),a,1.2); m.put(click(),a,1.2); m.put(edge(tone([170-10*i,215-10*i],.25)),a+.05,.4); i<2 and m.put(edge(nz(.3,600,4000),.05,.1),a+.52,.2)
    m.put(click(),IN,1.3); m.put(thud(90,.3,12),IN,1); m.put(tone([784,1175],.25,7),IN+.1,.4); m.put(tone([1175,1568],.35,6),IN+.28,.4)
ENDY[0]=60
main('usb3',[Shot(7.6,build,lab)],sound,ws=.5)
