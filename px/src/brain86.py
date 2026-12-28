from story import *
B1=dict(top='#c8a24a',leg='#4a4a5a',hair='#17130f',style='short',skin='#b57a4c'); B2=dict(top='#4a8a7a',leg='#4a4a5a',hair='#17130f',style='curly',skin='#b57a4c')
def S0(x):
    a=act(x-.95,B1); b=act(x+1.05,B2); shelf(x,1.95,4.7,3.6,seed=4); D=[]
    for j in range(7):
        with rig(x-1.5+j*.5,-1.7,.1) as d:
            with at(k=2.2): floppy(0,0,0,['#e04d8a','#2f6bff','#ffb02e'][j%3],rot=(78,0,0))
        D.append(d)
    def u(t,i,v): a.set(t,mood='smile' if i==0 else 'mad' if i==1 else 'smug',look=(.7,0) if i else (0,0),L=(20,14,20),R=(80,10,40) if i==2 else (20,14,20),seed=1); b.set(t,mood='smile' if i==0 else 'mad' if i==1 else 'smug',look=(-.7,0) if i else (0,0),L=(20,14,20),R=(20,14,20),seed=2); [d.show(i>=1) for d in D]; [d.set(0,0,hop(t+j*.1,2,.1)) for j,d in enumerate(D)]
    return u
def S1(x):
    with rig(x,-1.0,1.4) as d:
        R,f=c_floppy(0,0,0,k=1.25,c='#e04d8a')
    box(x,-.9,0,5,1.6,1.4,mat('#8a5a38',.5,bump=3),.05)
    def u(t,i,v): f.set((0,0),'smug' if i==3 else 'smile',.6*(int(t*8)%2) if i==4 else 0,blinks(t)); d.set(0,0,hop(t,2,.1))
    return u
def S2(x):
    P=[]
    for j in range(7):
        with rig(x-1.7+(j%4)*1.12,-1.2+.9*(j//4),(0 if j<4 else 1.6)) as p: box(0,.0,0,1.0,.9,.0001 if j<4 else .01,mat('#4a3a5a'),0); 
        with rig(x-1.7+(j%4)*1.12+(.5 if j>3 else 0),-1.2+1.3*(j//4),(0 if j<4 else 1.75)) as p:
            with at(k=3.3): phone(0,0,0,['#e0364a','#2f6bff','#35b56a','#ffb02e'][j%4])
        P.append(p); grp()
    box(x,.1,0,5,1.0,1.75,mat('#8a5a38',.5,bump=3),.05); a=act(x-.0,B1,y=1.1,z=1.9,k=1.0)
    def u(t,i,v): [p.set(*shake(t+j,.05),rz=0) for j,p in enumerate(P)]; a.set(t,mood='fear',wide=1.15,look=(.9*math.sin(t*5),-.7),L=(130,20,40),R=(130,20,40))
    return u
def S3(x):
    a=act(x-.95,B1); b=act(x+1.05,B2); C,cf=c_crt(x,.9,1.9,k=.9); box(x,.9,0,3,1.4,1.9,mat('#8a5a38',.5,bump=3),.04)
    def u(t,i,v): cf.set((0,0),'smile',0,blinks(t)); a.set(t,mood='smug',look=(0,0),L=(75,0,75),R=(75,0,75),seed=1); b.set(t,mood='smug',look=(0,0),L=(75,0,75),R=(75,0,75),seed=2)
    return u
Story('brain86',['THEY SIGNED','THEIR VIRUS'],(1,),["In 1986, two brothers had a computer shop in Pakistan.","People kept copying their software. For free.","So they wrote a virus. It was meant for the copied disks.","And then they did something no hacker does.","They put their names in it. Their address. And three phone numbers.","So the whole world called them.","Today they run an internet company. Same address.","Full game and free demo on itch dot io."],[S0,S1,S2,S3],[0,0,0,1,1,2,3,3],[('local3',0,20,.17)],gaps=[.2,.25,.35,.25,.45,.6,.4,0],walls=['#6a8a5a','#7a4a6a','#4a4a7a','#6a8a5a'],cams={5:(3.0,7.4)},
 lab2=cap2(l0=('LAHORE, 1986',),l4=('WELCOME TO THE DUNGEON','CONTACT US FOR VACCINATION')),sfx=lambda m,T:[m.put(edge(tone([1700+j*90,2100+j*90],.4)*(np.sin(PI2*20*tt(.4))>0),.01,.02),T[5]+j*.27,.13,-.6+.2*j) for j in range(8)]).go()
