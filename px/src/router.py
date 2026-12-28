from play import *
# the router works all year and only hears one thing: turn him off and on
def s():
    basement('#6a8a9a','#5a4a42'); warm(1.05); box(0,-.1,0,6,2.0,1.6,mat('#8a5a38',.5,bump=3),.05); grp()
    with rig(1.0,-.4,1.6) as R_:
        box(0,0,.22,2.6,1.1,1.15,mat('#22262f',.4),.16); [cyl(e*1.1,.3,1.3,.07,1.5,mat('#22262f',.4),.05,rot=(0,e*10,0)) for e in(-1,1)]; feet(.6,l=.12); grp(); f=Face(0,-.58,.9,.82)
    LD=[]
    for i in range(5):
        with rig(1.0-.8+i*.4,-1.0,1.86) as l: box(0,0,0,.2,.05,.09,mat('#5dff8a',.4,5),.02)
        LD.append(l)
    grp(); WV=[]
    for i in range(3):
        with rig(1.0,-.3,3.6) as w: tube([(math.cos(a)*(.4+.35*i),0,math.sin(a)*(.4+.35*i)) for a in[.75+k*.1 for k in range(17)]],.05,mat('#8fe0ff',.4,2))
        WV.append(w)
    return dict(R=R_,f=f,LD=LD,WV=WV)
A=((.9,-19,4.8),(0,0,2.95),7.6); C=((1.6,-17,4.4),(1.0,0,3.0),4.8)
def st(m='smile',talk=0,look=(-.6,0),on=True,wave=True):
    def g(v,c): c['R'].set(0,0,hop(v,3,.04) if on else 0,ry=0 if on else 0); c['f'].set(look if on else (0,-1),m if on else 'flat',(.25+.5*(int(v*9)%2)) if talk and v<talk else 0,(blinks(v,3) if on else True)); [l.show(on and int(v*7+i*1.7)%3!=0) for i,l in enumerate(c['LD'])]; [w.show(on and wave and int(v*4)%4>i) for i,w in enumerate(c['WV'])]
    return g
rb=lambda L,x=172,y=66:(lambda d,v,p:bubble(d,x,y,L,(x,y+len(L)*14+30),u=(v-.1)/(sum(map(len,L))*.045)))
sy=lambda n:(lambda m,t:blip(m,t+.1,n,390,.42,int(t*7)))
k=lambda m,l=(.8,0),**q:{'kid':dict(dict(mood=m,look=l),**q)}
B=[dict(d=2.2,cam=C,fn=st('smile',1.4,(0,0),wave=False),draw=rb(['364 DAYS. NO','PROBLEMS!'],135,72),pose=k('smile'),sfx=sy(8)),
 dict(d=2.2,cam=C,fn=st('smile',1.4,(-.6,0),wave=False),draw=rb(['MAYBE TODAY THEY','SAY THANKS!'],135,44),pose=k('smile'),sfx=sy(9)),
 dict(d=1.9,cam=A,fn=st('fear',wave=False),say=('kid',["INTERNET'S SLOW."]),y=96,pose=k('mad')),
 dict(d=1.9,cam=A,fn=st('fear',1.0,wave=False),say=('kid',['TURN IT OFF','AND ON AGAIN.']),y=90,pose=k('flat',R=(95,15,5))),
 dict(d=1.5,cam=A,fn=lambda v,c:st('fear',0,wave=False,on=v<.6)(v,c),cap=('CLICK.',),cy=44,pose=k('flat',R=(95,15,5)),sfx=lambda m,t:(m.put(click(),t+.6,1.6),m.put(edge(tone([400,200],.6,2)),t+.62,.25))),
 dict(d=2.0,cam=C,fn=st(on=False),cap=('10 SECONDS OF NOTHING',),cy=44,pose=k('flat'),sfx=lambda m,t:m.put(edge(nz(1.8,60,200),.3,.4),t,.4)),
 dict(d=2.3,cam=C,fn=st('fear',1.5,(0,0),wave=False),draw=rb(['I SAW A LIGHT.','IT WAS MINE.'],135,44),pose=k('smile'),sfx=lambda m,t:(ding(m,t),sy(8)(m,t))),
 dict(d=2.8,cam=A,fn=st('sad',0,(-.6,-.2)),say=('kid',['SEE? GARBAGE.']),y=96,pose=k('smug'))]
Play('router',['THE SADDEST','JOB AT HOME'],{'kid':(KID,-1.4,-1.85,0,12,.95)},s,B,('local4',30,.16),hl=(1,),ty=26,tdur=2.15).go()
