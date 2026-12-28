from play import *
def s():
    basement('#3a3a5a','#4a4048'); area(-4,-6,8,4,1500,'#ffe2b8',(0,0,1.5)); area(5,-6,4,3,700,'#8fb4ff',(0,0,1.5)); deskpc(-1.9,.8,0,w=1.6,k=3.6); grp(); box(20,2.02,-1,10,.1,16,mat('#d99a66',.9,bump=2),0); warm(1.05,20); frame(18.5,1.95,4.0,1.1,1.3,'#6fa87a'); window(21.5,1.95,3.9,1.2,1.4,'#7ab0e0'); return {}
K=((.8,-18,4.3),(0,0,2.95),6.2); G=((20.8,-18,4.3),(20,0,2.95),6.2)
ph=dict(R=(133,-6,92))
k=lambda m='mad',l=(0,0),**q:dict(dict(mood=m,look=l),**ph,**q); g=lambda m='smile',l=(0,.1),**q:dict(dict(mood=m,look=l),**ph,**q)
B=[dict(d=2.6,cam=K,say=('kid',['PAY $1,000,000 OR','I DELETE YOUR FILES.']),pose={'kid':k()},y=66),
 dict(d=2.2,cam=G,say=('gran',['I CAN DO','$3 AND A SCARF.']),pose={'gran':g()},y=58),
 dict(d=1.7,cam=K,say=('kid',['$900,000!']),pose={'kid':k()},y=70),
 dict(d=1.7,cam=G,say=('gran',['$2. NO SCARF.']),pose={'gran':g()},y=62),
 dict(d=1.9,cam=K,say=('kid',["THAT'S NOT HOW",'IT WORKS!']),pose={'kid':k('fear')},y=66),
 dict(d=1.5,cam=G,say=('gran',['$1.']),pose={'gran':g('smug')},y=62),
 dict(d=1.9,cam=K,say=('kid',['OK! $3! AND','THE SCARF!']),pose={'kid':k('sad',(0,.4))},y=66),
 dict(d=2.0,cam=G,say=('gran',['WHAT COLOR,','SWEETIE?']),pose={'gran':g()},y=58),
 dict(d=1.6,cam=K,say=('kid',['...BLUE.']),pose={'kid':k('sad',(0,-.8),head=(12,0,0))},y=70),
 dict(d=2.8,cam=G,say=('gran',['DINNER AT 7.','WASH YOUR HANDS.']),pose={'gran':g('smug',(0,0))},y=58,sfx=lambda m,t:sting(m,t+1.0))]
PHONE.update(('gran','kid'))
Play('ransom',['WORST RANSOM','NEGOTIATOR EVER'],{'kid':(KID,.35,-.6,0,0,1.08),'gran':(GRAN,20,-.6,0,0,1.05)},s,B,('sotano1',40,.16),hl=(0,),ty=26,tdur=2.5).go()
