from play import *
# evolution of the hideout: basement -> garage -> office -> server floor -> penthouse -> back to the basement
D=2.0; N=6
YR=[('1995','GRANDMA\'S BASEMENT','RENT: 0. DIGNITY: 0.'),('1997','A GARAGE','SMELLS LIKE MONEY. AND OIL.'),('2001','A REAL OFFICE','THERE IS A PLANT NOW'),('2010','A SERVER FLOOR','40 FANS. NO SLEEP.'),('2026','THE PENTHOUSE','THE POLICE CAN SEE IT TOO'),('2026','A DAY LATER','GRANDMA KEPT YOUR ROOM')]
def build():
    X=[0,20,40,60,80,100]; wl=['#5b4a78','#7a7a6a','#dfe0d8','#1d2a4a','#e8dcc8','#5b4a78']; fl=['#5a4032','#5a5a5a','#8a93a5','#2a3044','#a87848','#5a4032']
    for x,w,f in zip(X,wl,fl): box(x,2.2,-1,18,.2,16,mat(w,.9,bump=2),0); box(x,0,-1.1,18,12,1.1,mat(f,.6,bump=2),0); warm(1.0 if x!=60 else .7,x)
    grp()
    for x in(0,100): deskpc(x-1.4,1.0,0,w=1.6,k=3.4); box(x+1.6,1.4,0,1.0,.8,1.0,mat('#b98a5a',.8),.02); box(x+1.6,1.4,1.0,.8,.7,.7,mat('#c99a68',.8),.02); shelf(x+1.0,1.95,4.6,2.0,seed=3); grp()
    # garage
    box(20,1.95,0,4.8,.12,4.6,mat('#a8b0b8',.5),.02); [box(20,1.86,.2+i*.9,4.6,.05,.08,'#7a8288',0) for i in range(5)]; [cyl(18.3,.9,.0+i*.36,.62,.34,mat('#22252c',.8)) for i in range(4)]; deskpc(21.5,.8,0,w=1.6,k=3.4,scr='#ffb84d'); grp()
    # office
    [box(40-1.9+i*1.9,1.95,3.4,1.5,.08,2.2,mat('#8fc4e8',.3,.5),.02) for i in range(3)]; plant(38.0,1.2,0,4.6); deskpc(41.4,.8,0,w=1.7,k=3.4,scr='#6fd3ff'); grp()
    SV=[]
    for i,xx in enumerate((58.1,59.6,60.4+.9,62.4)): R,f=c_server(xx,1.0,0,k=.78); SV.append((R,f)); grp()
    # penthouse
    box(80,2.05,2.0,4.9,.08,4.2,mat('#1c2a5a',.4,.4),.02); r=random.Random(6); [box(80-2.3+i*.4,1.96,2.0,.34,.05,r.uniform(.6,2.4),mat('#2f3f78',.6),0) for i in range(12)]; [box(80+r.uniform(-2.2,2.2),1.92,2.1+r.uniform(0,1.5),.06,.03,.1,mat('#ffd87a',.4,3),0) for _ in range(34)]; grp()
    with at(81.2,1.0,0,-10,2.6): sofa(1.4,'#d8683c')
    cyl(78.4,.8,0,.35,2.0,mat('#f1ece0',.4)); sph(78.4,.8,2.4,.42,mat('#ffcf3a',.25,.1,.7)); grp()
    A=[Actor(x+(0 if j not in(5,) else -.1),-.7,0,k=1.05,**s) for j,(x,s) in enumerate(zip(X,(KID,dict(KID,top='#6a7a4a',hood='#6a7a4a'),dict(KID,hood=None,style='short',top='#f1ece0',tie='#2f6bff'),dict(KID,top='#22262f',hood='#22262f',glasses='#5dff8a'),dict(KID,hood=None,style='short',top='#7a2a5a',glasses='#17130f'),KID)))]; G=Actor(101.5,-.9,0,k=.95,**GRAN)
    with rig() as rl: point(78,-3,5,1800,'#ff2a2a',.3)
    with rig() as bl: point(82,-3,5,1800,'#2a5aff',.3)
    def upd(t):
        i=min(5,int(t/D)); v=t-i*D; x=X[i]; cam((x+.9,-19,4.6),(x+(.3 if i==5 else 0),0,2.95),7.6-.35*ease(v/D)); m=['smile','smug','smile','mad','smug','sad'][i]
        for j,a in enumerate(A): a.set(t,mood=m if not(i==4 and v>1.2) else 'fear',look=(0,0) if i!=5 else (.7,0),L=[(20,14,20),(75,0,75),(150,20,20),(60,0,40),(75,0,75),(8,10,5)][j],R=[(150,15,20),(75,0,75),(20,14,20),(60,0,40),(75,0,75),(8,10,5)][j],wide=1.2 if i==4 and v>1.2 else 1,seed=j)
        G.set(t,mood='smile',look=(-.7,0),L=(70,-12,80),R=(70,-12,80)); [ (lights(R,t),f.set((0,0),'smile',0,blinks(t,k))) for k,(R,f) in enumerate(SV) ]; al=i==4 and v>1.2; f_=int(t*6)%2; rl.show(al and f_==0); bl.show(al and f_==1)
    return upd
def lab(d,t,p):
    i=min(5,int(t/D)); v=t-i*D; y,a,b=YR[i]; txt(d,(W/2,36-round(4*max(0,1-v*7))),y,ImageFont.truetype('/home/claude/px/Silkscreen.ttf',40),YE,ow=2); txt(d,(W/2,68),a,V16,WH); v>.4 and txt(d,(W/2,88),b,V16,(190,220,255))
def sound(m):
    for i,(n,s) in enumerate((('sotano1',0),('local1',0),('oficina1',0),('neon1',0),('titulo',0))): m.music(n,i*D,s,.2,(i+1)*D)
    m.music('sotano1',5*D,0,.2)
    for i in range(N): m.put(thud(75,.4,9),i*D,1.1); m.put(tone([392*2**(i*2/12),588*2**(i*2/12)],.3,7),i*D,.25); m.put(edge(nz(.12,800,6000),.02,.07),max(0,i*D-.06),.25)
    m.put(siren(.85),4*D+1.15,.13); sting(m,5*D+.02)
main('hideout',[Shot(N*D+1.6,build,lab)],sound,ws=.5)
