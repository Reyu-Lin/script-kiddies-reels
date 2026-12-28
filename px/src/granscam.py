from play import *
def s():
    # split: grandma's living room x=0, call centre x=20
    basement('#d99a66','#7a4d38'); warm(1.05)
    with at(0,.7,0,0,3.4): armchair('#7d3f4d')
    grp(); plant(-1.9,1.5,0,4); frame(1.6,2.05,4.2,1.1,1.4,'#6fa87a')
    with at(1.75,-.4,0): cyl(0,0,0,.5,1.6,mat('#8a5530',.5)); 
    with at(1.75,-.4,1.6,0,2.4): lamp(0,0,0,power=4)
    grp(); box(20,2.02,-1,10,.1,16,mat('#4a5a78',.9),0); warm(1.0,20); [box(17.6+i*1.7,1.3,0,.1,1.6,3.4,mat('#7a8aa0',.8),.03) for i in range(4)]; box(20,-.9,0,3.8,1.2,1.4,mat('#8a93a5',.5),.05)
    with at(21.1,-.7,1.42,0,2.7): crt('#6fd3ff',1.3)
    return {}
E_=lambda **k:(lambda v:dict(dict(mood='smile',look=(0,.1),R=(133,-6,92),L=(60,0,60)),**{a:(b(v) if callable(b) else b) for a,b in k.items()}))
SC=lambda **k:(lambda v:dict(dict(mood='smug',look=(-.2,.2),R=(133,-6,92),L=(70,0,60)),**{a:(b(v) if callable(b) else b) for a,b in k.items()}))
g=((.9,-18,4.3),(0,0,2.9),6.4); c_=((20.9,-18,4.4),(20,0,3.05),6.4)
def hr(h): return lambda d,v,p:txt(d,(W/2,40),h,F16,YE,ow=2)
B=[dict(d=2.7,cam=c_,say=('scam',['HELLO, YOUR PC HAS','A VIRUS, MADAM.']),pose={'scam':SC()},y=70,sfx=lambda m,t:m.put(edge(tone([440,480],.3)),t,.1)),
 dict(d=2.2,cam=g,say=('gran',['OH DEAR. WHICH','BUTTON, SWEETIE?']),pose={'gran':E_(mood='sad')},y=60),
 dict(d=2.0,cam=c_,say=('scam',['CLICK "START".']),pose={'scam':SC()},y=70,draw=hr('MINUTE 2')),
 dict(d=2.2,cam=g,say=('gran',['START WHAT?','THE OVEN?']),pose={'gran':E_()},y=60),
 dict(d=2.0,cam=c_,say=('scam',['THE MOUSE, MADAM.']),pose={'scam':SC(mood='flat')},y=70,draw=hr('HOUR 1')),
 dict(d=2.2,cam=g,say=('gran',['THE CAT ATE IT','LAST WINTER.']),pose={'gran':E_()},y=60),
 dict(d=2.2,cam=c_,say=('scam',['PLEASE. JUST.','PRESS. ENTER.']),pose={'scam':SC(mood='sad',look=(0,-.6),head=(12,0,0))},y=70,draw=hr('HOUR 6')),
 dict(d=2.3,cam=g,say=('gran',['LET ME TELL YOU','ABOUT 1962...']),pose={'gran':E_()},y=60),
 dict(d=1.9,cam=c_,pose={'scam':lambda v:dict(mood='mad',o=1,look=(0,.5),L=(160,25,10),R=(160,25,10),x=.05*math.sin(v*45))},cap=('HE HUNG UP',),sfx=lambda m,t:(sting(m,t),m.put(click(),t+.6,1.3))),
 dict(d=2.9,cam=((.8,-17,4.1),(0,0,2.9),4.7),say=('gran',["THAT'S 40 SCAMMERS",'THIS WEEK.']),pose={'gran':lambda v:dict(mood='smug',look=(0,0),L=(70,-12,80),R=(70,-12,80))},y=40,sfx=lambda m,t:ding(m,t+1.4))]
VO['scam']=200
SCM=dict(top='#c9ced4',leg='#2f3b52',hair='#1b1512',style='short',skin='#e8b590',tie='#8d55b8')
PHONE.update(('gran','scam'))
Play('granscam',['HE CALLED THE','WRONG GRANDMA'],{'gran':(GRAN,0,-.5,.35,0,1.02),'scam':(SCM,19.7,.35,.55,0,1.05)},s,B,('oficina3',50,.14),hl=(1,),ty=26,tdur=2.6).go()
