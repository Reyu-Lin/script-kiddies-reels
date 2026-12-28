from play import *
V=Voice('porsche',["In 1990, a radio station gave away a Porsche.","Caller number one hundred and two wins.","So the whole city picked up the phone.","One hacker had a better idea. He took over all twenty five phone lines.","Every call was blocked. Except his.","He won the car.","Then the F B I caught him. Fifty one months in prison.","In my game, you only lose your save file.","Full game and free demo on itch dot io."],gap=[.2,.2,.3,.25,.3,.5,.35,.2,0])
T=V.t; TT=V.end+.4
def car(c='#d8322a'):
    m=mat(c,.25,0,.1); box(0,0,.42,4.6,1.9,.62,m,.22); box(.25,0,.95,2.2,1.6,.62,m,.26); box(.25,-.02,1.05,1.9,1.64,.42,mat('#1a2236',.15),.14); box(-2.1,0,.42,.6,1.8,.4,m,.18); grp()
    for x in(-1.45,1.45): cyl(x,-.72,.31,.46,.3,mat('#17181d',.6),rot=(90,0,0)); cyl(x,-.86,.41,.25,.1,mat('#c9ced4',.25,0,.7),rot=(90,0,0))
    grp(); box(-2.32,-.55,.62,.1,.36,.16,mat('#fff6d8',.3,3),.04); box(2.3,-.55,.66,.08,.4,.14,mat('#ff3a2a',.3,2),.03); box(0,-.97,.6,1.0,.02,.05,'#a8241e',0)
X=dict(stage=0,city=16,lab=32,jail=48)
def build():
    basement('#4a4a8a','#5a4a5a'); [warm(1.05,x) for x in X.values()]
    # stage with turntable
    cyl(0,-.2,0,2.35,.3,mat('#c9ced4',.3,0,.3),bev=.05); grp()
    with rig(0,-.2,.3,0,.92) as C: car()
    with rig(0,1.9,4.7) as sg: box(0,0,0,4.2,.1,1.3,mat('#1d2438',.5),.08); box(0,-.06,.1,4.0,.05,1.1,mat('#e0364a',.4,.5),.06)
    grp(); hats=[]
    # city: 12 people with phones
    P=[]; r=random.Random(3); sp=[KID,RED,GRAN,BOSS,dict(top='#e07a3a',hair='#f0c04a',style='spike'),dict(top='#c85a7a',hair='#7a3a20',style='long',skin='#e8b590'),dict(top='#4aa06a',hair='#1d1a22',style='mohawk',skin='#a8714c'),dict(top='#3a8a9a',hair='#c9ced4',style='bald',skin='#c98d63')]
    for i in range(8):
        x=16-1.65+1.1*(i%4)+(.35 if i>3 else -.1); y=(-1.4 if i<4 else .9); 
        if i>3: box(x,y,0,1.1,1.0,1.5,mat('#3a3a6a',.7),.03); grp()
        P.append(Actor(x,y,0 if i<4 else 1.5,k=.72,**sp[i]))
    hs=[]
    for i,p in enumerate(P):
        with rig(16-1.65+1.1*(i%4)+(.35 if i>3 else -.1)+.52,(-1.4 if i<4 else .9)-.35,(1.75 if i<4 else 3.25)) as h: limb([(0,0,-.22),(.05,0,0),(0,0,.22)],.06,mat('#b8322c',.4)); sph(0,-.02,.24,.1,mat('#b8322c',.4)); sph(0,-.02,-.24,.1,mat('#b8322c',.4))
        hs.append(h); grp()
    # lab: board of 25 lines
    box(32,1.8,3.0,4.3,.12,4.4,mat('#22283a',.5),.08); grp(); L=[]
    for i in range(25):
        x=32-1.6+.8*(i%5); z=6.75-.78*(i//5)
        with rig(x,1.68,z) as g: sph(0,0,0,.26,mat('#5dff8a',.4,1.6),(1,.4,1))
        with rig(x,1.68,z) as q: sph(0,0,0,.26,mat('#ff3a3a',.4,1.6),(1,.4,1))
        L.append((g,q)); grp()
    box(32,-.3,1.25,3.4,1.0,.12,mat('#8a5a38',.5,bump=3),.03)
    with at(32,-.6,1.37,0,3.2): keyb()
    H=Actor(32,.6,.1,k=1.05,top='#22262f',hair='#4a3020',style='curly',skin='#f0c6a6',glasses='#2a2f3a'); H2=Actor(1.45,-1.9,0,k=.72,top='#22262f',hair='#4a3020',style='curly',skin='#f0c6a6',glasses='#2a2f3a')
    # jail
    box(48,2.0,-1,9.8,.1,16,mat('#7a8494',.9),0); J=Actor(48,-.4,0,k=1.12,top='#f08a2a',leg='#f08a2a',hair='#4a3020',style='curly',skin='#f0c6a6',glasses='#2a2f3a'); [cyl(48-2.3+i*.8,-2.3,0,.09,9,mat('#3a4150',.35,0,.4)) for i in range(7)]; F1=Actor(49.55,.6,.0,k=1.05,top='#23262f',leg='#23262f',hair='#1b1512',skin='#c98d63',tie='#3a62d8',glasses='#0c0c10')
    F=[]
    r=random.Random(9)
    for i in range(26):
        with rig() as c: box(0,0,0,.13,.03,.13,mat(['#ffcf3a','#ff5a7a','#5dc8ff','#5dff8a'][i%4],.4,.6),0)
        F.append((c,r.uniform(-2.3,2.3),r.uniform(0,1),r.uniform(0,6)))
    def upd(t):
        s=0 if t<T[2]-.05 else 1 if t<T[3]-.05 else 2 if t<T[5]-.05 else 0 if t<T[6]-.05 else 3
        won=T[5]-.05<=t<T[6]-.05; x=[X['stage'],X['city'],X['lab'],X['jail']][s]
        C.set(rz=-25+t*22 if not won else -20+8*math.sin(t*9),z=hop(t,3,.06) if won else 0); H2.root.show(won); won and H2.set(t,mood='smile',L=(160,25,10),R=(160,25,10),z=hop(t,3,.2))
        for c,a,b,ph in F: u=(t-T[5]-b*.4)/1.6; c.show(won and u>0); c.set(a,-1.5+.3*math.sin(ph),6.6-6.6*u,rx=u*400+ph*50,ry=u*300)
        for i,p in enumerate(P):
            blk=False; p.set(t,mood='smile' if (int(t*3)+i)%5 else 'mad',talk=(int(t*4)+i)%3==0,R=(132,-6,92),L=(0,12,0) if i%2 else (150,20,20),z=hop(t+i*.13,2.4,.08)/.72,look=(.3,.2),seed=i); hs[i].set(0,0,hop(t+i*.13,2.4,.08))
        k=int(26*seg(t,T[3]+2.0,T[4]-.3)); me=t>T[4]+1.0
        for i,(g,q) in enumerate(L): taken=i<k; mine=i==12 and me; g.show(not taken or mine); q.show(taken and not mine); mine and g.set(k=1.25+.15*math.sin(t*20))
        H.set(t,mood='smug' if t>T[4] else 'mad',look=(0,-.7) if t<T[4]+.9 else (0,0),L=(60+10*math.sin(t*37),2,36),R=(60+10*math.cos(t*40),2,36),lean=4)
        J.set(t,mood='sad',look=(.6,0) if t<T[7] else (0,0),L=(70,10,20),R=(70,10,20)); F1.set(t,mood='smug',look=(-.8,0),R=(60,-20,90),L=(60,-20,90))
        upd.pts={'sg':(0,1.8,5.35)}; upd.s=s
        cam((x+.9,-19,4.6),(x+(.35 if s==3 else 0),0,[2.75,3.05,3.5,3.05][s]),7.6 if s!=2 else 8.4)
    return upd
def lab(d,t,p):
    if t<T[1]+.1: title(d,['HE HACKED A RADIO','TO WIN A PORSCHE'],130,{1:YE})
    st=t<T[2]-.05 or T[5]-.05<=t<T[6]-.05
    if st: txt(d,(p['sg'][0],p['sg'][1]),'CALLER 102' if t<T[5] else 'YOU WIN!',F24,WH,None)
    V.cap(d,t,222 if st else 350,skip=(8,))
    if T[1]+.3<t<T[2]-.05: tag(d,135,142,'KIIS-FM','LOS ANGELES, 1990',None,seg(t,T[1]+.3,T[1]+.8))
def sound(m):
    V.put(m); m.music('local3',0,6,.17,T[6]-.1); m.music('sotano1',T[6],20,.14)
    for i in range(9): m.put(edge(tone([1900,2400],.35)*(np.sin(PI2*20*tt(.35))>0),.01,.02),T[2]+i*.22,.1,-.6+.15*i)
    for i in range(25): m.put(click(),T[3]+2.0+i*(T[4]-.3-T[3]-2.0)/26,.8)
    for i,f in enumerate((523,659,784,1047)): m.put(tone([f,f*2],.5,4),T[5]+i*.08,.35)
    m.put(nz(1.6,600,6000)*ex(1.6,1.5),T[5],.2); m.put(thud(70,.8,5),T[6],1.2); m.put(tone([310,740],.9,4),T[6],.35); m.put(siren(1.6),max(0,T[6]-.2),.1)
import px; ENDY[0]=322; px.ENDT=round(TT-T[8],2)
if __name__=='__main__': main('porsche',[Shot(round(TT*12)/12,build,lab)],sound,ws=.5)
