from play import *
# prove you're not a robot: the robot passes first
def s():
    basement('#8a9aa8','#6a5a52'); warm(1.1); box(1.75,1.55,1.9,1.4,.3,2.0,mat('#2f6bff',.5),.06); box(1.75,1.38,2.05,1.2,.05,1.6,mat('#f7f9fc',.5,.4),.03); [box(1.4+i*.35,1.33,2.2+j*.45,.29,.03,.36,mat(['#6aa86a','#c96a5a','#8a93a5','#e0b030'][(i*2+j)%4],.5),.01) for i in range(3) for j in range(3)]; grp()
    with rig(1.05,-.7,0) as RB:
        m=mat('#c9d4dc',.35,0,.35); box(0,0,.75,1.1,.8,1.2,m,.12); box(0,0,2.1,1.25,.95,1.0,m,.14); cyl(0,0,3.1,.05,.35,mat('#8a93a5',.4)); sph(0,0,3.52,.13,mat('#ff3a4a',.4,3)); [cyl(e*.28,0,0,.17,.75,mat('#8a93a5',.4,0,.3)) for e in(-1,1)]; box(0,-.42,1.1,.6,.05,.4,mat('#22262f',.5),.02); [sph(-.15+i*.15,-.47,1.3,.05,mat(['#5dff8a','#ffcf3a','#ff5a4a'][i],.4,3)) for i in range(3)]; grp(); rf=Face(0,-.5,2.6,.85); [limb([(e*.6,-.05,1.75),(e*.85,-.2,1.2),(e*.8,-.4,.85)],.1,mat('#8a93a5',.4,0,.3)) for e in(-1,1)]
    return dict(RB=RB,rf=rf)
A=((.9,-19,4.6),(0,0,2.95),7.6)
def st(m='flat',talk=0,look=(0,0),x=0): return lambda v,c:(c['RB'].set(x,0,hop(v,2,.04)),c['rf'].set(look,m,(.25+.5*(int(v*9)%2)) if talk and v<talk else 0,blinks(v,3)))
rb=lambda L,y=78:(lambda d,v,p:bubble(d,170,y,L,(176,y+len(L)*14+30),u=(v-.1)/(sum(map(len,L))*.045)))
sy=lambda n:(lambda m,t:[m.put(edge(tone([140+30*((i*7)%5)],.07,0),.004,.02),t+.1+i*.08,.25) for i in range(n)])
buzz=lambda m,t:m.put(edge(tone([150,158],.35)),t,.4)
B=[dict(d=2.3,cam=A,fn=st('smile'),cap=('SELECT ALL TRAFFIC LIGHTS',),cy=92,pose={'kid':dict(mood='smile',look=(.8,.4))},sfx=lambda m,t:ding(m,t+.2)),
 dict(d=1.9,cam=A,fn=st('flat',0,(-.6,0)),say=('kid',['EASY. DONE.']),y=84,pose={'kid':dict(mood='smug',look=(.8,.4),R=(100,10,20))}),
 dict(d=2.0,cam=A,fn=st('smile',0,(-.6,0)),cap=('WRONG. YOU ARE A ROBOT.',),cy=44,pose={'kid':dict(mood='fear',look=(.8,.4),wide=1.2)},sfx=lambda m,t:buzz(m,t+.1)),
 dict(d=2.0,cam=A,fn=st('smile',1.2,(-.6,0)),draw=rb(['MAY I?']),pose={'kid':dict(mood='mad',look=(.7,0))},sfx=sy(6)),
 dict(d=2.0,cam=A,fn=st('smile'),cap=('WELCOME, HUMAN.',),cy=44,pose={'kid':dict(mood='fear',look=(.7,0),wide=1.2,o=.8)},sfx=lambda m,t:(ding(m,t+.1),ding(m,t+.3))),
 dict(d=2.2,cam=A,fn=st('smile',0,(-.6,0)),say=('kid',['YOU ARE LITERALLY','A ROBOT!']),y=74,pose={'kid':dict(mood='mad',look=(.7,.1),R=(95,20,5))}),
 dict(d=2.9,cam=A,fn=st('smug',1.7,(-.6,-.1)),draw=rb(['THE POLE COUNTS','AS THE LIGHT, STEVE.']),pose={'kid':dict(mood='sad',look=(0,-.6),head=(10,0,0))},sfx=sy(16))]
Play('captcha',['PROVE YOU ARE','NOT A ROBOT'],{'kid':(KID,-1.3,-.6,0,12,1.0)},s,B,('oficina3',30,.16),hl=(1,),ty=26,tdur=2.25).go()
