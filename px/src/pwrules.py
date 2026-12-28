from play import *
# password rules get worse and worse; the monitor is a bouncer
def s():
    basement('#5a4a8a','#4a4048'); warm(1.05); box(1.0,-.1,0,3.2,1.8,1.5,mat('#8a5a38',.5,bump=3),.05); grp(); C,cf=c_crt(1.0,-.1,1.5,k=1.0); return dict(C=C,cf=cf)
A=((.9,-19,4.6),(0,0,3.0),7.6)
st=lambda m='flat',talk=0:(lambda v,c:c['cf'].set((-.6,-.1) if m!='smug' else (0,0),m,(.25+.5*(int(v*9)%2)) if talk and v<talk else 0,blinks(v,3)))
cb=lambda L,y=74:(lambda d,v,p:bubble(d,164,y,L,(170,y+len(L)*14+32),u=(v-.1)/(sum(map(len,L))*.045)))
sy=lambda n:(lambda m,t:blip(m,t+.1,n,150,.48,int(t*7)))
no=lambda L,d=1.9,m='flat':dict(d=d,cam=A,fn=st(m,1.3),draw=cb(L),pose={'kid':dict(mood='mad',look=(.8,0))},sfx=lambda m_,t:(m_.put(edge(tone([150,158],.25)),t,.35),sy(sum(map(len,L))//3)(m_,t)))
kd=lambda L,m='flat',d=1.5:dict(d=d,cam=A,fn=st(),say=('kid',L),y=84,pose={'kid':lambda v:dict(mood=m,look=(.8,0),R=(60+10*math.sin(v*36),0,40),L=(55,0,40))},sfx=lambda m_,t:[m_.put(key(),t+i*.09,.6) for i in range(8)])
B=[kd(['BANANA'],'smile',2.0),no(['ADD A NUMBER.']),kd(['BANANA1']),no(['ADD A SYMBOL.']),kd(['BANANA1!'],'mad'),no(['ADD A CHARACTER','WITH A SAD PAST.'],2.4,'smug'),
 dict(d=2.1,cam=A,fn=st(),say=('kid',['BANANA1!','(DIVORCED)']),y=74,pose={'kid':dict(mood='sad',look=(.5,-.5),head=(8,0,0))}),
 dict(d=2.8,cam=A,fn=st('smile',1.6),draw=cb(['PERFECT. IT EXPIRES','IN 5 MINUTES.']),pose={'kid':dict(mood='fear',look=(0,0),wide=1.2,L=(150,20,20),R=(150,20,20))},sfx=lambda m,t:(ding(m,t),sy(11)(m,t),sting(m,t+1.6)))]
Play('pwrules',['CHOOSE A','PASSWORD, THEY SAID'],{'kid':(KID,-1.35,-.6,0,12,1.0)},s,B,('sotano3',20,.16),hl=(1,),ty=26,tdur=1.95).go()
