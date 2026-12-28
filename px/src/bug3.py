from play import *
# me on day 3 of the same bug: a short loop of a head hitting the keyboard
HITS=[1.0,1.7,2.4,3.1,3.8,4.5]
def build():
    basement('#3a4a7a','#4a3a3a'); area(-4,-6,8,4,650,'#8fb0ff',(0,0,1.5)); area(3,-5,3,2,420,'#ffcf8a',(0,0,2.5)); window(1.5,2.05,4.3,1.1,1.3,'#1c2f66'); box(0,-1.0,1.3,4.6,1.5,.14,mat('#8a5a38',.5,bump=3),.03); grp()
    with at(0,-1.45,1.44,0,3.8): keyb()
    grp(); [mug(-1.55+i*.42,-1.5-(i%2)*.2,1.44) if 0 else cyl(-1.75+i*.0+(i%2)*.4,-.75+(i//2)*.35,1.44,.17,.36,mat(['#f3efe6','#e0364a','#5dc8ff'][i%3],.4)) for i in range(5)]; grp(); C,cf=c_crt(1.45,-.55,1.44,k=.62); grp(); st=[]
    for i in range(6):
        with rig(-1.4,1.85,5.9-i*.0) as s: pass
    K=Actor(0,.15,.2,k=1.18,**KID)
    def upd(t):
        b=0
        for a in HITS: b=max(b,ease(seg(t,a-.3,a))**2 if t<a else 1-ease(seg(t,a+.12,a+.42)))
        cam((.8,-17,4.2),(0,0,2.8),5.6); K.set(t,mood='flat' if b<.3 else 'sad',look=(.2,-.3),L=(48,8,52),R=(48,8,52),head=(62*b,0,0),lean=26*b); K.face.set((.1,-.3),'flat' if b<.3 else 'sad',0,b>.3 or t<.1)
        k=[a for a in HITS if 0<=t-a<.2]; C.set(*(shake(t,.03) if k else (0,0,0))); cf.set((-.6,.2),'flat' if t<3 else 'fear',0,blinks(t,3))
    return upd
def lab(d,t,p):
    title(d,['ME ON DAY 3','OF THE SAME BUG'],36,{0:YE}); n=sum(t>=a for a in HITS)
    if n: S='ERROR ON LINE '+['1','12','404','7','7777','JHGFD'][min(5,n-1)]; tag(d,135,346,S,None,None,1)
def sound(m):
    m.music('sotano4',0,30,.17); 
    for a in HITS: m.put(thud(95,.25,14),a,1.2); [m.put(key(),a+i*.012,.8) for i in range(6)]; m.put(edge(tone([150,190],.16)),a+.16,.25)
import px; ENDY[0]=338
main('bug3',[Shot(6.6,build,lab)],sound,ws=.45)
