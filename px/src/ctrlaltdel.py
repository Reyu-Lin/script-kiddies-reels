from play import *
# three keys that only work together: a tiny superhero team
def s():
    basement('#c85a4a','#6a4a3a'); warm(1.05); box(0,.2,0,6,1.8,2.0,mat('#8a5a38',.5,bump=3),.05); grp(); C,cf=c_crt(0,.2,2.0,k=1.05); grp(); K=[]
    for x,n,c,w in((-1.4,'CTRL','#f1ead9',1.25),(0,'ALT','#f1ead9',1.1),(1.4,'DEL','#ff8a8a',1.1)):
        with rig(x,-1.5,.0,0,.9) as r:
            cyl(0,0,.22,w*.66,1.25,mat(c,.45),w*.5,.08,rot=(0,0,45),n=4); feet(.28,l=.12); grp(); f=Face(0,-.62,.72,.62); grp()
            with rig(0,.42,.2) as cp: box(0,0,0,1.25,.05,1.2,mat('#2f6bff',.7),.05,(12,0,0))
        K.append((r,f,cp)); grp()
    return dict(C=C,cf=cf,K=K)
A=((.9,-19,5.2),(0,0,2.75),8.3)
def st(m='smile',talk=None,look=(0,0),cm='flat',jump=0,frozen=False,cape=False,l3=None,off=False):
    def g(v,c):
        for i,(r,f,cp) in enumerate(c['K']): r.set(0,0,hop(v+i*.07*(jump<2),2.2,.5 if jump>1 else .18)*(jump>0)); f.set(l3[i] if l3 else look,m,(.25+.5*(int(v*9)%2)) if talk==i and v<1.1 else 0,blinks(v,i)); cp.show(cape)
        c['C'].on.show(not off); c['C'].off.show(off); c['cf'].set((0,0),cm,0,frozen or off or blinks(v,5) and not frozen); c['C'].set(0,0,0)
        if frozen: c['cf'].set((.8,.6),'flat',.5,False)
    return g
kb=lambda i,L,y=196:(lambda d,v,p:bubble(d,[60,135,208][i],y,L,([45,135,226][i],y+len(L)*14+38),u=(v-.1)/(sum(map(len,L))*.045)))
sy=lambda n,f:(lambda m,t:blip(m,t+.1,n,f,.42,int(t*7)))
B=[dict(d=2.2,cam=A,fn=st('fear',look=(0,1),frozen=True),cap=('THE COMPUTER IS FROZEN',),cy=100,sfx=lambda m,t:m.put(edge(tone([220,233],1.6),.02,.1),t+.1,.2)),
 dict(d=2.0,cam=A,fn=st('flat',0,frozen=True,l3=[(0,0),(-.8,0),(-.8,0)]),draw=kb(0,['I DO NOTHING','ALONE.']),sfx=sy(7,240)),
 dict(d=1.9,cam=A,fn=st('flat',1,frozen=True,l3=[(.8,0),(0,0),(-.8,0)]),draw=kb(1,['NOBODY KNOWS','WHAT I DO.']),sfx=sy(7,320)),
 dict(d=1.9,cam=A,fn=st('sad',2,frozen=True,l3=[(.8,0),(.8,0),(0,0)]),draw=kb(2,['I ONLY RUIN','THINGS.']),sfx=sy(6,200)),
 dict(d=1.6,cam=A,fn=st('smug',look=(0,0),frozen=True,cape=True),cap=('BUT TOGETHER...',),sfx=lambda m,t:[m.put(tone([f,f*1.5],.6,3),t+i*.25,.35) for i,f in enumerate((262,330,392))]),
 dict(d=1.5,cam=A,fn=lambda v,c:st('mad',look=(0,1),frozen=v<.95,cape=True,jump=2,off=v>=.95)(v,c),cap=('CTRL + ALT + DEL',),sfx=lambda m,t:[(m.put(click(),t+.45+i*.02,1.2),m.put(thud(110,.3,12),t+.45,1)) for i in range(3)]),
 dict(d=1.7,cam=A,fn=lambda v,c:st('smile',look=(0,1),cm='smile',cape=True,jump=1)(v,c),cap=('IT WORKS AGAIN',),sfx=lambda m,t:[m.put(tone([f,f*2],.4,5),t+i*.09,.35) for i,f in enumerate((523,659,784,1047))]),
 dict(d=2.4,cam=A,fn=lambda v,c:st('sad',cm='flat',cape=True,l3=[(.6,0),(0,0),(-.6,0)])(v,c),cap=('NOBODY HAD SAVED ANYTHING',),sfx=lambda m,t:sting(m,t+.2))]
Play('ctrlaltdel',['THE SMALLEST','SUPERHERO TEAM'],{},s,B,('local1',40,.17),hl=(1,),ty=26,tdur=2.1).go()
