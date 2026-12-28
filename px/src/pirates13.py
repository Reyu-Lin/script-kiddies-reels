from story import *
DV=dict(top='#4a86a8',leg='#3a3a4a',hair='#c98a3a',style='short',skin='#f0c6a6',glasses='#2a2f3a'); PI=dict(top='#7a2a2a',leg='#2a2a2a',hair='#17130f',style='short',skin='#e8b590',belly=1.08)
def hat():
    m=mat('#17181d',.6); sph(0,.05,3.05,.75,m,(1.05,.9,.55)); sph(0,-.22,2.98,1.0,m,(1.05,.38,.42)); sph(0,-.62,3.08,.13,mat('#f7f3ea',.5),(1,.4,1))
def S0(x):
    a=act(x-1.0,DV); b=act(x+1.05,dict(DV,hair='#6a4a2a',top='#a86a4a',glasses=None)); deskpc(x,.9,0,w=1.8,k=3.4)
    def u(t,i,v): a.set(t,mood='smile' if i==0 else 'smug',look=(.6,0) if i else (0,0),R=(140,14,30) if i==1 else (20,14,20),seed=1); b.set(t,mood='smile' if i==0 else 'smug',look=(-.6,0) if i else (0,0),seed=2)
    return u
def S1(x):
    A=[]
    for j in range(5):
        with rig(x-1.6+j*.8,-1.2 if j%2 else .1,0 if j%2 else .55,0,.86) as h: hat()
        A.append((act(x-1.6+j*.8,dict(PI,top=['#7a2a2a','#2a5a4a','#5a3a7a','#8a5a2a','#2a4a7a'][j]),y=-1.2 if j%2 else .1,z=0 if j%2 else .55,k=.86),h)); grp()
    box(x,.3,0,6,.9,.55,mat('#6a4a38',.7),.03)
    def u(t,i,v): 
        for j,(a,h) in enumerate(A): z=hop(t+j*.17,2.6,.14); a.set(t,mood='smile',look=(0,0),L=(160,20,15),R=(160,20,15),z=z,seed=j); h.set(0,0,z)
    return u
def S2(x):
    a=act(x-.55,PI)
    with rig(x-.55,-.5,0,0,1.05) as h: hat()
    deskpc(x+1.45,.3,0,w=1.5,k=3.6); grp(); C=[]
    for j in range(14):
        with rig(x-2.0+(j%7)*.45,-1.9,.02+(j//7)*.26) as c: box(0,0,0,.4,.28,.24,mat('#6fb27a',.6),.03)
        C.append(c)
    def u(t,i,v):
        a.set(t,mood={3:'smile',4:'fear',5:'sad',6:'mad'}.get(i,'mad'),look=(.6,.2) if i<6 else (0,0),L=(20,14,20) if i<5 else (120,-10,70),R=(60,10,30) if i<5 else (120,-10,70),head=(14,0,0) if i==5 else (0,0,0),talk=i==6); h.show(i!=5); h.set(0,0,0); [c.show(i==3 or (i==4 and j<14-v*5)) for j,c in enumerate(C)]
    return u
Story('pirates13',['THEY UPLOADED THEIR','OWN GAME TO PIRATES'],(1,),["In 2013, two brothers released a game about making games.","And they uploaded a second copy. To a pirate site. Themselves.","On day one, over ninety three percent of players had the pirate copy.","It worked great. For a few hours.","Then, inside the game, people started pirating your games.","And you went bankrupt. Every time.","So the pirates went to the forum to ask: how do I stop piracy?","Full game and free demo on itch dot io."],[S0,S1,S2],[0,0,1,2,2,2,2,2],[('local1',0,30,.17)],gaps=[.2,.35,.25,.35,.25,.4,.7,0],walls=['#4f7a8a','#7a4a3a','#5a4a7a'],
 lab2=cap2(l0=('GAME DEV TYCOON, 2013',),l2=('214 PAID','3,104 DID NOT'),l5=('BANKRUPT',)),sfx=lambda m,T:([m.put(thud(130,.12,20),T[2]+j*.38,.5) for j in range(8)],[m.put(click(),T[4]+j*.2,.8) for j in range(14)],m.put(edge(tone([330,262],.7),.02,.3),T[5]+.2,.3),sting(m,T[6]+2.6))).go()
