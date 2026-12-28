from play import *
def s():
    basement('#6a5aa0','#6a4a3a'); warm(1.0); window(-1.4,2.05,4.6,1.3,1.4,'#1c2f66'); shelf(1.3,1.9,5.0,1.7,seed=9); box(.7,-.9,1.3,3.0,1.2,.12,mat('#8a5a38',.5,bump=3),.03); [box(.7+e*1.35,-.9,0,.16,1.0,1.3,'#6a4228',.02) for e in(-1,1)]; grp()
    C,cf=c_crt(1.05,-.7,1.42,k=.72); grp(); M_,mf=c_modem(-.35,-1.15,1.42,k=.42)
    # the hall phone and mum, far to the right
    box(20,2.02,-1,9.8,.1,16,mat('#d9a066',.9,bump=2),0); warm(1.05,20); box(21.2,1.0,0,1.6,1.0,2.1,mat('#7a4d2e',.5,bump=3),.04); frame(18.6,1.95,3.6,1.1,1.4,'#6fa87a')
    rm=mat('#e0364a',.35); box(21.2,.8,2.1,.95,.75,.38,rm,.12); cyl(21.2,.4,2.3,.26,.06,mat('#f7f3ea',.4),rot=(80,0,0)); grp()
    limb([(20.5,-.85,2.55),(20.64,-.9,2.92),(20.54,-.85,3.3)],.11,rm); sph(20.42,-.82,2.5,.2,rm); sph(20.44,-.82,3.34,.2,rm); tube([(20.48,-.8,2.35),(20.73,-.6,1.6),(20.95,-.3,1.7),(21.05,.3,2.2)],.04,mat('#8a1f2c',.5)); grp()
    # progress bar panel
    with rig(0,-2.6,5.15) as pn: box(0,.05,0,3.9,.1,1.15,mat('#c9ced4',.5),.05); box(0,-.02,.82,3.7,.05,.26,mat('#2a4aa0',.5),.02); box(0,-.02,.18,3.5,.05,.42,mat('#f7f3ea',.5),.02)
    bars=[]
    for i in range(14):
        with rig(-1.62+i*.25,-2.68,5.38) as b: box(0,0,0,.2,.03,.32,mat('#2a62d8',.5,.3),.01)
        bars.append(b)
    def pr(p):
        pn.show(p is not None); [b.show(p is not None and p*14>i) for i,b in enumerate(bars)]
    def idle(t,c): lights(M_,t); cf.set((-.5,.2),'smile',0,blinks(t,2)); mf.set((0,0),'fear',.7+.3*(int(t*9)%2)); M_.set(*shake(t,.03)); pr(None)
    return dict(pr=pr,idle=idle,cf=cf,mf=mf,M=M_,C=C)
def st(a,b,T=2,dead=False):
    def f(v,c):
        c['idle'](v+3,c); c['pr'](a+(b-a)*min(1,v/T)) if not dead else c['pr'](None)
        if dead: c['cf'].set((0,0),'sad',0,False); c['mf'].set((0,0),'flat',0,True); c['M'].set(0,0,0)
    return f
R=((.9,-19,4.4),(0,0,3.0),8.4)
sit=dict(L=(55,0,40),R=(55,0,40),look=(.8,.2))
def scr(m,t,d): x=tt(d); m.put(edge(np.where(x<.5,.5*np.sin(PI2*2100*x),.8*modem(d)),.01,.04),t,.28)
B=[dict(d=2.3,cam=R,fn=st(0,.2,2.3),pose={'kid':lambda v:dict(sit,mood='smile')},sfx=lambda m,t:(scr(m,t+.3,2.0),[m.put(edge(tone([697+70*i,1209+90*i],.08)),t+i*.09,.3) for i in range(4)])),
 dict(d=1.6,cam=R,fn=st(.2,.45,1.6),cap=('20 MINUTES LATER',),cy=126,pose={'kid':lambda v:dict(sit,mood='flat',look=(0,1))},sfx=lambda m,t:scr(m,t,1.5)),
 dict(d=1.6,cam=R,fn=st(.45,.97,1.4),cap=('2 HOURS LATER',),cy=126,pose={'kid':lambda v:dict(mood='sad',look=(.6,.4),head=(16,0,0),L=(120,-10,70),R=(120,-10,70))},sfx=lambda m,t:scr(m,t,1.5)),
 dict(d=1.5,cam=R,fn=st(.97,.985,1.4),say=('kid',['99%!!!']),y=130,pose={'kid':lambda v:dict(mood='smile',look=(0,0),wide=1.15,L=(160,20,10),R=(160,20,10),z=hop(v,3,.12))},sfx=lambda m,t:m.put(riser(1.4),t,.2)),
 dict(d=2.4,cam=((20.8,-18,4.3),(20.1,0,2.8),6.8),say=('mom',['HELLO?','WHO IS THIS?']),fn=st(0,0,1,True),pose={'mom':lambda v:dict(mood='smile',look=(-.3,.2),R=(135,-15,95))},sfx=lambda m,t:(m.put(click(),t,1.3),scr(m,t+.1,2.0))),
 dict(d=1.6,cam=((.6,-17,4.2),(-.35,0,2.8),5.0),fn=st(0,0,1,True),pose={'kid':lambda v:dict(mood='fear',look=(0,0),wide=1.2)},sfx=lambda m,t:(m.put(thud(55,.8,5),t,1.2),m.put(edge(tone([440,350],1.2),.01,.02),t+.2,.1))),
 dict(d=2.6,cam=((.6,-17,4.2),(-.35,0,2.8),4.6),say=('kid',['MOOOOOM!']),fn=st(0,0,1,True),y=40,pose={'kid':lambda v:dict(mood='mad',look=(0,.4),o=1,wide=1.1,L=(150,25,30),R=(150,25,30),x=.03*math.sin(v*50))},sfx=lambda m,t:sting(m,t))]
from snd import riser
MOM=dict(top='#c85a7a',leg='#4a3a5a',hair='#7a3a20',style='long',skin='#e8b590',apron='#f1ece0')
Play('net95',['GOING ONLINE','IN 1995'],{'kid':(KID,-.95,-.1,0,8,1.05),'mom':(MOM,19.7,-.3,0,0,1.08)},s,B,('sotano4',20,.12),hl=(1,),ty=120,tdur=2.2).go()
