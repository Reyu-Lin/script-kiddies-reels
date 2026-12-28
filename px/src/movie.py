from play import *
def s():
    box(0,2.2,-1,60,.2,16,mat('#0c1f1a',.9),0); box(0,0,-1.1,60,12,1.1,mat('#122a24',.6),0); r=random.Random(3)
    R=[]
    for j in range(4):
        for w in(0,1):
            with rig(0,0,9*w) as g_: [box(r.uniform(-3.4,3.4),2.05,r.uniform(0,9),.11,.03,r.uniform(.15,.6),mat('#2dff88',.4,r.choice([.5,1.2,2.4])),0) for i in range(11)]
            R.append((g_,j))
    grp(); area(0,-9,5,3,170,'#ffd9b0',(0,0,3))
    box(0,-1.1,1.35,4.2,1.2,.12,mat('#27303a',.4),.03)
    with at(0,-1.35,1.47,0,3.6): keyb()
    area(-4,-6,5,3,420,'#6dffb0',(0,0,2)); area(4,-6,4,3,520,'#5aa8ff',(0,0,2)); area(0,-7,1,3,120,'#4dff9a',(0,0,2.5)); return dict(idle=lambda t,c:[g.set(0,0,-((t*(1.2+.7*j))%9)) for g,j in R])
typ=lambda v,g=1:dict(mood='mad',look=(0,-.6),L=(62+10*math.sin(v*38)*g,2,40),R=(62+10*math.cos(v*41)*g,2,40),lean=4)
keys=lambda n,s0=0:(lambda m,t:[m.put(key(),t+s0+i*.062,.8) for i in range(n)])
B=[dict(d=2.4,cam='red',h=5.2,pose={'red':lambda v:typ(v)},sfx=keys(36)),
 dict(d=1.5,cam='red',h=4.7,say=('red',["I'M IN."]),pose={'red':lambda v:dict(mood='smug',look=(0,0),L=(62,2,40),R=(62,2,40))},y=44,sfx=lambda m,t:sting(m,t)),
 dict(d=1.5,cam='red',h=4.7,say=('boss',['"IN WHAT?"']),off='down',y=318,pose={'red':lambda v:dict(mood='flat',look=(0,0) if v<.7 else (.7,.6),L=(62,2,40),R=(62,2,40))}),
 dict(d=1.7,cam='red',h=4.5,say=('red',["I DON'T KNOW."]),pose={'red':lambda v:dict(mood='sad',L=(62,2,40),R=(62,2,40))},y=44),
 dict(d=1.6,cam='red',h=4.7,say=('boss',['"SO GET OUT."']),off='down',y=318,pose={'red':lambda v:dict(typ(v),mood='mad') if v>.6 else dict(mood='flat',L=(62,2,40),R=(62,2,40))},sfx=keys(15,.6)),
 dict(d=1.7,cam='red',h=4.5,say=('red',["I'M OUT."]),pose={'red':lambda v:dict(mood='smug',look=(0,0),L=(62,2,40),R=(62,2,40))},y=44,sfx=lambda m,t:sting(m,t)),
 dict(d=1.5,cam='red',h=4.7,say=('boss',['"OF WHAT?"']),off='down',y=318,pose={'red':lambda v:dict(mood='flat' if v<.8 else 'fear',L=(62,2,40),R=(62,2,40))}),
 dict(d=2.4,cam='red',h=4.2,say=('red',['...THE BUILDING?']),pose={'red':lambda v:dict(mood='fear',look=(-.8,0) if v<1 else (.8,0),L=(62,2,40),R=(62,2,40))},y=44)]
Play('movie',['IF MOVIE HACKING','WAS HONEST'],{'red':(RED,0,.1,.25,0,1.1)},s,B,('tension',0,.2),hl=(1,),ty=34).go()
