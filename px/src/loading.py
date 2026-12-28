from play import *
# the loading bar runs to 99% and then lives its life
def s():
    basement('#4a7a6a','#5a4a42'); warm(1.05); box(0,.9,2.6,4.6,.3,1.25,mat('#d9cfb8',.5),.12); box(0,.72,2.82,4.2,.08,.8,mat('#22262f',.5),.05); grp()
    with rig(-2.05,.62,2.85) as BR: box(.5,0,0,1.0,.1,.74,mat('#5dff8a',.4,.8),.02)
    with rig(0,.4,2.85) as BF: f=Face(0,-.0,.37,.78,cheek=None) if False else Face(0,0,.37,.78)
    grp()
    with rig(1.2,-1.4,0) as ch: box(0,0,0,.0001,.0001,.0001,'#000')
    with rig(.75,.2,2.95) as cup: cyl(0,0,0,.2,.32,mat('#f7f3ea',.4)); tube([(.2,0,.25),(.36,0,.2),(.34,0,.08),(.2,0,.06)],.04,mat('#f7f3ea',.4))
    with rig(.9,.25,3.75) as hat: cyl(0,0,0,.42,.62,mat('#ff4d9a',.5),.02); sph(0,0,.66,.11,mat('#ffcf3a',.4,.6))
    return dict(BR=BR,BF=BF,f=f,cup=cup,hat=hat)
A=((.9,-19,4.4),(0,0,2.85),7.4)
def bar(p,m='smile',look=(0,0),cup=False,hat=False,sh=False,tl=0):
    def g(v,c):
        q=p(v) if callable(p) else p; w=4.1*max(.02,q); c['BR'].set(0,0,0,sx=w); x=-2.05+max(.45,w-.55); c['BF'].set(x,0,.02*math.sin(v*4)); c['f'].set(look,m,(.2+.5*(int(v*9)%2)) if v<tl else 0,m=='sleep' or blinks(v)) if m!='sleep' else c['f'].set((0,-1),'smile',0,True); c['cup'].show(cup); c['cup'].set(0,0,.1*abs(math.sin(v*2))); c['hat'].show(hat); c['hat'].set(-1.0+x*0+.6*0+(x-.0),0,0) if False else c['hat'].set(x-.9,0,.0)
    return g
kid=lambda m='smile',l=(0,.7),**k:{'kid':dict(dict(mood=m,look=l),**k)}
num=lambda f:(lambda d,v,p:txt(d,(135,96),f'{f(v)}%',F24,YE,ow=2))
bb=lambda L,x=190,y=70:(lambda d,v,p:(bubble(d,x,y,L,(x,y+len(L)*14+44),u=(v-.1)/(sum(map(len,L))*.045))))
B=[dict(d=2.4,cam=A,fn=bar(lambda v:.99*ease(v/2.0)),draw=num(lambda v:int(99*ease(v/2.0))),pose=kid(),sfx=lambda m,t:[m.put(tone([300+30*i],.08,18),t+i*.1,.25) for i in range(20)]),
 dict(d=1.8,cam=A,fn=bar(.99,'smug'),draw=num(lambda v:99),pose=kid('flat')),
 dict(d=1.8,cam=A,fn=bar(.99,'smile',cup=True),cap=('COFFEE BREAK',),cy=44,pose=kid('flat',L=(75,0,75),R=(75,0,75)),sfx=lambda m,t:m.put(edge(nz(.6,300,1800),.1,.2),t+.3,.12)),
 dict(d=1.8,cam=A,fn=bar(.99,'sleep'),cap=('NAP',),cy=44,pose=kid('sad',head=(6,0,0)),sfx=lambda m,t:m.put(edge(nz(1.2,90,420),.4,.4),t+.2,.4)),
 dict(d=1.8,cam=A,fn=bar(.99,'smile',hat=True),cap=('HIS BIRTHDAY',),cy=44,pose=kid('sad',(0,0)),sfx=lambda m,t:m.put(edge(tone([700,880],.5,1),.02,.05),t+.2,.2)),
 dict(d=1.9,cam=A,fn=bar(.99,'flat'),say=('kid',['PLEASE. ONE MORE.']),y=226,pose=kid('sad',(0,.8),L=(120,-10,60),R=(120,-10,60))),
 dict(d=1.6,cam=A,fn=bar(lambda v:.99 if v<.8 else 1.0,'smile'),draw=lambda d,v,p:txt(d,(135,96),'99%' if v<.8 else '100%',F24,YE,ow=2),pose=kid('smile',(0,.8),L=(165,20,15),R=(165,20,15)),sfx=lambda m,t:ding(m,t+.8)),
 dict(d=2.7,cam=A,fn=bar(lambda v:.02,'smug'),cap=('NOW LOADING: PART 2 OF 40',),cy=44,pose=kid('fear',(0,0),wide=1.2,L=(150,20,20),R=(150,20,20)),sfx=lambda m,t:sting(m,t+.1))]
Play('loading',['WHAT HE DOES','AT 99%'],{'kid':(KID,0,-1.6,-.75,0,.95)},s,B,('oficina2',14,.16),endy=352,hl=(1,),ty=26,tdur=2.35).go()
