from play import *
# evolution of the hacker desk: same camera, a new era every 1.3 s
ERAS=[('1975','ONE BLINKING LIGHT'),('1985','GREEN TEXT'),('1995','STICKERS ON EVERYTHING'),('2005','3 MONITORS'),('2015','LIGHTS EVERYWHERE'),('2026','AI DOES IT'),('2100','STILL NEEDS A REBOOT')]
D=1.45; W_ALL=['#8a6a3a','#5a6a4a','#6a5aa0','#4a6a8a','#2a2440','#3a4a5a','#101830']
def era(i):
    m=mat
    if i==0: box(0,0,0,1.7,1.0,.75,m('#3a62a0',.4),.05); box(0,-.52,.1,1.5,.04,.55,m('#1d2230',.4),.02); [box(-.6+j*.17,-.55,.42,.08,.04,.08,m('#ff4d3a',.4,4 if j%3 else .2),.01) for j in range(8)]; [box(-.6+j*.17,-.55,.2,.06,.08,.12,'#c9ced4',.01) for j in range(8)]
    if i==1:
        with at(0,.1,0,0,3.4): crt('#2dff66',1.6,lines=6)
        with at(0,-.75,0,0,2.4): keyb()
    if i==2:
        with at(-.35,.1,0,0,3.4): crt('#6fd3ff',1.3,lines=3)
        with at(1.25,.1,0,0,3.2): tower()
        with at(-.35,-.75,0,0,2.4): keyb()
        [sph(-.98+.2*k,-.62,1.62-.0*k,.07,m(c,.5),(1,.3,1)) for k,c in enumerate(('#ff4d9a','#ffc83a','#5dff8a','#ff6a3a'))]; [floppy(1.0+.05*k,-.6,.02+.05*k,c,k*17,k=2) for k,c in enumerate(('#e04d8a','#2f6bff','#ffb02e'))]
    if i==3:
        for x,r in((-1.25,22),(0,0),(1.25,-22)):
            with at(x,.15+abs(x)*-.18,0,r): box(0,0,0,.5,.4,.06,'#22252c',.02); box(0,0,.05,.1,.1,.4,'#22252c',.02); box(0,-.05,.4,1.2,.1,.95,m('#22252c',.4),.03); box(0,-.11,.46,1.08,.02,.82,m('#3f8fe0' if x else '#5dff8a',.3,1.0),.01)
        with at(0,-.75,0,0,2.4): keyb()
    if i==4:
        box(0,0,.3,2.6,.1,1.15,m('#15161c',.4),.03); box(0,-.06,.35,2.5,.02,1.05,m('#9a3aff',.3,1.2),.01); box(0,0,0,.6,.5,.06,'#15161c',.02); box(0,.05,.05,.12,.1,.3,'#15161c',.02); [box(-.75+j*.3,-.75,0,.28,.4,.09,m(c,.4,1.8),.02) for j,c in enumerate(('#ff3a5a','#ffb02e','#5dff8a','#3ad0ff','#9a5aff','#ff5ac0'))]
        for x in(-1.7,1.7): box(x,.3,0,.12,.12,2.4,m('#ff3ac0' if x<0 else '#3ad0ff',.4,3),.03)
    if i==5: box(0,0,.02,1.3,.9,.05,m('#c9ced4',.3,0,.5),.03); box(0,.42,.06,1.3,.05,.85,m('#c9ced4',.3,0,.5),.03,(-12,0,0)); box(0,.375,.11,1.2,.03,.74,m('#f1ece0',.3,.8),.01,(-12,0,0)); tube([(0,.3,.3),(.25,.3,.5),(0,.3,.7),(-.25,.3,.5)],.035,m('#ff8a5a',.4,1.5),cyclic=True); mug(.95,-.1,0) 
    if i==6: sph(0,0,1.0,.55,m('#6fe0ff',.2,1.3)); [tube([(r*math.cos(a),r*.5*math.sin(a),1.0+.28*math.sin(a+q)) for a in[j*6.283/24 for j in range(24)]],.03,m('#ffffff',.3,3),cyclic=True) for r,q in((.85,0),(1.1,1.5))]; cyl(0,0,0,.5,.12,m('#8a93a5',.3,0,.6),.35)
def build():
    warm(1.05); box(0,0,-1.1,60,12,1.1,mat('#5a4032',.7,bump=3),0); WL=[]
    for i,c in enumerate(W_ALL):
        with rig() as w: box(0,2.0,-1,12,.2,14,mat(c,.9,bump=2),0)
        WL.append(w)
    grp(); box(0,-.7,1.25,4.4,1.9,.14,mat('#8a5a38',.5,bump=3),.03); [box(e*2.0,-.7,0,.18,1.6,1.25,'#6a4228',.02) for e in(-1,1)]; grp(); E=[]
    for i in range(7):
        with rig(0,-.75,1.39) as e:
            with rig() as q: era(i); grp()
        E.append((e,q))
    HAIR=[dict(style='long',hair='#6a3f22',top='#c8842a'),dict(style='curly',hair='#2a1a12',top='#c8342c'),dict(KID),dict(style='spike',hair='#1a1a22',top='#1d1a22'),dict(style='hood',hood='#2a2a3a',hair='#3a2518',top='#2a2a3a'),dict(style='short',hair='#3a2518',top='#8a93a5',glasses='#2a2f3a'),dict(style='bald',hair='#c9ced4',top='#dfe6f0',skin='#a8d8c0')]
    A=[Actor(0,1.05,.95,k=1.12,**h) for h in HAIR]; area(0,-8,2,5,300,'#ffffff',(0,0,3))
    def upd(t):
        i=min(6,int(t/D)); v=t-i*D; cam((.8,-19,4.9),(0,0,2.85),7.4)
        for j in range(7):
            WL[j].show(j==i); E[j][0].show(j==i); A[j].root.show(j==i)
        E[i][1].set(sz=boing(v+.03,.3,2.4,6)*min(1,(v+.08)/.1),sx=1/boing(v+.03,.15,2.4,6)); 
        if i==6: E[i][1].set(0,0,.1*math.sin(t*4),rz=0)
        mood=['flat','mad','smile','flat','mad','smug','smile'][i]; A[i].set(t,z=.12*max(0,1-v*6),mood=mood,look=(0,-.7) if v<.75 else (0,0),L=(50+(10*math.sin(t*33) if i in(1,2,3,4) else 0),0,30),R=(50+(10*math.cos(t*35) if i in(1,2,3,4) else 0),0,30),seed=i)
    return upd
def lab(d,t,p):
    i=min(6,int(t/D)); v=t-i*D; pop_=round(4*max(0,1-v*7)); txt(d,(W/2,44-pop_),ERAS[i][0],ImageFont.truetype('/home/claude/px/Silkscreen.ttf',40),YE,ow=2)
    if v>.08: txt(d,(W/2,78),ERAS[i][1],V16,WH,ow=1)
    if t<D: txt(d,(W/2,102),'HACKER DESKS, 1975 TO 2100',V16,WH,ow=1)
def sound(m):
    m.music('neon1',0,10,.2)
    for i in range(7): m.put(thud(75,.4,9),i*D,1.1); m.put(tone([392*2**(i*2/12),588*2**(i*2/12)],.3,7),i*D,.3); m.put(edge(nz(.12,800,6000),.02,.07),max(0,i*D-.06),.25)
    for i,f in((1,14),(2,12),(3,14),(4,16)): [m.put(key(),i*D+.1+j*.085,.6) for j in range(f)]
main('evo',[Shot(round(7*D*12)/12+1.0,build,lab)],sound,ws=.5)
