from play import *
# dollhouse cutaway: grandma upstairs, the basement filling up below
ST=[2.3,4.3,6.2,8.0,9.7]; END=11.6
def build():
    # shell
    box(0,2.2,-1,12,.2,14,mat('#1d2a4a',.9),0); wd=hatch('#a86a42'); 
    box(0,1.9,4.35,5.6,.1,3.6,mat('#e0a86a',.9),0); box(0,1.9,.0,5.6,.1,3.9,mat('#4d3e70',.9),0); box(0,.6,3.95,5.6,2.8,.38,wd,.02); box(0,.6,-.4,5.6,2.8,.42,wd,.02); box(0,.6,7.95,5.6,2.8,.35,wd,.02); [box(e*2.62,.6,-.4,.3,2.8,8.7,wd,.02) for e in(-1,1)]; grp()
    # living room
    with at(-1.05,.5,4.33,14,1.9): armchair('#7d3f4d')
    grp(); box(1.35,.9,4.33,1.3,.9,.75,mat('#6a3f22',.5),.04); C,cf=None,None
    with at(1.35,.75,5.08,0,2.5): crt('#8fc4ff',1.5,lines=0)
    grp(); frame(-1.3,1.84,6.5,.8,.8,'#6fa87a'); 
    with at(.15,1.0,4.33,0,3.0): lamp(0,0,0,power=9)
    G=Actor(-1.0,.0,4.28,k=.66,**GRAN); grp()
    # basement
    K=Actor(-.2,-.35,.02,k=.72,**KID); P=[]
    def add(f):
        with rig() as r: f()
        P.append(r); grp(); return r
    a0=add(lambda:deskpc(-1.75,.7,0,w=1.3,k=3.1))
    a1=add(lambda:deskpc(.0,1.2,0,w=1.2,k=2.9)); a1b=add(lambda:deskpc(1.55,.7,0,w=1.3,k=3.1,scr='#6fd3ff'))
    with rig(1.9,.0,0) as a2: S1,f1=c_server(0,.6,0,k=.62)
    P.append(a2); grp(); crew=[Actor(1.05,-.7,.02,k=.68,**RED),Actor(-1.55,-.7,.02,k=.68,**BOSS)]
    a4=add(lambda:([box(-2.2+i*.42,-1.25,.02+(j*.24),.38,.26,.22,mat('#6fb27a',.6),.02) for i in range(4) for j in range(3-i//2)]))
    grp()
    with rig() as rl: point(-1.8,-2,3,420,'#ff2a2a',.3)
    with rig() as bl: point(1.8,-2,3,420,'#2a5aff',.3)
    area(-3.5,-7,8,4,900,'#ffe2b8',(0,0,4)); area(4,-7,3,3,420,'#8fb4ff',(0,0,1.5)); point(0,-1.0,3.4,60,'#c8a8ff',.3)
    def upd(t):
        cam((.8,-19,4.6),(0,0,3.75),9.3-.35*ease(t/12)); al=t>ST[4]+.5 and t<END
        a0.show(True); pop(a1,t,ST[0]+.9); pop(a1b,t,ST[0]+1.05); t>=ST[1]+.9 and a1b.show(False); pop(a2,t,ST[1]+.9); lights(S1,t); f1.set((0,0),'smile',0,blinks(t)); pop(a4,t,ST[3]+.8)
        for c,t0 in zip(crew,(ST[2]+.8,ST[2]+1.05)):
            c.root.show(t>=t0); c.set(t,mood='smile' if not al else 'fear',look=(0,.8) if al else (0,0),L=(150,20,20) if ST[3]<t<ST[4] else (15,16,10),R=(150,20,20) if ST[3]<t<ST[4] else (15,16,10),z=hop(t,3,.1) if ST[3]+.7<t<ST[4] else 0,seed=ord(str(t0)[0]))
        ask=[a for a in [.35]+[s for s in ST] if a<=t<a+.75]; ans=[a for a in [.35]+[s for s in ST] if a+.75<=t<a+1.5]
        down=t>END-.1; G.set(t,mood='smile' if not down else 'flat',talk=bool(ask),look=(.7,0) if not ask else (.3,-.8),head=(12,0,0) if ask else (0,0,0),L=(60,-10,75),R=(60,-10,75),seed=2,rz=14)
        K.set(t,mood='smile' if ans or t<1 else 'mad' if not al else 'fear',talk=bool(ans),look=(0,.9) if ask or ans else (-.7,-.2),L=(20,16,10),R=(140,14,30) if ans else (60+12*math.sin(t*30),6,40),wide=1.15 if al or down else 1,seed=1)
        f=int(t*5)%2; rl.show(al and f==0); bl.show(al and f==1)
        if down: G.set(t,x=0,mood='flat',look=(.2,-1),head=(16,0,0),talk=END+.2<t<END+1.5,L=(60,-10,75),R=(60,-10,75),rz=14)
        upd.pts={'g':(-1.0,0,6.45),'k':(-.2,-.4,2.35)}
    return upd
QA=[('DOING HOMEWORK, DEAR?','YES, GRANDMA!'),('STILL HOMEWORK?','YES! MATH!'),('WHAT IS THAT HUM?','THE CALCULATOR!'),('WHO IS DOWN THERE?','STUDY GROUP!'),('WHY THE MUSIC?','WE LOVE MATH!'),('ARE THOSE SIRENS?','GOOD GRADES!')]
def lab(d,t,p):
    if t<2.2: title(d,["GRANDMA THINKS YOU'RE",'DOING HOMEWORK'],14,{1:YE})
    for (q,a),s in zip(QA,[.35]+ST):
        if s<=t<s+1.75 and t<END-.05: bubble(d,112,62 if s<1 else 40,[q],(p['g'][0],p['g'][1]-2) if s>=1 else (p['g'][0],96),u=(t-s)/.5); t>s+.75 and bubble(d,150,250,[a],(p['k'][0],p['k'][1]+0),u=(t-s-.75)/.35)
    if t>END+.1: bubble(d,118,36,['THAT IS A LOT','OF HOMEWORK.'],(p['g'][0],p['g'][1]-2),u=(t-END-.1)/.9)
def sound(m):
    m.music('sotano3',0,16,.15,ST[4]+.5); m.music('tension',ST[4]+.5,0,.2,END); m.put(edge(nz(END,300,1800)*(.5+.5*np.sin(PI2*2*tt(END))),.2,.2),0,.025,.5)
    for i,s in enumerate([.35]+ST): blip(m,s,8,420,.36,i+2,pan=-.2); blip(m,s+.75,5,300,.42,i+20,pan=.1)
    for i,s in enumerate((ST[0]+.9,ST[1]+.9,ST[2]+.8,ST[2]+1.05,ST[3]+.8)): popsfx(m,s,260+50*i)
    m.put(edge(tone([110,220],8),.5,.2),ST[1]+.9,.05); m.put(siren(END-ST[4]-.5),ST[4]+.5,.16); m.put(thud(60,.8,5),END,1.1); blip(m,END+.2,12,400,.4,99); m.put(edge(nz(.3,60,300),.05,.1),END+.1,.3)
import px; ENDY[0]=188
main('homework',[Shot(END+3.0,build,lab)],sound,ws=.45)
