from play import *
def s():
    basement('#2f5a8a','#4a4048'); warm(1.05); box(0,2.05,2.2,6,.08,3.4,mat('#1d3a6a',.6),.03); [box(-1.7+i*.85,1.98,2.4,.5,.05,.4+.45*i,mat('#5dff8a' if i<4 else '#ff4d4d',.4,.8),.02) for i in range(5)]; plant(-2.1,1.2,0,4.4); grp()
    F=[]
    with rig(1.75,1.6,3.2) as w: window(0,.4,0,1.2,1.5,'#7ab0e0')
    return {}
A=((.6,-18,4.2),(0,0,2.95),6.2)
def P(m='smile',look=(0,0),w=1,**k): return lambda v:dict(dict(mood=m,look=look,wide=w,L=(72,-14,72),R=(72,-14,72)),**{a:(b(v) if callable(b) else b) for a,b in k.items()})
ap=lambda m,t:m.put(nz(1.0,1500,7000)*(np.sin(PI2*8*tt(1.0))>-.2)*ex(1.0,2),t,.12)
B=[dict(d=2.4,cam=A,say=('boss',['WELCOME TO THE','FAMILY.']),pose={'boss':P()},y=66,sfx=lambda m,t:ding(m,t)),
 dict(d=2.3,cam=A,say=('boss',['WE DO NOT SAY','"CRIME" HERE.']),pose={'boss':P('smile',w=1.08)},y=60),
 dict(d=2.4,cam=A,say=('boss',['WE SAY "SURPRISE','WITHDRAWAL".']),pose={'boss':P('smile',w=1.12,head=lambda v:(0,6,0))},y=60),
 dict(d=2.3,cam=((.6,-17,4.2),(0,0,3.1),5.0),say=('boss',['YOUR LUNCH BREAK','IS IN 2031.']),pose={'boss':P('smile',w=1.18)},y=44),
 dict(d=2.4,cam=((.6,-17,4.2),(0,0,3.2),4.2),say=('boss',['BLINKING IS NOT','COVERED.']),pose={'boss':P('smile',w=1.28)},y=40,sfx=lambda m,t:m.put(edge(tone([1200],1.6),.6,.2),t,.05)),
 dict(d=1.5,cam=((.6,-17,4.2),(0,0,3.3),3.6),pose={'boss':P('smile',w=1.35)},sfx=lambda m,t:m.put(edge(tone([1200,1207],1.4),.1,.1),t,.1)),
 dict(d=2.6,cam=A,say=('boss',['ANY QUESTIONS?','WRONG.']),pose={'boss':lambda v:dict(mood='smile' if v<1.2 else 'mad',look=(0,0),L=(75,0,75) if v<1.2 else (95,-10,20),R=(75,0,75) if v<1.2 else (10,14,10))},y=60,sfx=lambda m,t:sting(m,t+1.0))]
class C(Play):
    def build(s):
        u=Play.build(s); b=s.A['boss']
        def f(t): u(t); f.pts=u.pts; [ (w.show(True),p.show(True),l.show(False)) for e,w,p,bb,l in b.face.eye ]
        return f
C('corpboss',['A MESSAGE FROM','YOUR NEW BOSS'],{'boss':(BOSS,0,-.4,.3,0,1.15)},s,B,('oficina1',20,.17),hl=(1,),ty=26,tdur=2.4).go()
