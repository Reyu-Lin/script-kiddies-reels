from play import *
# calm loop: night in the basement, rain, music; nothing happens except tiny things
TT=16.0
def build():
    basement('#3a3a6a','#4a3830'); area(-4,-6,8,4,520,'#7a9aff',(0,0,1.5)); window(1.55,2.05,4.3,1.3,1.5,'#22387a'); r=random.Random(7); RN=[]
    for i in range(18):
        with rig(1.55+r.uniform(-.58,.58),1.97,4.35) as q: box(0,0,0,.02,.02,.16,mat('#9ac4ff',.4,1.2),0)
        RN.append((q,r.random()))
    grp(); shelf(-1.2,1.9,5.3,2.2,seed=12); box(-.2,.5,0,4.7,1.5,1.5,mat('#6a4a38',.5,bump=3),.05); 
    with at(1.0,.6,1.5,0,3.7): crt('#5dff9a',1.5,lines=4)
    with at(-1.95,.4,1.5,0,2.9): lamp(0,0,0,'#e8a13a',6)
    point(-1.8,-.6,2.6,170,'#ffb868',.35); area(1.5,-7,4,3,230,'#ffc890',(.2,0,2.4)); grp()
    with rig(-.95,-.1,1.5) as RD: box(0,0,0,1.0,.5,.7,mat('#c8453a',.4),.1); cyl(-.25,-.27,.32,.2,.06,mat('#22262f',.6),rot=(90,0,0)); box(.22,-.27,.36,.36,.04,.14,mat('#ffe2a0',.4,1.2),.02)
    grp(); K=Actor(.4,-.75,0,k=1.0,**KID); grp()
    import px; px.S.append(K.head.w); px.RIG.append(K.head)
    if 1:
        with at(0,0,.68): tube([(.8*math.cos(a),.02,.8*math.sin(a)) for a in[math.pi*i/14 for i in range(15)]],.06,mat('#e0364a',.4)); [cyl(e*.74-.1,0,-.05,.24,.2,mat('#e0364a',.4),rot=(0,90,0)) for e in(-1,1)]
    grp(); px.S.pop(); px.RIG.pop()
    with rig() as RL: point(1.55,1.2,5.0,900,'#ff2a2a',.25); point(.6,-3.4,5.6,700,'#ff2a2a',.4)
    with rig() as BL: point(1.55,1.2,5.0,900,'#2a5aff',.25); point(-.6,-3.4,5.6,700,'#2a5aff',.4)
    with rig(-1.45,-1.9,0) as ct:
        with at(k=2.4): cat('#3a3a42',sit=False,belly='#5a5a64')
    with rig(1.75,-1.5,0) as mg:
        box(0,0,0,.8,.8,.7,mat('#8a5a38',.5,bump=3),.05); cyl(0,0,.7,.2,.36,mat('#f3efe6',.4)); 
    ST=[]
    for i in range(4):
        with rig(1.75,-1.5,1.1) as s: sph(0,0,0,.12,mat('#c9d4f0',.9,.25),(1,.5,1))
        ST.append(s)
    def upd(t):
        a=2*math.pi/TT; cam((.8+.25*math.sin(a*t),-19,4.5),(0,0,3.0),7.6); al=7.0<t<10.2; w=8*math.sin(2*math.pi*t*1.25)
        if al: K.set(t,mood='fear',look=(.8,.8) if t>7.3 else (0,0),L=(0,10,5),R=(0,10,5),wide=1.15,head=(0,0,0))
        else: K.set(t,mood='smile',look=(.5*math.sin(a*2*t),-.1),head=(w,7*math.sin(a*4*t),0),L=(62+14*math.sin(2*math.pi*t*2.5),4,45),R=(62-14*math.sin(2*math.pi*t*2.5),4,45),z=.05*abs(math.sin(math.pi*t*1.25)))
        g=al and t>7.15 and t<10.0; RL.show(g and int(t*4)%2==0); BL.show(g and int(t*4)%2==1)
        for q,o in RN: u=(t*1.0*1.5+o)%1; q.set(0,0,1.3*(1-u))
        RD.set(sz=1+(0 if al else .05)*math.sin(2*math.pi*t*1.25)); ct.set(sz=1+.05*math.sin(2*math.pi*t*.375))
        for i,s in enumerate(ST): u=(t*.375+i/4)%1; s.set(.1*math.sin(u*7+i),0,1.0*u,k=max(.05,math.sin(math.pi*u)))
        upd.pts={'r':(-.95,-.2,2.35)}
    return upd
def lab(d,t,p):
    if t<5: title(d,['BASEMENT RADIO','2:00 A.M.'],24,{1:YE})
    elif 7.4<t<9.9: title(d,['DO NOT','MOVE.'],24,{1:YE})
    elif 10.4<t<13.6: title(d,['THEY WENT TO','THE WRONG HOUSE.'],24,{1:YE})
    if not 7<t<10.2:
     for i in range(3): u=(t*.375+i/3)%1; x,y=p['r']; txt(d,(x+14*math.sin(u*6+i*2),y-46*u),'o' if i%2 else '*',V16,(255,226,160))
def sound(m):
    d=TT; m.put(edge(nz(d,900,7000)*.5+nz(d,200,900)*.4,.02,.02),0,.09,.3); bpm=75; b=60/bpm; ch=[(220,277,330,415),(185,233,277,349),(147,185,220,277),(165,208,247,311)]
    for k in range(int(d/b)):
        c=ch[(k//5)%4]
        if 6.9<k*b<10.2: continue
        if k%5==0: [m.put(edge(tone([f,f*1.003],b*4.8,.7),.05,.3),k*b,.16) for f in c]; m.put(edge(tone([c[0]/2],b*2,1.2),.02,.2),k*b,.35)
        if k%2==0: m.put(thud(62,.3,11),k*b,.55)
        else: m.put(nz(.12,900,5000)*ex(.12,34),k*b,.16)
        [m.put(nz(.04,5000,9000)*ex(.04,90),k*b+j*b/2,.06) for j in(0,1)]
        f=c[(k*3)%4]*2; k%5 in(1,2,4) and m.put(tone([f,f*2],.7,4),k*b+b/2,.13,.2)
    q=siren(3.0); m.put(edge(q*np.sin(np.pi*np.arange(len(q))/len(q))**2,.2,.4),7.1,.11); m.put(thud(55,.2,16),7.2,.8); [m.put(thud(55,.2,16),7.9+i*.7,.7) for i in range(4)]; m.put(edge(tone([660,440],.3,6)),10.35,.15)
ENDY[0]=22
main('radio',[Shot(TT,build,lab)],sound,ws=.3,world='#22285a')
