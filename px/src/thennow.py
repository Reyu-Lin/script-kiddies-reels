from play import *
from trojan_v import virus
SKU=['0011111100','0111111110','1111111111','1100110011','1100110011','1111001111','0111111110','0010110100']
def s():
    basement('#6a4aa0','#5a4032'); warm(1.0); basement2=box(20,2.0,-1,10,.1,16,mat('#dfe6ea',.9),0); warm(1.05,20); box(20,-.6,0,5,2.4,1.5,mat('#c9d2da',.5),.05); box(0,-.6,0,5,2.4,1.5,mat('#8a5a38',.5,bump=3),.05); grp()
    C,cf=c_crt(0,-.2,1.52,k=1.35); cf.r.show(False); grp(); D=[]
    for i,l in enumerate(SKU):
        for j,c in enumerate(l):
            if c=='1':
                with rig(-.72+j*.16,-1.02,3.95-i*.16) as d: box(0,0,0,.145,.03,.145,mat('#1a1420',.4),0)
                D.append((d,i,j))
    grp(); Vs=[]
    for x,c in((-1.3,'#e04d8a'),(1.3,'#35b56a')):
        with rig(x,-1.55,1.52) as v:
            with at(0,0,0,0,.62): f=virus(c=c)
        Vs.append((v,f)); grp()
    # now: laptop with a polite man in a tie: a virus in a suit
    box(20,-.3,1.52,3.2,1.9,.1,mat('#aab4be',.3,0,.4),.04); box(20,.6,1.6,3.2,.1,2.3,mat('#aab4be',.3,0,.4),.05); box(20,.54,1.7,3.0,.03,2.1,mat('#f4f7fa',.3,.8),.02); grp()
    with rig(20,-.9,1.62) as nv:
        with at(0,0,0,0,.95): nf=virus(c='#5a7a9a')
        [sph(e*.14,-.5,.13,.13,mat('#d8322a',.4),(1.2,.5,.8)) for e in(-1,1)]; sph(0,-.56,.13,.06,mat('#8a1a16',.4)); cyl(0,-.1,1.02,.42,.05,mat('#22262f',.5)); cyl(0,-.1,1.05,.28,.34,mat('#22262f',.5))
    return dict(cf=cf,D=D,V=Vs,nv=nv,nf=nf)
def old(v,c):
    c['cf'].r.show(False)
    for d,i,j in c['D']: d.set(.12*math.sin(v*9),0,.1*abs(math.sin(v*9)) + (-.14*(int(v*4.5)%2) if i>5 else 0))
    for k,(r,f) in enumerate(c['V']): r.set(.15*math.sin(v*9+k*3),0,hop(v+k*.2,3,.35),ry=14*math.sin(v*9)); f.set((0,0),'smile',.6 if int(v*6+k)%2 else .1)
def new(m='smile',talk=1.5):
    def g(v,c): c['cf'].r.show(False); c['nv'].set(0,0,.03*math.sin(v*4)); c['nf'].set((0,0),m,(.2+.4*(int(v*8)%2)) if .1<v<talk else 0,blinks(v))
    return g
O=((.8,-18,4.4),(0,0,3.05),6.4); N=((20.8,-18,4.2),(20,0,2.75),6.0)
def yr(y,sub): return lambda d,v,p:(txt(d,(W/2,48),y,ImageFont.truetype('/home/claude/px/Silkscreen.ttf',40),YE,ow=2),txt(d,(W/2,80),sub,V16,WH))
def nw(L,y='2026'): return lambda d,v,p:(yr(y,'COMPUTER VIRUS')(d,v,p),bubble(d,135,104,L,(139,168),u=(v-.1)/(sum(map(len,L))*.04)))
dance=lambda m,t:[(m.put(thud(70,.25,10),t+i*.333,1),m.put(tone([[262,330,392,523][i%4],[524,660,784,1046][i%4]],.16,10),t+i*.333,.25),m.put(tone([[392,523][i%2]],.1,16),t+.167+i*.333,.18)) for i in range(int(2.6/.333))]
B=[dict(d=3.0,cam=O,fn=old,draw=lambda d,v,p:(yr('1993','COMPUTER VIRUS')(d,v,p),tag(d,135,338,'YOU HAVE BEEN HACKED!!!','(NOTHING ELSE HAPPENS)',None,min(1,v/1.2))),sfx=dance),
 dict(d=2.4,cam=N,fn=new(),draw=nw(['DEAR CUSTOMER,','GOOD MORNING.']),sfx=lambda m,t:(ding(m,t),blip(m,t+.1,8,230,.4,3))),
 dict(d=2.6,cam=N,fn=new(),draw=nw(['WE HAVE YOUR PHOTOS.','ALL 14,000.']),sfx=lambda m,t:blip(m,t+.1,10,230,.4,4)),
 dict(d=2.5,cam=N,fn=new('smug'),draw=nw(['WE ACCEPT CARD','AND GIFT CARDS.']),sfx=lambda m,t:blip(m,t+.1,9,230,.4,5)),
 dict(d=2.0,cam=N,fn=new('smile'),draw=nw(['PLEASE RATE','OUR SERVICE.']),sfx=lambda m,t:(blip(m,t+.1,7,230,.4,6),ding(m,t+1.1))),
 dict(d=2.6,cam=O,fn=old,draw=lambda d,v,p:(yr('1993','I MISS YOU'))(d,v,p),sfx=dance)]
Play('thennow',[],{},s,B,('oficina3',30,.1),endy=330).go()
