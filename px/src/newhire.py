from play import *
def s():
    basement('#4f6a78','#6a4a38'); warm(1.05); box(0,2.05,5.6,9,.05,.05,'#33424c',0)
    R,f=c_server(2.6,.9,0,k=.95); window(-2.6,2.05,3.2,1.6,2.0); deskpc(-3.2,.9); grp()
    # stairs, further right
    warm(1.1,20)
    for i in range(7): box(17.6+i*.85,.2,-1.0,.86,3.0,1.0+4.4-i*.62,mat('#8a5a38',.6,bump=3),.03); grp()
    S2,f2=c_server(0,0,0,k=.62)
    return dict(R=R,f=f,S2=S2,f2=f2,idle=lambda t,c:(lights(R,t),f.set((0,0),'smile',0,blinks(t)),S2.show(False)))
def gone(v,c): c['R'].show(False); c['S2'].show(False)
def fall(v,c):
    c['R'].show(False); c['S2'].show(True); n=min(6.6,v*3.6); i=int(n); u=n-i; x=17.6+n*.85; top=5.4-i*.62-1.0; z=top-.62*u+.75*4*u*(1-u)*.8 if n<6.6 else 5.4-6*.62-1.0; 
    g=n*62 if n<6.6 else 450; a_=math.radians(g); cz=z+.85+.75*abs(math.cos(a_)); c['S2'].set((x-1.55*math.sin(a_))/.62,-.6/.62,(cz-1.55*math.cos(a_))/.62,ry=g if n<6.6 else 450); c['f2'].set((0,0),'fear',.9,False,1.15); lights(c['S2'],v,v<1.5)
duo=((1.4,-20,4.3),(.45,-.4,2.9),9.6)
B=[dict(d=2.6,cam=duo,say=('boss',['TAKE THAT','SERVER DOWN.']),pose={'boss':dict(mood='flat',look=(.8,0)),'new':dict(mood='smile',look=(-1,0))},fn=lambda v,c:(lights(c['R'],v),c['f'].set((-1,-.2),'flat'),c['S2'].show(False))),
 dict(d=1.9,cam='new',h=5.0,say=('new',['ON IT, BOSS!']),pose={'new':lambda v:dict(mood='smile',L=(10,20,10),R=(150,15,50),z=hop(v,3,.1) if v<.7 else 0)},y=40),
 dict(d=1.5,cam='boss',h=5.0,pose={'boss':lambda v:dict(mood='smug',look=(0,0),L=(75,-20,80),R=(75,-20,80))},cap=('A GREAT HIRE',),fn=gone,sfx=lambda m,t:m.put(edge(nz(1.2,100,700),.3,.1),t+.2,.25)),
 dict(d=3.1,cam=lambda v:((21.2+2.2*ease(v/2.2),-20,5.5),(20.2+2.2*ease(v/2.2),0,2.1),8.6),fn=fall,push=0,sfx=lambda m,t:[(m.put(thud(70+8*(i%2),.35,10),t+(i+1)/3.6,1.2),m.put(np.resize(nz(.2,600,6000)*ex(.2,20),len(tt(.2))),t+(i+1)/3.6,.55)) for i in range(7)]),
 dict(d=1.7,cam='boss',h=4.7,pose={'boss':lambda v:dict(mood='fear',wide=1.15,look=(0,0))},fn=gone,sfx=lambda m,t:[m.put(thud(60,.5,7),t+.05,1),m.put(click(),t+.9,.8),m.put(tone([1300],.12,12),t+.95,.25)]),
 dict(d=1.9,cam='new',h=5.0,say=('new',["IT'S DOWN."]),pose={'new':lambda v:dict(mood='smile',R=(150,20,60))},y=40,fn=gone),
 dict(d=2.6,cam='new',h=4.7,say=('new',['WANT ME TO TAKE','THE NETWORK DOWN?']),pose={'new':lambda v:dict(mood='smile',look=(0,0))},y=34,fn=gone,sfx=lambda m,t:sting(m,t+1.4))]
NEW=dict(top='#e07a3a',hair='#f0c04a',style='spike',skin='#f0c6a6',tie='#2f6d62')
Play('newhire',['POV: YOUR','NEW HIRE','IS USELESS'],{'boss':(BOSS,-1.5,-.6,0,0,1.05),'new':(NEW,.6,-.6,0,0,1)},s,B,('oficina3',4,.16),hl=(2,),ty=30).go()
