from play import *
def s():
    basement('#5a4a78','#5a4032'); warm(1.05); frame(-1.7,2.05,3.9,1.0,1.3,'#d9a63b'); window(1.7,2.05,3.9,1.2,1.4); box(0,-1.5,0,5.2,1.0,1.35,mat('#6a3f22',.4,bump=3),.05); box(-.2,-1.6,1.36,1.0,.6,.03,'#f7f3ea',.01); return {}
A=((.9,-19,4.4),(0,0,2.85),7.4)
b=lambda m='flat',l=(.8,0),**k:dict(dict(mood=m,look=l),**k); n=lambda m='smile',l=(-.8,0),**k:dict(dict(mood=m,look=l),**k)
B=[dict(d=2.3,cam=A,say=('boss',['ANY PREVIOUS','CONVICTIONS?']),pose={'boss':b(),'red':n()},y=74),
 dict(d=1.5,cam=A,say=('red',['NO, SIR!']),pose={'boss':b(),'red':n(L=(160,20,10),R=(160,20,10))},y=78),
 dict(d=1.9,cam=A,say=('boss',["THAT'S A SHAME."]),pose={'boss':b('sad'),'red':n('fear')},y=78,sfx=lambda m,t:m.put(edge(tone([330,262],.5),.02,.2),t,.25)),
 dict(d=2.0,cam=A,say=('boss',['BIGGEST','WEAKNESS?']),pose={'boss':b(),'red':n('flat')},y=74),
 dict(d=1.7,cam='red',h=4.8,say=('red',['HONESTY.']),pose={'red':dict(mood='smile',look=(0,0))},y=44),
 dict(d=2.3,cam='boss',h=4.8,say=('boss',["I DON'T THINK THAT'S","A WEAKNESS."]),pose={'boss':dict(mood='flat',look=(0,0))},y=40),
 dict(d=2.2,cam='red',h=4.6,say=('red',['I DO NOT CARE','WHAT YOU THINK.']),pose={'red':dict(mood='smile',look=(0,0))},y=40,sfx=lambda m,t:sting(m,t+1.2)),
 dict(d=1.5,cam=A,pose={'boss':lambda v:b('fear' if v<.8 else 'smug',(.8,0)),'red':n()}),
 dict(d=1.8,cam=A,say=('boss',["YOU'RE HIRED."]),pose={'boss':b('smile',R=(80,-20,20)),'red':n(L=(160,20,10),R=(160,20,10),z=.1)},y=78,sfx=lambda m,t:ding(m,t+.6)),
 dict(d=2.8,cam=A,say=('red',['GREAT. I ALREADY','HAVE YOUR PASSWORD.']),pose={'boss':lambda v:b('smile' if v<1.4 else 'fear',(.8,0),wide=1 if v<1.4 else 1.15),'red':n('smug')},y=66,sfx=lambda m,t:sting(m,t+1.4))]
Play('interview',['JOB INTERVIEW,','BUT ILLEGAL'],{'boss':(BOSS,-1.25,-.5,.1,16,1.08),'red':(RED,1.25,-.5,.1,-16,1.0)},s,B,('oficina2',56,.16),hl=(1,),ty=28,tdur=2.3).go()
