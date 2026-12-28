from play import *
ER=[('1975','PASSWORD','"CAT"',.0),('1985','6 LETTERS','"CATCAT"',.0),('1995','ADD A NUMBER','"CATCAT1"',.0),('2005','ADD A SYMBOL','"CATCAT1!"',0),('2015','NOT YOUR LAST 10','"CATCAT2!"',0),('2020','CODE BY PHONE','"CATCAT2!" + 918 204',0),('2026','CODE, FACE, FINGER','AND 9 TRAFFIC LIGHTS',0),('2100','PROVE YOU ARE HUMAN','"MEOW"',0)]
D=1.42
def build():
    basement('#5a7a9a','#5a4a42'); warm(1.05); box(0,-.4,0,6,2.0,1.4,mat('#8a5a38',.5,bump=3),.05); grp(); C,cf=c_crt(-.95,-.2,1.42,k=.92); grp(); K=Actor(1.25,-.55,.0,k=1.05,**KID); grp(); L=[]
    # a new padlock drops on the monitor in every era
    for i in range(8):
        with rig(-1.45+(i%4)*.97,-1.0,4.25-(i//4)*0+.86*(i//4)) as r: box(0,0,0,.52,.24,.44,mat(['#ffcf3a','#c9ced4','#ff8a4a','#5dc8ff'][i%4],.3,0,.4),.06); tube([(-.16,0,.4),(-.16,0,.62),(0,0,.76),(.16,0,.62),(.16,0,.4)],.05,mat('#8a93a5',.3,0,.6)); cyl(0,-.12,.14,.06,.06,mat(INK),rot=(90,0,0))
        L.append(r); grp()
    with rig(-.2,-1.2,1.42) as ct:
        with at(k=2.6): cat('#e08b3a')
    def upd(t):
        i=min(7,int(t/D)); v=t-i*D; cam((.8,-19,4.8),(0,0,3.25),8.2)
        for j,r in enumerate(L): u=t-j*D-.12; r.show(u>0 and i<7 and j>0 or (j==0 and u>0 and i<7)); r.set(0,0,2.6*(1-min(1,u/.2))**2 if u<.2 else 0,sz=boing(u-.2,.3) if u>.2 else 1)
        cf.set((.9,0),'smile' if i<1 else 'flat' if i<4 else 'mad',.5 if v<.5 and int(v*12)%2 else 0,blinks(t,2)); ct.show(i==7)
        m=['smile','smile','flat','flat','mad','sad','fear','smug'][i]; a=60+14*math.sin(t*34); K.set(t,mood=m,look=(-.8,.1) if v<.95 else (0,0),L=(a,-5,40) if i<6 else (130,20,60) if i==6 else (10,14,10),R=(a,-5,40) if i<6 else (130,20,60) if i==6 else (10,14,10),wide=1.15 if i==6 else 1)
    return upd
def lab(d,t,p):
    i=min(7,int(t/D)); v=t-i*D; y,a,b,_=ER[i]; txt(d,(W/2,34-round(4*max(0,1-v*7))),y,ImageFont.truetype('/home/claude/px/Silkscreen.ttf',40),YE,ow=2); txt(d,(W/2,64),a,V16,WH); v>.25 and txt(d,(W/2,364),b[:int((v-.2)*34)],F16 if len(b)<13 else V16,(120,255,190),ow=2)
    if t<D: txt(d,(W/2,86),'YOUR PASSWORD, 1975 TO 2100',V16,WH)
def sound(m):
    m.music('neon2',0,6,.18)
    for i in range(8): m.put(thud(75,.35,9),i*D,1.); i<7 and (m.put(click(),i*D+.3,1.2),m.put(thud(240,.12,25),i*D+.3,.8)); [m.put(key(),i*D+.45+j*.08,.7) for j in range(6)] if i<7 else None; m.put(tone([392*2**(i*2/12)],.25,8),i*D,.22)
    q=tt(.5); m.put(edge(np.sin(PI2*np.cumsum(620+260*np.sin(PI2*1.0*q))/44100)*.6+.3*np.sin(PI2*2*np.cumsum(620+260*np.sin(PI2*1.0*q))/44100),.05,.12),7*D+.35,.5)
ENDY[0]=330
import px; px.ENDT=1.5
main('logins',[Shot(round((8*D+1.3)*12)/12,build,lab)],sound,ws=.5)
