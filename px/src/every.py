from play import *
# every hammer hit adds one hacker; ends full, loops
SP=[KID,RED,GRAN,BOSS,COP,dict(top='#e07a3a',hair='#f0c04a',style='spike',skin='#f0c6a6'),dict(top='#c85a7a',hair='#7a3a20',style='long',skin='#e8b590'),dict(top='#4aa06a',hair='#1d1a22',style='mohawk',skin='#a8714c'),dict(top='#d8d2c4',hair='#c9ced4',style='bald',skin='#e8b590',glasses='#2a2f3a',belly=1.1,)]
POS=[(0,-1.6),(-1.45,-1.0),(1.45,-1.0),(-.72,0),(.75,0),(-2.05,.35),(2.05,.35),(-1.35,1.2),(1.35,1.2),(0,1.25),(-2.2,1.5),(2.2,1.5)]
HT=[1.0+sum(max(.2,.62-.05*j) for j in range(i)) for i in range(12)]
END=HT[-1]+.7
def build():
    basement('#5b4a78','#5a4032',y=2.6); warm(1.15); A=[]
    order=[0,1,2,7,3,5,6,8,4,1,7,5]
    for i,(x,y) in enumerate(POS): sp=dict(SP[order[i]]); A.append((Actor(x,y,.0+(.5+y*.45 if y>-.5 else 0),0,.82,**sp),i)); 
    for i,(x,y) in enumerate(POS):
        if y>-.5: grp()
    [box(0,y,0,6,.9,h,mat('#6a4a78',.7),.03) for y,h in((.18,.55),(1.3,1.08))]
    with rig(0,-3.0,0) as bt: cyl(0,0,0,.75,.25,mat('#3a4050',.5),bev=.04); 
    with rig(0,-3.0,.25) as bb: cyl(0,0,0,.56,.28,mat('#e0364a',.35,.2),.5,.08)
    grp()
    with rig(1.9,-3.0,2.0) as h: box(-1.55,0,-.35,.62,.62,1.0,mat('#8a93a5',.35,0,.4),.08) ; limb([(-1.3,0,.15),(.9,0,.5)],.1,mat('#8a5530',.6))
    def upd(t):
        cam((.9,-19,6.4),(0,0,2.1),8.4); n=sum(1 for a in HT if t>=a); near=min([abs(t-a) for a in HT]); k=0
        # hammer swing: down exactly on each hit
        nx=[a for a in HT if a>=t-1e-6]; pv=[a for a in HT if a<t]; ang=48
        if nx: gap=min(.42,(nx[0]-(pv[-1] if pv else 0))); u=seg(t,nx[0]-gap*.55,nx[0]); ang=48*(1-u**3)
        if pv: v=t-pv[-1]; ang=min(ang if nx else 48,48*ease(v/.16)) if v<.2 or not nx else ang
        h.set(0,0,-1.12,ry=ang) ; bb.set(0,0,-.16 if near<.09 else 0)
        for A_,i in A:
            v=t-HT[i]; A_.root.show(v>=0 and t<END+1.6)
            if v>=0:
                A_.set(t,mood='smile' if (t<END or i%3) else 'smug',look=(0,-.3) if t<END else (0,0),L=(150,20,20) if t>=END or v<.5 else (0,14,0),R=(150,20,20) if t>=END or v<.5 else (0,14,0),z=hop(t+i*.1,2.5,.18) if t>=END else 0,seed=i)
                if v<.5: A_.root.set(0,0,2.2*4*(v/.5)*(1-v/.5)*.35,sz=boing(v+.02,.3,2.6,6))
                if t>END+1.3: A_.root.set(0,0,-6*seg(t,END+1.3,END+1.6)**2)
        upd.n=n; upd.pts={'n':(n,0,0)}
    return upd
def lab(d,t,p):
    n=sum(1 for a in HT if t>=a)
    if t<END: title(d,['1 HIT','= 1 HACKER'],26,{1:YE}); n and t<END and txt(d,(W/2,86),f'x{n}',F24,WH,ow=2)
def sound(m):
    m.music('local2',0,8,.2)
    for i,a in enumerate(HT): m.put(thud(80,.35,10),a,1.2); m.put(click(),a,1.1); popsfx(m,a+.02,280*2**(i/12),.35); m.put(tone([523*2**(i/12)],.3,7),a,.3)
    for i,f in enumerate((523,659,784,1047)): m.put(tone([f,f*1.5],.5,4),END+i*.08,.35)
import px; ENDY[0]=30
main('every',[Shot(round((END+1.9)*12)/12,build,lab)],sound,ws=.55)
