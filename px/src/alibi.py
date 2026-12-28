from play import *
def s():
    basement('#3a4a6a','#4a4048'); area(-4,-6,8,4,900,'#ffe2b8',(0,0,1.5)); area(5,-6,4,3,420,'#8fb4ff',(0,0,1.5)); [box(0,2.0,i*.75+1.2,9,.03,.05,mat('#5a6a8a',.8),0) for i in range(8)]; warm(1.0,20); window(20+1.6,2.05,3.4,1.2,1.5,'#101a33'); r=random.Random(3)
    [box(20+1.1+r.uniform(0,1.05),1.98,3.45+r.uniform(0,1.35),.02,.02,.16,mat('#8fc4ff',.4,1),0) for i in range(26)]
    return {}
A=((.9,-19,4.4),(0,0,2.8),7.8)
CK=lambda q:(lambda d,v,p:(txt(d,(W/2,96),str(max(1,math.ceil(q-v))),F24,YE,ow=2)))
B=[dict(d=2.6,cam='cop',h=5.4,say=('cop',['THE POWER WENT OUT','AT 9. A SERVER','WAS STOLEN AT 10.']),pose={'cop':dict(mood='mad',look=(0,0),R=(70,0,70))},y=108),
 dict(d=2.4,cam='red',h=4.6,say=('red',['A: I WAS ASLEEP.','ALL NIGHT.']),pose={'red':dict(mood='flat',look=(0,0))},y=40,sfx=lambda m,t:ding(m,t)),
 dict(d=2.4,cam='gran',h=4.6,say=('gran',['B: I WAS KNITTING.','BY CANDLELIGHT.']),pose={'gran':dict(mood='smile',look=(0,0))},y=40,sfx=lambda m,t:ding(m,t)),
 dict(d=2.4,cam='new',h=4.6,say=('new',['C: I WATCHED TV.','UNTIL MIDNIGHT.']),pose={'new':dict(mood='smile',look=(0,0))},y=40,sfx=lambda m,t:ding(m,t)),
 dict(d=4.0,cam=A,cap=('WHO IS LYING?',),cy=40,draw=CK(4.0),pose={'red':lambda v:dict(mood='flat',look=(.8*math.sin(v*2),0)),'gran':dict(mood='smile'),'new':lambda v:dict(mood='fear',look=(-.8*math.sin(v*3),.2))},sfx=lambda m,t:[m.put(click(),t+i,1.) or m.put(tone([880],.06),t+i,.2) for i in range(4)]),
 dict(d=1.9,cam='new',h=4.2,cap=('C: NO POWER','NO TV'),pose={'new':lambda v:dict(mood='fear',wide=1.2,look=(0,0),L=(150,20,20),R=(150,20,20))},sfx=lambda m,t:sting(m,t)),
 dict(d=2.6,cam='new',h=4.2,say=('new',['...IT HAD','BATTERIES?']),pose={'new':lambda v:dict(mood='smile' if v<1.4 else 'fear',look=(.7,.3))},y=36)]
NEW=dict(top='#e07a3a',hair='#f0c04a',style='spike',skin='#f0c6a6')
Play('alibi',['ONE OF THESE','ALIBIS IS FAKE'],{'cop':(COP,20,-.5,0,0,1.12),'red':(RED,-1.42,-.5,0,0,1),'gran':(GRAN,0,-.5,0,0,1),'new':(NEW,1.42,-.5,0,0,1)},s,B,('tension',4,.18),hl=(1,),ty=30,tdur=2.6).go()
