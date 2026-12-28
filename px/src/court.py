from play import *
def s():
    basement('#4f7a70','#5a3a2a'); warm(1.05); box(0,.9,0,3.6,1.4,3.0,mat('#6a3f22',.5,bump=3),.08); box(0,.85,2.95,3.9,1.6,.16,mat('#8a5530',.45,bump=3),.04); grp()
    with rig(1.15,.2,3.2) as gv: box(0,0,.28,.5,.24,.24,mat('#8a5530',.5),.05); cyl(.0,0,-.0,.05,.3,mat('#6a3f22',.5)); 
    warm(1.05,20); box(20,-1.2,0,3.0,.14,1.5,mat('#6a3f22',.5,bump=3),.05); box(20,-1.2,1.45,3.2,.3,.12,mat('#8a5530',.45),.04); warm(1.05,34); box(34,-1.0,0,4.2,.5,1.35,mat('#6a3f22',.5,bump=3),.05)
    def idle(t,c): gv.set()
    return dict(gv=gv,idle=idle)
def bang(v,c): u=(v*3.2)%1; c['gv'].set(0,0,.35*abs(math.cos(math.pi*u)) if v<.95 else 0,ry=-35*abs(math.cos(math.pi*u)) if v<.95 else 0)
J=((.9,-19,5.2),(0,0,4.3),6.6)
def J_(m,l=(0,-.7),**k): return lambda v:dict(mood=m,look=l,**k)
bangs=lambda m,t:[m.put(thud(150,.2,18),t+.16+i*.31,1.2) or m.put(click(),t+.16+i*.31,1) for i in range(3)]
B=[dict(d=2.6,cam=J,fn=bang,say=('jud',['YOU HACKED A BANK','AT 3 A.M.']),pose={'jud':J_('mad')},y=112,sfx=bangs),
 dict(d=2.2,cam='kid',h=5.0,say=('kid',['YOUR HONOR,','I WAS AFK.']),pose={'kid':dict(mood='sad',look=(0,.8))},y=40),
 dict(d=1.7,cam=J,say=('jud',['WHAT IS AFK?']),pose={'jud':J_('flat',(0,-.5))},y=76),
 dict(d=2.0,cam='kid',h=4.8,say=('kid',['AWAY FROM','KEYBOARD.']),pose={'kid':dict(mood='flat',look=(0,.8))},y=40),
 dict(d=1.9,cam=J,say=('jud',['THEN WHO TYPED','ALL NIGHT?']),pose={'jud':J_('mad')},y=70),
 dict(d=1.5,cam='kid',h=4.4,pose={'kid':lambda v:dict(mood='fear',look=(0,.6) if v<.7 else (1,.1),wide=1.1)},sfx=lambda m,t:sting(m,t+.65)),
 dict(d=2.0,cam=((34.7,-18,3.6),(34,0,2.35),4.4),cap=('THE CAT',),pose={},sfx=lambda m,t:[m.put(key(),t+.1+i*.13,.9) for i in range(12)]),
 dict(d=2.6,cam=J,fn=bang,say=('jud',['LOCK UP','THE CAT.']),pose={'jud':J_('mad',(.3,-.6))},y=76,sfx=bangs)]
import play
class P2(Play):
    def build(s):
        u=Play.build(s)
        with rig(34,-.9,1.4) as kt:
            with at(k=3.0): cat('#e08b3a')
        with at(34,-1.15,1.36,0,2.6): keyb()
        kt.set(0,.35,0); 
        def f(t): u(t); f.pts=u.pts; kt.set(.05*math.sin(t*13),.3,0,rz=0,sz=1+.05*math.sin(t*26))
        return f
JUD=dict(top='#1d1a22',leg='#1d1a22',hair='#e6e8ee',style='long',skin='#e8b590',glasses='#2a2f3a')
P2('court',['HACKER TRIAL','1995'],{'jud':(JUD,0,.7,2.0,0,1.1),'kid':(dict(KID,tie='#c8342c'),20,-.4,0,0,1.1)},s,B,('oficina2',30,.14),hl=(1,),ty=36,tdur=2.4).go()
