# Performance review, but illegal: a boss at the desk, three crew members in turn. Text bubbles + babble.
from toon import *
def desk():
    box(0,-.2,1.55,5.4,1.5,.16,mat('#8a5a38',.5,bump=3),.04); box(-2.2,-.2,0,.7,1.3,1.55,'#7a4d2e',.03); box(2.2,-.2,0,.7,1.3,1.55,'#7a4d2e',.03); box(0,-.6,.35,3.7,.1,1.2,'#7a4d2e',.02)
def office():
    basement('#4f6a78','#6a4a38'); warm(.95)
    frame(-1.9,2.05,3.4,1.1,1.4); frame(1.9,2.05,3.4,1.1,1.4,'#4a7a9a')
S=[2.6,5.4,8.2]
def build():
    office(); desk(); grp()
    boss=Actor(0,.55,.7,k=1.2,**BOSS)
    with rig(1.7,-.5,1.72) as mg: cyl(0,0,0,.2,.42,mat('#f3efe6',.4)); cyl(0,0,.38,.16,.02,'#3b2415')
    box(-1.6,-.45,1.71,1.0,.7,.03,'#f7f3ea',.01); [box(-1.6,-.6+i*.12,1.74,.7,.03,.005,'#8a93a5',0) for i in range(4)]
    grp(); X=(20,28,36); who=[Actor(x,-.2,0,k=1.25,**c) for x,c in zip(X,(KID,RED,GRAN))]
    for x in X: warm(.8,x)
    window(21.7,2.05,3.0,1.6,2.0); frame(26.6,2.05,3.2,1.2,1.5); plant(37.9,1.3,0,4)
    def upd(t):
        if t<S[0]: cam((.9,-17,4.6),(0,0,3.3),6.7-.4*ease(t/2.6)); tk=.3<t<1.6; h=30*ease(seg(t,.25,.45)); slam=ease(seg(t,1.55,1.65)); boss.set(t,mood='mad',talk=tk,look=(0,-.3),R=(85+20*math.sin(t*9)*tk,8,20) if t<1.55 else (70,10,30),L=(60,15,40),lean=4)
        else:
            i=[j for j in range(3) if t>=S[j]][-1]; v=t-S[i]; A=who[i]
            if i==2 and v>3.0:
                w=v-3.0; cam((.9,-17,4.6),(0,0,3.3),6.3); b=ease(seg(w,.35,.6)); boss.set(t,z=-.25*b,y=.15*b,mood='fear',wide=1+.12*b,look=(0,-.2),talk=.3<w<1.2 and w>.9,L=(20,30*b+10,20),R=(20,30*b+10,20),lean=-6*b,head=(-4*b,0,0)); 
            else:
                cam((X[i]+.8,-16,4.0),(X[i],0,2.95),5.4)
                if i==0: A.set(t,mood='sad',talk=.1<v<1.3 or 2.1<v<2.6,look=(-.6,.3) if v<1.5 else (0,.1) if v<2.0 else (.9,.2),L=talkhands(t) if v<1.4 else (0,12,0),R=(110,20,120) if v>2.0 else (0,12,0),head=(0,5*math.sin(v*4),0),seed=1)
                if i==1: p=v<1.2; A.set(t,mood='smile' if p else 'fear' if v<1.75 else 'sad',talk=.1<v<.9 or 1.75<v<2.1,look=(0,.2) if p else (0,0) if v<1.7 else (0,-1),L=(160,25,15) if p else (10,12,10),R=(160,25,15) if p else (10,12,10),z=hop(v,3,.14) if p else 0,head=(0 if v<1.75 else 14,0,0),wide=1 if p else 1.1,seed=2)
                if i==2: A.set(t,mood='smile',talk=.1<v<1.4 or 1.95<v<2.7,look=(0,0),L=(70,-12,75),R=(70,-12,75) if v<1.9 else talkhands(t),head=(0,0,0) if v<1.9 else (0,12,0),seed=3)
    return upd
def lab(d,t,p):
    if t<S[0]:
        title(d,['PERFORMANCE','REVIEW, BUT','ILLEGAL'],34,{2:YE})
        if t>.35: bubble(d,135,372,['"YOU WERE LATE','TO THE CRIME."'],(135,352),u=(t-.35)/.8)
    elif t<S[1]:
        v=t-S[0]; bubble(d,135,52,['MY MOM NEEDED','THE PHONE LINE.'],(130,118),u=(v-.1)/.7) if v<1.5 else bubble(d,135,340,['"ALL NIGHT?"'],(135,398),u=(v-1.5)/.3)
        v>2.1 and bubble(d,135,52,['SHE HAS A SISTER.'],(130,118),u=(v-2.1)/.4)
    elif t<S[2]:
        v=t-S[1]; bubble(d,135,52,['I STOLE A FILE!'],(130,118),u=(v-.1)/.4) if v<1.2 else bubble(d,135,340,['"WHAT FILE?"'],(135,398),u=(v-1.2)/.3)
        v>1.75 and bubble(d,135,52,['OUR FILE.'],(130,118),u=(v-1.75)/.2)
    else:
        v=t-S[2]
        if v<1.9: bubble(d,135,46,['I ROBBED TWO BANKS','DURING BINGO.'],(130,118),u=(v-.1)/.8)
        elif v<3.0: bubble(d,135,46,['WAS THAT WRONG,','SWEETIE?'],(130,118),u=(v-1.9)/.6)
        elif v>3.25: bubble(d,135,30,['...YOU\'RE THE BOSS NOW.'],(135,112),u=(v-3.25)/.6)
def sound(m):
    m.music('oficina2',0,6,.17); m.put(thud(80,.5,7),0,.9)
    blip(m,.35,11,150,.5,3); a=S[0]; blip(m,a+.1,9,300,.4,4,pan=-.2); blip(m,a+1.5,3,150,.5,5); blip(m,a+2.1,6,300,.4,6,pan=-.2)
    a=S[1]; blip(m,a+.1,6,250,.4,7,pan=.2); blip(m,a+1.2,3,150,.5,8); blip(m,a+1.75,3,215,.4,9,pan=.2)
    a=S[2]; blip(m,a+.1,11,420,.35,10); blip(m,a+1.9,8,440,.35,11); blip(m,a+3.25,8,140,.5,12); m.put(bell(),a+4.1,.6)
    for q in S: m.put(edge(nz(.12,400,3000),.02,.06),q-.05,.25)
    m.put(thud(60,.6,6),S[2]+3.55,.8)
ENDY[0]=322
main('review',[Shot(14.0,build,lab)],sound,ws=.55)
