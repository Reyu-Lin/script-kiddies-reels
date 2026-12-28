from play import *
# the security question knows too much
def s():
    basement('#4a7a8a','#5a4a42'); warm(1.05); box(.9,-.1,0,3.4,1.8,1.5,mat('#8a5a38',.5,bump=3),.05); grp(); C,cf=c_crt(1.0,-.1,1.5,k=1.0); grp()
    with rig(1.0,-2.2,0) as FB:
        box(0,.1,0,1.8,.8,.7,mat('#6a4a38',.5,bump=3),.05); cyl(0,0,.7,.42,.12,mat('#8fd0e8',.3,.1),.6); sph(0,0,1.25,.66,mat('#9adcf0',.15,.25),(1,1,.88)); cyl(0,0,1.72,.44,.1,mat('#d8f2fa',.2,.2)); 
        with rig(0,-.55,1.25) as F: sph(0,0,0,.24,mat('#ff8a2a',.4,.3),(1.25,.5,.9)); cyl(-.42,0,0,.02,.26,mat('#ff6a1a',.4,.3),.18,rot=(0,-90,0)); f2=Face(.03,-.12,.02,.26,mouth=True) if 'mouth' in Face.__init__.__code__.co_varnames else Face(.03,-.12,.02,.26)
    return dict(C=C,cf=cf,FB=FB,F=F,f2=f2)
A=((.9,-19,4.6),(0,0,2.95),7.6)
def st(m='flat',talk=0,look=(-.6,-.1),fish=False,fm='sad'):
    def g(v,c): c['cf'].set(look,m,(.25+.5*(int(v*9)%2)) if talk and v<talk else 0,blinks(v,3)); c['FB'].show(fish); c['F'].set(.12*math.sin(v*2.2),0,.05*math.sin(v*3)); c['f2'].set((-.6,.4),fm,0,blinks(v,1))
    return g
cb=lambda L,y=70:(lambda d,v,p:bubble(d,170,y,L,(172,y+len(L)*14+36),u=(v-.1)/(sum(map(len,L))*.045)))
sy=lambda n,f=150:(lambda m,t:blip(m,t+.1,n,f,.48,int(t*7)))
ty=lambda v:dict(mood='flat',look=(.8,-.1),R=(60+10*math.sin(v*36),0,40),L=(55,0,40))
B=[dict(d=2.4,cam=A,fn=st('flat',1.4),draw=cb(['NAME OF YOUR','FIRST PET?'],92),pose={'kid':dict(mood='flat',look=(.8,0))},sfx=sy(8)),
 dict(d=1.5,cam=A,fn=st(),say=('kid',['REX.']),y=88,pose={'kid':ty}),
 dict(d=1.5,cam=A,fn=st('flat',.8),draw=cb(['WRONG.'],100),pose={'kid':dict(mood='fear',look=(.8,0))},sfx=lambda m,t:(sy(2)(m,t),m.put(edge(tone([150,158],.35)),t+.1,.4))),
 dict(d=1.6,cam=A,fn=st(),say=('kid',['IT WAS REX!']),y=88,pose={'kid':dict(mood='mad',look=(.8,0),R=(110,10,20))}),
 dict(d=2.2,cam=A,fn=st('mad',1.4),draw=cb(['REX WAS YOUR','SECOND PET.']),pose={'kid':dict(mood='flat',look=(.8,0))},sfx=sy(8)),
 dict(d=1.7,cam=A,fn=st(),say=('kid',['...THE FISH?']),y=88,pose={'kid':dict(mood='sad',look=(.7,.2))}),
 dict(d=2.4,cam=A,fn=st('sad',1.6),draw=cb(['HE HAD A NAME,','DANIEL.']),pose={'kid':dict(mood='sad',look=(0,-.7),head=(10,0,0))},sfx=sy(8,130)),
 dict(d=3.0,cam=A,fn=st('sad',0,(0,-.9),fish=True),cap=('BUBBLES. HIS NAME WAS BUBBLES.',),cy=56,pose={'kid':dict(mood='sad',look=(.6,-.9),L=(130,20,40),R=(130,20,40))},sfx=lambda m,t:[m.put(edge(tone([500+80*i,900+90*i],.12,14)),t+.4+i*.35,.25) for i in range(6)])]
Play('petq',['SECURITY QUESTION','GOES TOO FAR'],{'kid':(KID,-1.35,-.6,0,12,1.02)},s,B,('sotano2',24,.16),hl=(1,),ty=26,tdur=2.35).go()
