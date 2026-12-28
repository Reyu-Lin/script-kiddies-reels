from play import *
# the modem needs the line; grandma needs the line. there is one line.
def s():
    for x,w in((0,'#c98a5a'),(20,'#3a4a7a')): box(x,2.02,-1,10,.1,16,mat(w,.9,bump=2),0); box(x,0,-1.1,10,12,1.1,mat('#6a4a38',.7,bump=3),0); warm(1.05,x)
    box(1.2,.8,0,1.6,1.2,1.9,mat('#8a5a38',.5,bump=3),.05); frame(-1.4,1.95,4.2,1.1,1.3,'#6fa87a'); grp()
    rm=mat('#e0364a',.35); box(1.25,.4,1.9,.95,.75,.38,rm,.12); cyl(1.25,.0,2.1,.26,.06,mat('#f7f3ea',.4),rot=(80,0,0)); grp()
    limb([(.52,-1.15,2.55),(.66,-1.2,2.9),(.56,-1.15,3.28)],.11,rm); sph(.44,-1.12,2.5,.2,rm); sph(.46,-1.12,3.32,.2,rm); tube([(.5,-1.1,2.35),(.75,-.9,1.5),(1.0,-.6,1.5),(1.1,-.1,2.0)],.04,mat('#8a1f2c',.5))
    grp(); box(20,-.3,0,4.6,1.7,1.4,mat('#5a3d2a',.5,bump=3),.05); grp(); Mo,mf,led=c_modem(20.9,-.4,1.4,k=1.0) if False else (None,None,None)
    r=c_modem(21.0,-.4,1.4,k=.8); C,cf=c_crt(18.9,-.1,1.42,k=.85)
    return dict(m=r,C=C,cf=cf)
G=((.8,-18,4.3),(0,0,2.95),6.4); M=((20.8,-18,4.3),(20,0,2.65),8.0)
def mo(m='smile',o=0,l=(0,0)):
    def g(v,c): r=c['m']; r[0].set(*(shake(v,.03) if o else (0,0,0))); r[1].set(l,m,(.2+.6*(int(v*9)%2)) if o else 0,blinks(v)); c['cf'].set((.7,-.2),'smile' if m=='smile' else 'fear',0,blinks(v,3))
    return g
mb=lambda L,y=64:(lambda d,v,p:bubble(d,170,y,L,(176,y+len(L)*14+60),u=(v-.1)/(sum(map(len,L))*.045)))
def scr(d): x=tt(d); return edge(np.sin(PI2*(1400+500*np.sign(np.sin(PI2*17*x)))*x)*.5+nz(d,900,3400)*.5,.03,.08)
ph=dict(R=(133,-6,92))
B=[dict(d=2.3,cam=M,fn=mo('smile',1),draw=mb(['SKREEEE...','ALMOST ONLINE!']),sfx=lambda m,t:m.put(scr(1.9),t+.1,.2)),
 dict(d=1.8,cam=G,fn=mo(),say=('gran',['HELLO, MARGE?']),pose={'gran':dict(mood='smile',look=(0,.1),**ph)},y=62),
 dict(d=2.0,cam=M,fn=mo('mad'),cap=('CONNECTION LOST',),draw=lambda d,v,p:0,sfx=lambda m,t:m.put(edge(tone([400,300],.8,1)),t+.1,.4)),
 dict(d=2.0,cam=M,fn=mo('mad',1),draw=mb(['SKREEEE!!!','AGAIN!']),sfx=lambda m,t:m.put(scr(1.7),t+.1,.25)),
 dict(d=2.2,cam=G,fn=mo(),say=('gran',['MARGE, ARE YOU','SCREAMING?']),pose={'gran':dict(mood='fear',look=(.4,.2),**ph)},y=58,sfx=lambda m,t:m.put(scr(2.0),t+.1,.1)),
 dict(d=2.0,cam=M,fn=mo('mad',1),draw=mb(['SKREE! SKREEE!']),sfx=lambda m,t:m.put(scr(1.7),t+.1,.25)),
 dict(d=2.4,cam=G,fn=mo(),say=('gran',['OH. SHE GOT A','NEW DENTIST.']),pose={'gran':dict(mood='sad',look=(0,.1),**ph)},y=58),
 dict(d=2.6,cam=M,fn=mo('sad',0,(0,-.7)),cap=('CALL LENGTH: 3 HOURS','DOWNLOADED: 0%'),sfx=lambda m,t:m.put(tone([220,185],1.0,2),t+.3,.35))]
Play('modemvsphone',['1 PHONE LINE','2 USERS'],{'gran':(GRAN,-.25,-.6,0,0,1.05)},s,B,('sotano4',20,.12),hl=(1,),ty=26,tdur=2.25).go()
