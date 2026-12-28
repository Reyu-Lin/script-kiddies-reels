from play import *
from trojan_v import virus
# one virus in a monitor; every bounce makes another; the screen bursts
def sim(SPD=1.4,seed=8):
    R=random.Random(seed); dt=1/24; B=[[0.,3.2,1.0,.75,0.]]; F=[]; born=[1.2]; t=0; X,Z0,Z1=1.55,1.95,4.85
    while t<13:
        S=[]
        for b in B:
            if t>=b[4]:
                b[0]+=b[2]*dt; b[1]+=b[3]*dt; hit=False; r=.34
                if abs(b[0])>X-r+.3 and b[0]*b[2]>0: b[2]=-b[2]; hit=True
                if (b[1]<Z0+r-.1 and b[3]<0) or (b[1]>Z1-r and b[3]>0): b[3]=-b[3]; hit=True
                if hit and len(B)+len(S)<36 and .9<t<9.6: a=math.atan2(3.4-b[1],-b[0])+R.uniform(-1.0,1.0); v=SPD; S.append([b[0],b[1],v*math.cos(a),v*math.sin(a),t])
        for s in S: B.append(s); born.append(t)
        F.append([(b[0],b[1],b[4]) for b in B]); t+=dt
    return F,sorted(born)
F_,BORN=sim(); POP=9.7
def build():
    basement('#3a4a8a','#5a4032'); warm(1.0); box(0,-.4,0,6,2.6,1.3,mat('#8a5a38',.5,bump=3),.05); grp(); c=mat('#d9cfb8',.5); box(0,.3,1.3,1.8,1.4,.3,c,.08); box(0,.9,1.6,4.3,1.6,3.9,c,.2)
    for a in((0,-.1,1.6,4.3,.8,.42),(0,-.1,4.95,4.3,.8,.55),(-1.95,-.07,1.75,.42,.8,3.6),(1.95,-.07,1.75,.42,.8,3.6)): box(*a,c,.08)
    box(0,.05,1.95,3.6,.1,3.1,mat('#0f2a3a',.4,.4),.02); grp(); V=[]; col=['#b04de0','#4dc46a','#e0b030','#e04d8a','#4d8ae0','#e0653a']
    for i in range(36):
        with rig(0,-.35-.004*i,0) as v:
            with at(0,0,-.3,0,.44): f=virus(c=col[i%6])
        V.append((v,f,random.Random(i))); grp()
    with rig(0,-.75,1.95) as gl: pass
    CR=[]; r=random.Random(3)
    for i in range(26):
        with rig() as s: box(0,0,0,.3,.04,.4,mat('#bfe8ff',.1,.4),0)
        CR.append((s,r.uniform(-1.6,1.6),r.uniform(2.1,4.8),r.uniform(-3,3),r.uniform(1,5),r.uniform(-300,300)))
    def upd(t):
        cam((.8,-19,4.8),(0,0,3.15),7.8-.3*ease(t/9)); k=min(len(F_)-1,int(t*24)); S=F_[k]; boom=t>POP; w=t-POP
        for i,(v,f,q) in enumerate(V):
            on=i<len(S); v.show(on)
            if on:
                x,z,b=S[i]; s=min(1,(t-b)/.2) if i else 1
                if boom: a=q.__class__(i); vx,vz=a.uniform(-4,4),a.uniform(1,7); x0,z0,_=F_[int(POP*24)][min(i,len(F_[int(POP*24)])-1)]; x=x0+vx*w; z=max(.35,z0+vz*w-7*w*w); v.set(x,-2.2*min(1,w*2),z,k=max(.05,s)*1.25,ry=200*w*(1 if z>.36 else 0))
                else: v.set(x,0,z,k=max(.05,s),ry=12*math.sin(t*6+i))
                f.set((0,0),'smile' if boom else 'mad' if i%2 else 'smug',.6 if (int(t*7)+i)%2 else 0,False)
        for s,x,z,vx,vz,a in CR: s.show(boom and w<1.6); s.set(x+vx*w*1.4,-1-2*w,z+vz*w-6*w*w,ry=a*w,rx=a*w*.7)
        upd.pts={}
    return upd
def lab(d,t,p):
    n=len(F_[min(len(F_)-1,int(t*24))])
    if t<POP+.2: title(d,['1 BOUNCE','= 1 MORE VIRUS'],18,{1:YE}); txt(d,(W/2,72),f'{n}',F24,WH,ow=2)
def sound(m):
    m.music('neon1',0,30,.13,POP); pent=[0,3,5,7,10,12,15,17,19,22,24]
    for i,b in enumerate(BORN[1:]): m.put(tone([330*2**(pent[i%11]/12),660*2**(pent[i%11]/12)],.16,11),b,.26,(-1)**i*.4); m.put(click(),b,.5)
    m.put(nz(1.2,300,8000)*ex(1.2,4),POP,1); m.put(thud(48,1.2,4),POP,1.4); [m.put(tone([2300+170*(i%7),3400+130*(i%5)],.2,16),POP+.1+i*.06,.13) for i in range(16)]; [m.put(thud(180,.08,28),POP+.8+i*.05,.4) for i in range(14)]
ENDY[0]=22
main('multiply',[Shot(12.2,build,lab)],sound,ws=.5)
