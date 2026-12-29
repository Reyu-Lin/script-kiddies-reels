from story import *
ST=dict(top='#6a8a5a',leg='#3a4a6a',hair='#5a3018',style='short',skin='#f0c6a6',glasses='#2a2f3a')
def wrm(k=1):
    m=mat('#ff9ab0',.45)
    with at(k=k): [sph(-.75+i*.38,0,.3+.05*(i%2),.3,m) for i in range(4)]; sph(.75,0,.5,.42,m); 
    grp(); return Face(.78*k,-.4*k,.55*k,.5*k)
def S0(x):
    a=act(x-1.05,ST); deskpc(x+1.2,.4,0,w=1.7,k=3.8)
    with rig(x+1.0,-1.4,0) as w: f=wrm(.95)
    def u(t,i,v): a.set(t,mood='smile' if i<2 else 'smug',look=(.7,.1),R=(140,14,30) if i==0 else (60+10*math.sin(t*34),0,40),L=(20,14,20)); w.show(i>=1); w.set(-.2,0,hop(t,2.5,.12)); f.set((-.5,.4),'smile',0,blinks(t))
    return u
def S1(x):
    r=random.Random(4); P=[]; [deskpc(x-1.7+(j%3)*1.7,.9-.0*(j//3),0 if j<3 else 1.9,w=1.4,k=3.0) for j in range(6)]; box(x,.9,1.82,5.4,1.2,.1,mat('#6a4a38',.6),.02); grp()
    for j in range(40):
        a,b=r.uniform(-2.2,2.2),r.choice((0,0,0,1.92)); 
        with rig(x+a,-.2-r.uniform(.2,1.6) if b==0 else -.1,b+(.0 if b else r.uniform(0,.3))) as w: f=wrm(r.uniform(.42,.6))
        P.append((w,f)); grp()
    def u(t,i,v):
        n={2:3,3:3+int(v*9),4:40}.get(i,40)
        for j,(w,f) in enumerate(P): w.show(j<n); w.set(0,0,hop(t+j*.17,2.4,.1)); f.set((0,0),'smile',.4 if (int(t*6)+j)%3==0 else 0,blinks(t,j))
    return u
def S2(x):
    a=act(x,ST,k=1.12,y=-.4)
    def u(t,i,v): a.set(t,mood='fear',wide=1.2,look=(.8*math.sin(t*4),0),L=(150,20,20),R=(150,20,20))
    return u
def S3(x):
    a=act(x-.9,ST); j=act(x+1.1,dict(top='#17181d',leg='#17181d',hair='#c9ced4',style='bald',skin='#e8b590',glasses='#3a3f4b')); 
    with rig(x-.9,-.5,3.62) as cap: box(0,0,0,1.5,1.3,.08,mat('#22262f',.6),.02,(0,0,45)); cyl(0,0,-.22,.5,.25,mat('#22262f',.6)); limb([(.0,-.0,.1),(.65,-.5,-.1),(.65,-.5,-.45)],.03,mat('#ffcf3a',.5))
    def u(t,i,v): e=i>6 or v>4.3; q=ease((v-4.3)/.5) if i==6 else 1; q=q if e else 0; a.set(t,x=.86*q,mood='sad' if not e else 'smile',look=(.7,0) if not e else (0,0),L=(20,14,20),R=(20,14,20) if not e else (150,15,20)); j.root.show(not e); j.set(t,mood='mad',look=(-.7,0),R=(95+18*max(0,math.sin(t*9))*(v<1.4),-20,10)); cap.show(e); cap.set(.9*q,0,(1-q)*2.5)
    return u
Story('morris',['A STUDENT BROKE','THE INTERNET'],(1,),["In 1988, a student wondered: how big is the internet?","So he wrote a little program that would visit every computer.","It had one small mistake.","It did not stop. It came back to the same computers, again and again.","Around six thousand machines froze. Back then, that was a big slice of the internet.","He tried to send out a fix. But the internet was down.","He was the first person convicted under the American hacking law. Today, he is a professor at MIT.","Full game and free demo on itch dot io."],[S0,S1,S2,S3],[0,0,1,1,1,2,3,3],[('oficina1',0,8,.17)],gaps=[.25,.25,.3,.25,.3,.45,.4,0],walls=['#6a8a9a','#5a4a7a','#8a4a4a','#7a5a42'],cams={2:(2.7,6.6),3:(2.7,6.6),4:(2.7,6.6)},
 lab2=cap2(l0=('NOVEMBER 2, 1988',),l4=('6,000 MACHINES',)),sfx=lambda m,T:([popsfx(m,T[3]+j*.11,350+25*(j%14),.18) for j in range(36)],m.put(edge(tone([240,170,120],1.2,1.5)),T[4]+.2,.35),sting(m,T[5]+1.6),ding(m,T[6]+4.5),m.put(thud(150,.2,18),T[6]+.35,1),m.put(thud(150,.2,18),T[6]+.75,1))).go()
