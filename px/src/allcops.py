from play import *
def s():
    basement('#3a3a5a','#4a4048'); area(-4,-6,8,4,1700,'#ffe2b8',(0,0,1.5)); area(5,-6,4,3,800,'#8fb4ff',(0,0,1.5)); tube([(0,0,9),(0,0,7.6)],.03,mat(INK)); cyl(0,0,7.2,.5,.4,mat('#e8a13a',.6,1.2),.18); point(0,-.6,6.8,110,'#ffd08a',.2)
    box(0,-1.6,0,3.6,1.3,1.25,mat('#6a4a38',.5,bump=3),.06); box(0,-1.7,1.25,.7,.5,.3,mat('#2a2f3d',.4),.05); grp(); H=[]
    for i,x in enumerate((-1.45,0,1.45)):
        with rig(x,-.3+.2*(i==1),0) as h: cyl(0,0,3.0,.95,.08,mat(['#6a4a30','#3a3f4b','#5a3a4a'][i],.7)); cyl(0,0,3.05,.62,.45,mat(['#6a4a30','#3a3f4b','#5a3a4a'][i],.7),.52,.08); cyl(0,0,3.07,.64,.12,mat('#1c1713',.7))
        H.append(h); grp()
    BG=[]
    for i,x in enumerate((-1.45,0,1.45)):
        with rig(x+.45,-1.15+.2*(i==1),2.0) as b: sph(0,0,0,.3,mat('#ffd23a',.3,.4,.3),(1,.3,1)); sph(0,-.08,0,.17,mat('#e0a020',.3,.3,.3),(1,.3,1))
        BG.append(b); grp()
    [b.show(False) for b in BG]; return dict(H=H,BG=BG,idle=lambda t,c:([h.show(True) for h in H],[b.show(False) for b in BG]))
A=((.9,-19,4.8),(0,0,2.85),7.2)
def bg(k,off=0):
    def f(v,c):
        for i,b in enumerate(c['BG']): u=v-.35*i; b.show(k>i and (k<3 or u>0)); b.set(k=boing(max(.02,u),.3) if u<1.2 else 1)
        [h.show(True) for h in c['H']]
    return f
sus=lambda m,l:dict(mood=m,look=l)
B=[dict(d=2.0,cam=A,say=('a',['WE ARE ALL','HACKERS HERE.']),pose={'a':sus('smug',(0,0)),'b':sus('smug',(-.8,0)),'c':sus('smug',(-.8,0))},y=66),
 dict(d=1.8,cam=A,say=('b',['YES. HACKERS.']),pose={'b':sus('smile',(0,0)),'a':sus('flat',(.8,0)),'c':sus('flat',(-.8,0))},y=70),
 dict(d=1.8,cam=A,say=('c',['I LOVE CRIME.']),pose={'c':sus('smile',(0,0)),'a':sus('flat',(.8,0)),'b':sus('flat',(.8,0))},y=70),
 dict(d=1.6,cam=A,pose={'a':lambda v:sus('mad',(.9 if int(v*3)%2 else .3,0)),'b':lambda v:sus('mad',(.8 if int(v*3)%2 else -.8,0)),'c':lambda v:sus('mad',(-.9 if int(v*3)%2 else -.3,0))},sfx=lambda m,t:[m.put(click(),t+i*.33,.7) for i in range(5)]),
 dict(d=1.7,cam=A,say=('a',['POLICE!','NOBODY MOVE!']),fn=bg(1),y=66,pose={'a':dict(mood='mad',look=(.8,0),L=(95,20,20)),'b':dict(mood='fear',wide=1.15),'c':dict(mood='fear',wide=1.15)},sfx=lambda m,t:sting(m,t)),
 dict(d=1.9,cam=A,say=('b',['NO. POLICE!']),fn=bg(2),y=70,pose={'a':dict(mood='fear',look=(.8,0),wide=1.15),'b':dict(mood='mad',look=(-.8,0),L=(95,20,20)),'c':dict(mood='fear',wide=1.15)},sfx=lambda m,t:sting(m,t)),
 dict(d=1.9,cam=A,say=('c',['...ALSO POLICE.']),fn=lambda v,c:([b.show(True) for b in c['BG']],[h.show(True) for h in c['H']]),y=70,pose={'a':dict(mood='sad',look=(.8,0)),'b':dict(mood='sad',look=(.8,0)),'c':dict(mood='sad',look=(0,0))},sfx=lambda m,t:m.put(edge(tone([330,262],.7),.02,.3),t+.1,.3)),
 dict(d=1.7,cam=A,cap=('6 MONTHS UNDERCOVER',),fn=lambda v,c:([b.show(True) for b in c['BG']],[h.show(True) for h in c['H']]),pose={k:dict(mood='sad',look=(0,-.8),head=(14,0,0)) for k in 'abc'},sfx=lambda m,t:m.put(edge(nz(1.5,2500,6000)*(np.sin(PI2*7*tt(1.5))>.3),.05,.1),t,.07)),
 dict(d=2.6,cam=A,say=('b',['SO... WHO DID','ALL THE CRIMES?']),fn=lambda v,c:([b.show(True) for b in c['BG']],[h.show(True) for h in c['H']]),y=66,pose={'a':lambda v:sus('flat' if v<1.3 else 'fear',(.8,0) if v<1.3 else (0,0)),'b':sus('flat',(0,0)),'c':lambda v:sus('flat' if v<1.3 else 'fear',(-.8,0) if v<1.3 else (0,0))},sfx=lambda m,t:sting(m,t+1.3))]
VO.update(a=170,b=230,c=130)
mk=lambda top,hair,st,skin,**k:dict(top=top,leg='#3a3a4a',hair=hair,style=st,skin=skin,**k)
Play('allcops',['EVERYONE IN THIS','MEETING IS A HACKER'],{'a':(mk('#7a6a5a','#2a2018','short','#e8b590',belly=1.1),-1.45,-.3,0,8,.98),'b':(mk('#5a6070','#8a5a30','short','#c98d63',glasses='#0c0c10'),0,-.1,0,0,.98),'c':(mk('#7a5a6a','#c9ced4','short','#f0c6a6',belly=1.1),1.45,-.3,0,-8,.98)},s,B,('tension',30,.14),hl=(1,),ty=26,tdur=1.95).go()
