from play import *
# a big switch turns a whole night city on and off; the guard sleeps, then the finger does not stop
W_=[1.2,2.2,3.0,3.6,4.05,4.4,4.7,4.95,5.2,5.45,5.7,5.95,6.2]
def build():
    box(0,6,-1,40,.2,20,mat('#141c3a',.9),0); sph(1.55,5.7,7.4,.5,mat('#fff3c8',.4,2.2),(1,.2,1)); r=random.Random(12)
    for i in range(16): sph(r.uniform(-3.2,3.2),5.8,r.uniform(5,9),.03,mat('#ffffff',.4,3),(1,.3,1))
    grp(); wins=[]
    with rig() as LT:
        pass
    B=[]
    for row,(y,s) in enumerate(((4.6,1.25),(3.2,1.0),(1.9,.8))):
        x=-3.4
        while x<3.3:
            w=r.uniform(.75,1.15); h=r.uniform(2.2,4.6)*s; B.append((x+w/2,y,w*.95,h,row)); x+=w
    for x,y,w,h,row in B: grp(); box(x,y,0,w,.8,h,mat(['#232c55','#2c3768','#37437a'][row],.8),.02)
    grp()
    with rig() as LT:
        for x,y,w,h,row in B:
            for a in range(max(2,int(w/.26))):
                for b in range(int(h/.42)-1):
                    if r.random()<.62: box(x-w/2+.16+a*.25,y-.42,.35+b*.42,.13,.03,.2,mat(r.choice(['#ffd87a','#ffe9b0','#ffb45a']),.4,2.2),0)
        point(0,.8,2.5,240,'#ffcf8a',1.0)
    grp(); box(0,-.6,-1.2,14,3.4,1.2,mat('#3a3040',.8),0)
    with rig(0,-1.5,.05) as pn: box(0,0,0,2.3,.5,1.9,mat('#c9ced4',.35,0,.3),.12); box(0,-.27,.35,.55,.05,1.2,'#22252c',.04)
    with rig(0,-1.8,1.0) as lv: limb([(0,0,0),(0,-.75,0)],.1,mat('#8a93a5',.3,0,.5)); sph(0,-.8,0,.24,mat('#ff3a4a',.35,.3))
    grp()
    with rig(.42,-2.75,1.42) as h:
        with at(m=Matrix.Translation((.15,.1,-2.3))@Euler((math.radians(-20),math.radians(-6),0)).to_matrix().to_4x4()@Matrix.Scale(1.2,4)): hand(curl=(.1,.85,.95,1),thumb=.8)
    area(-5,-8,7,4,520,'#8fa8ff',(0,0,1)); area(4,-8,3,3,300,'#ffc890',(0,-1,.5))
    def upd(t):
        n=sum(t>=a for a in W_); on=n%2==0; broke=t>6.6; LT.show(on and not broke or (broke and 6.6<t<7.3 and int(t*12)%3==0)); near=min(abs(t-a) for a in W_); up=on
        lv.set(rx=26 if up else -26) if not broke else lv.set(0,-.4*min(1,(t-6.6)*3),-2.6*min(1,(t-6.6)*1.6)**2,rx=300*(t-6.6))
        h.set(.2*(1-ease(seg(t,.2,1.0)))*6 if t<1 else (0 if not broke else 3.2*ease(seg(t,7.6,8.2))),0,.18*(1 if up else -1)+.1*math.sin(t*3),rz=0); cam((.7,-19,4.3),(0,0,2.75),8.6); pn.set(*(shake(t,.03) if near<.08 else (0,0,0)))
    return upd
def lab(d,t,p):
    if t<3.6: title(d,['THE SWITCH THAT','RUNS THE CITY'],36,{1:YE})
    if 7.6<t<9.6: bubble(d,186,170,['IT WAS LIKE THAT','WHEN I GOT HERE.'],(262,226),u=(t-7.6)/.8)
def sound(m):
    hum=lambda d:edge(tone([100,200,300],d),.01,.02); n=0; pts=[0]+W_+[6.6]
    for i in range(len(pts)-1):
        if i%2==0: m.put(hum(pts[i+1]-pts[i]),pts[i],.14)
    for i,a in enumerate(W_): m.put(click(),a,1.3); m.put(thud(110 if i%2 else 140,.2,18),a,1.1)
    m.put(nz(.5,500,7000)*ex(.5,8),6.55,.7); m.put(thud(55,1.0,5),6.6,1.2); [m.put(tone([2100-300*i],.2,14),7.05+i*.17,.3) for i in range(3)]; q=tt(1.2); m.put(edge(np.sin(PI2*np.cumsum(200*np.exp(-q*2.5))/44100),.01,.1),6.65,.45)
    for i in range(12): m.put(edge(tone([3900+90*(i%3)],.08)*(np.sin(PI2*30*tt(.08))>0),.01,.02),7.8+i*.17,.06)
ENDY[0]=36
main('switch',[Shot(10.8,build,lab)],sound,ws=.3,world='#1a2450')
