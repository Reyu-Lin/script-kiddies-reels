from play import *
from trojan_v import virus
# family photo of every kind of virus, each does its thing
def s():
    basement('#6a4a8a','#5a4032'); warm(1.1); V=[]
    box(0,1.0,0,6,1.2,1.5,mat('#8a5a38',.5,bump=3),.05); grp()
    for i,(x,y,z,c) in enumerate(((-1.35,.6,1.5,'#4dc46a'),(0,.6,1.5,'#e04d8a'),(1.35,.6,1.5,'#4d8ae0'),(-1.35,-1.2,0,'#e0b030'),(0,-1.2,0,'#e0364a'),(1.35,-1.2,0,'#b04de0'))):
        with rig(x,y,z) as r:
            with at(k=.74): f=virus(c=c)
        V.append((r,f)); grp()
    with rig(0,.1,0) as horse: pass
    CP=[]
    for i in range(6):
        with rig(-1.35,-.5,1.5) as r:
            with at(k=.36): g=virus(c='#4dc46a')
        CP.append((r,g)); grp()
    with rig(.62,-.35,1.5) as lock: box(0,0,0,.8,.25,.62,mat('#ffcf3a',.3,0,.5),.08); tube([(-.25,0,.6),(-.25,0,.95),(0,0,1.1),(.25,0,.95),(.25,0,.6)],.07,mat('#c9ced4',.3,0,.6)); cyl(0,-.14,.32,.09,.04,'#17130f',rot=(90,0,0))
    with rig(1.35,-.32,2.18) as eye: tube([(-.42,0,0),(-.42,0,-.35)],.05,mat('#22262f')); [tube([(e*.22+.17*math.cos(a),-.02,.05+.17*math.sin(a)) for a in[k*.4 for k in range(16)]],.05,mat('#22262f'),cyclic=True) for e in(-1,1)]
    with rig(-1.35,-1.9,.75) as sign: box(0,0,0,1.2,.08,.7,mat('#f7f3ea',.5),.04); cyl(0,.02,-.75,.04,.8,mat('#8a5a38',.5))
    return dict(V=V,CP=CP,lock=lock,eye=eye,sign=sign)
A=((.9,-19,5.4),(0,0,1.95),7.2)
N=[0,1,2,3,4]
def cl(i,m='smug',ex=''):
    def g(v,c):
        for j,(r,f) in enumerate(c['V']): r.set(0,0,hop(v+j*.13,2,.05)+(.0 if j!=i else .12*abs(math.sin(v*7))),k=1.0 if j!=i else 1.12); f.set((0,0),m if j==i else 'smile',(.2+.4*(int(v*8)%2)) if j==i and v<1.4 else 0,blinks(v,j),1)
        for j,(r,g_) in enumerate(c['CP']): r.show('copy' in ex and v>.4+j*.18); r.set(-.62+(j%6)*.4,-.25-.12*(j%2),0,k=boing(v-.4-j*.18,.2) if v>.4+j*.18 else .1); g_.set((0,0),'smug',0,blinks(v,j))
        c['lock'].show('lock' in ex); c['eye'].show('eye' in ex); c['sign'].show('sign' in ex)
        if 'none' in ex: c['V'][4][1].set((0,.3),'smile',0,blinks(v))
    return g
def CAM(i): x=(-1.35,0,1.35)[i%3]*.75; z=3.0 if i<3 else 1.4; return ((x+.5,-18,z+1.4),(x,0,z-.35),4.8)
def bt(i,L,ex='',d=2.2,m='smug',c=None,sf=None,say_=None): return dict(**(dict(draw=lambda d,v,p:bubble(d,135,192,say_,(135,222),u=(v-.4)/.7)) if say_ else {}),d=d,cam=c or CAM(i),fn=cl(i,m,ex),cap=L,cy=40,sfx=lambda m_,t:(popsfx(m_,t,300+60*i),blip(m_,t+.2,5,[330,170,260,420,130,300][i],.35,i+3),sf and sf(m_,t)))
B=[dict(d=2.3,cam=A,fn=cl(9),sfx=lambda m,t:[popsfx(m,t+i*.15,320+70*i,.25) for i in range(6)]),
 bt(0,('WORM','COPIES HIMSELF'),'copy',sf=lambda m,t:[popsfx(m,t+.4+j*.18,500+60*j,.25) for j in range(6)]),
 bt(1,('RANSOMWARE','LOCKS YOUR STUFF'),'lock',m='mad',sf=lambda m,t:m.put(click(),t+.3,1.5)),
 bt(2,('SPYWARE','WATCHES YOU'),'eye'),
 bt(3,('ADWARE','NEVER SHUTS UP'),'',say_=['HOT DEALS! HOT DEALS!'],m='smile'),
 bt(4,('KEYLOGGER','READS WHAT YOU TYPE'),'',say_=['"DEAR DIARY..."'],m='smug'),
 bt(5,('YOUR COUSIN','CLICKED ALL OF THEM'),'',d=2.0,m='fear',sf=lambda m,t:sting(m,t+.1)),
 dict(d=2.4,cam=A,fn=cl(9),cap=('THANKS, COUSIN.',),cy=40,sfx=lambda m,t:[popsfx(m,t+i*.1,320+70*i,.25) for i in range(6)])]
Play('everyvirus',['MEET THE','WHOLE FAMILY'],{},s,B,('neon2',30,.16),hl=(1,),ty=26,tdur=2.25).go()
