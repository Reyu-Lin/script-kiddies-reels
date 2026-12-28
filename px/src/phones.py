from play import *
# evolution: what a phone does to you
D=1.9
YR=[('1950','PHONES','ARE ON THE WALL'),('1985','PHONES','WEIGH LIKE A BRICK'),('1995','PAGERS','YOU MUST CALL BACK'),('2000','TINY PHONES','BATTERY: 1 WEEK'),('2010','SMARTPHONES','BATTERY: LUNCH'),('2026','THE PHONE','IS ASKING FOR YOU')]
def build():
    wl=['#c9a86a','#c86a7a','#4a8a8a','#6a8ad0','#dfe0d8','#2a2f4a']; fl=['#7a4d38','#6a4a5a','#5a4a42','#5a6a8a','#a89888','#22283a']
    for j in range(6): x=20*j; box(x,2.2,-1,18,.2,16,mat(wl[j],.9,bump=2),0); box(x,0,-1.1,18,12,1.1,mat(fl[j],.6,bump=2),0); warm(1.05 if j<5 else .6,x)
    grp(); bk=mat('#22262f',.4)
    box(1.35,1.9,2.6,1.0,.5,1.7,mat('#17181d',.35),.1); cyl(1.35,1.6,3.6,.33,.08,mat('#f1ece0',.4),rot=(90,0,0)); limb([(.72,-1.15,2.5),(.84,-1.2,2.9),(.74,-1.15,3.3)],.11,bk); sph(.62,-1.12,2.46,.2,bk); sph(.64,-1.12,3.34,.2,bk); tube([(.75,-1.1,2.3),(1.2,-.6,1.4),(1.5,.4,1.8),(1.35,1.6,2.6)],.04,bk); grp()
    P=[]
    with at(20.72,-1.25,2.35): box(0,0,0,.5,.6,1.5,mat('#e8e0cc',.4),.06); box(0,-.02,1.5,.12,.12,1.2,bk,.03); box(0,-.31,.5,.36,.03,.6,mat('#3a3f4b',.4),.02)
    grp(); box(40.55,-1.55,1.62,.55,.28,.4,mat('#2f6bff',.4),.05); box(40.52,-1.7,1.75,.4,.03,.18,mat('#a8e890',.4,1),.02); grp()
    with at(60.72,-1.25,2.75): box(0,0,0,.26,.2,.55,mat('#4a5a7a',.35),.06); box(0,-.11,.3,.18,.02,.16,mat('#a8e890',.4,1),.01)
    grp()
    with at(80.0,-1.6,1.75): box(0,0,0,.62,.08,1.1,bk,.06,(-20,0,0)); 
    with at(80.0,-1.66,1.8): box(0,0,0,.52,.03,.95,mat('#8fe0ff',.4,2.5),.03,(-20,0,0))
    grp()
    with rig(100.85,-.4,0) as BG: box(0,0,.35,2.1,.45,4.0,bk,.2); box(0,-.24,.55,1.85,.03,3.6,mat('#4a7aff',.4,1.0),.12); feet(.45,l=.15); grp(); bf=Face(0,-.27,2.7,1.15)
    grp(); SP=[GRAN,dict(BOSS,top='#e8e0d0',tie='#e0364a'),dict(KID),dict(KID,hood=None,style='spike',top='#3a3a4a'),dict(KID,hood=None,style='short',top='#7a9a5a',glasses='#17130f'),dict(KID,hood=None,style='short',top='#f1ece0',skin='#e8c8b0')]
    SP[0]=dict(top='#d06a6a',leg='#3a3a4a',hair='#5a3018',style='bun',skin='#f0c6a6')
    A=[Actor(20*j+(0 if j<5 else -1.45),-.6,0,k=1.05 if j<5 else .8,**sp) for j,sp in enumerate(SP)]
    ph=dict(R=(133,-6,92)); lp=dict(L=(70,-18,85),R=(70,-18,85))
    def upd(t):
        i=min(5,int(t/D)); v=t-i*D; x=20*i; cam((x+.9,-19,4.6),(x,0,2.9),7.4-.35*ease(v/D))
        ps=[dict(mood='smile',**ph),dict(mood='mad',**ph,rz=0),dict(mood='fear',look=(.4,-.8)),dict(mood='smug',**ph),dict(mood='flat',look=(0,-.8),head=(10,0,0),**lp),dict(mood='flat',look=(.8,.3),head=(0,0,0))]
        for j,a in enumerate(A): a.set(t,seed=j,talk=j in(0,1,3) and int(t*3)%2==0,**dict(dict(look=(0,0)),**ps[j]))
        BG.set(0,0,hop(t,1.5,.08)); bf.set((-.9,-.4),'smile',0,blinks(t))
    return upd
def lab(d,t,p):
    i=min(5,int(t/D)); v=t-i*D; y,a,b=YR[i]; txt(d,(W/2,36-round(4*max(0,1-v*7))),y,ImageFont.truetype('/home/claude/px/Silkscreen.ttf',40),YE,ow=2); txt(d,(W/2,68),a,V16,WH); v>.35 and txt(d,(W/2,88),b,V16,(190,220,255))
def sound(m):
    m.music('local2',0,4,.17,5*D); N=6
    m.put(edge(tone([440,480],.35,0)*.6,.01,.03),.1,.3); m.put(edge(tone([697,1209],.12,0)),D+.25,.25); [m.put(edge(tone([2730],.07,0),.003,.01),2*D+.2+j*.1,.22) for j in range(6)]; [m.put(edge(np.sign(tone([f],.09,0))*.4,.003,.01),3*D+.2+j*.11,.2) for j,f in enumerate((988,880,587,659,740))]; m.put(tone([1047,1568],.3,6),4*D+.2,.3); sting(m,5*D+.05)
    for i in range(N): m.put(thud(75,.4,9),i*D,1.1); m.put(edge(nz(.12,800,6000),.02,.07),max(0,i*D-.06),.25)
main('phones',[Shot(6*D+1.6,build,lab)],sound,ws=.5)
