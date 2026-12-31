from est import *
S=3; CW,CH=360,420
def spl(p,closed=True,n=16):
    p=np.array(p,'f4'); q=np.vstack([p[-1:],p,p[:2]]) if closed else np.vstack([p[:1],p,p[-1:]]); o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: o.append(q[-2])
    return np.array(o)
class C:
    def __init__(s,seed,bg=214): s.i=Image.new('L',(CW*S,CH*S),bg); s.d=ImageDraw.Draw(s.i); s.r=np.random.default_rng(seed)
    def f(s,p,v,closed=True): s.d.polygon([(x*S,y*S) for x,y in (spl(p) if closed else p)],fill=v)
    def l(s,p,w=3,v=28,t0=.35,t1=.35):
        "ink stroke, thin at the ends"
        q=spl(p,False); n=len(q)
        for k,(x,y) in enumerate(q):
            u=k/max(1,n-1); e=w*S/2*min(1,t0+u*5,t1+(1-u)*5)*(1+.1*np.sin(k*.7)); s.d.ellipse((x*S-e,y*S-e,x*S+e,y*S+e),fill=int(v))
    def sh(s,p,v,b=10):
        "soft shade"
        m=Image.new('L',s.i.size); ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in spl(p)],fill=255); m=m.filter(ImageFilter.GaussianBlur(b*S)); s.i.paste(Image.new('L',s.i.size,v),(0,0),m); s.d=ImageDraw.Draw(s.i)
    def hair(s,pts,n,L,w,v=30,j=6):
        "many strokes along vectors (x,y,dx,dy)"
        for k in range(n): x,y,dx,dy=pts[s.r.integers(len(pts))]; x+=s.r.normal(0,j); y+=s.r.normal(0,j); q=s.r.uniform(.7,1.3)*L; s.l([(x,y),(x+dx*q*.5+s.r.normal(0,2),y+dy*q*.5),(x+dx*q,y+dy*q+s.r.normal(0,2))],w,int(np.clip(v+s.r.normal(0,14),0,255)),.2,.1)
def chart(c):
    for y,t in((62,'6'),(202,'5'),(342,'4')):
        c.d.line((0,y*S,CW*S,y*S),fill=60,width=9); c.d.text((8*S,(y-52)*S),t,font=ImageFont.truetype('/root/.fonts/IBMPlexMono-Bold.ttf',46*S),fill=40)
    for y in(97,132,167,237,272,307,377): c.d.line((0,y*S,26*S,y*S),fill=120,width=4)
def person(seed,dy=0,jaw=1.,w=1.,skin=232,cloth=60,age=0,female=False,brow=0,eye=1.,nose=1.,mouth=0,cx=186):
    c=C(seed); chart(c); X=lambda x:cx+x*w; Y=lambda y:y+dy; P=lambda l:[(X(x),Y(y)) for x,y in l]
    c.sh(P([(-70,60),(40,30),(95,110),(80,230),(-40,240)]),165,16)
    c.f(P([(-40,205),(40,205),(46,268),(150,300),(178,470),(-178,470),(-150,300),(-46,268)]),cloth); c.f(P([(-34,190),(36,190),(38,262),(0,284),(-38,262)]),skin-46)
    J=jaw; H=[(0,38),(50,50),(74,100),(72,150),(60*J+4,196),(30*J,228),(0,236),(-31*J,227),(-61*J-3,194),(-73,150),(-75,100),(-49,50)]
    for sgn in(-1,1): c.f(P([(sgn*70,128),(sgn*88,122),(sgn*90,146),(sgn*80,170),(sgn*69,164)]),skin-14); c.l(P([(sgn*76,132),(sgn*84,136),(sgn*80,156)]),2.4)
    c.f(P(H),skin); c.sh(P([(34,80),(72,100),(70,160),(40*J,222),(28,190),(44,150)]),skin-62,8); c.sh(P([(-20,206),(24,206),(20,230),(-18,230)]),skin-40,6)
    c.l(P(H[2:11]),3.4)
    for sgn in(-1,1):
        x=sgn*30; e=eye; c.sh(P([(x-20,116),(x+20,116),(x+18,138),(x-18,138)]),skin-44,5)
        c.f(P([(x-16,132),(x-4,125*1+1.5*(1-e)),(x+15,131),(x+2,140)]),246); c.d.ellipse([v*S for v in(X(x-1)-6.5*1,Y(131)-6.5,X(x-1)+6.5,Y(131)+6.5)],fill=22)
        c.l(P([(x-19,133),(x-4,124),(x+17,131)]),3.8); c.l(P([(x-12,140),(x+3,143),(x+14,137)]),1.7,90); c.l(P([(x-14,120),(x+2,116),(x+16,121)]),1.8,96)
        b=brow*sgn; c.l(P([(x-20*sgn,110+brow),(x,104),(x+20*sgn,110-brow)]),3 if female else 6.5,44)
        c.l(P([(x-14,148),(x,153),(x+13,149)]),1.8+age,120-20*age)
    c.l(P([(8,128),(13*nose,158),(17*nose,170),(6,178),(-8,176)]),2.8); c.l(P([(-15*nose,165),(-17*nose,173),(-9,177)]),2.4); c.l(P([(-21,176),(-32,196)]),1.8+age,110-14*age); c.l(P([(24,175),(35,196)]),1.8+age,100-14*age)
    c.l(P([(-24,202-mouth),(-8,200),(8,200),(25,202-mouth*.4)]),3.6); c.sh(P([(-14,206),(14,206),(9,212),(-9,212)]),skin-50,3)
    if age: [c.l(P([(-36+k*4,72+k*11),(0,69+k*11),(37-k*4,73+k*11)]),1.8,130) for k in range(int(age*2))]
    return c,P,X,Y
def A():
    c,P,X,Y=person(1,188,1.12,1.08,226,46,.6,brow=2,nose=1.2)      # short, moustache
    c.hair([(X(-68),Y(112),-.1,1),(X(68),Y(112),.1,1)],60,26,2.2,40,5); c.f(P([(-82,112),(-92,82),(-70,40),(0,22),(72,40),(90,82),(82,112),(60,72),(0,62),(-60,72)]),34); c.f(P([(-96,88),(0,58),(98,88),(80,104),(0,82),(-80,104)]),20)
    c.hair([(X(-2),Y(187),-1,.32),(X(2),Y(187),1,.32),(X(-10),Y(190),-1,.5),(X(10),Y(190),1,.5)],130,36,2.8,30,3); return c
def B():
    c,P,X,Y=person(2,-8,.92,.92,222,120,.2,brow=-5,eye=.4,mouth=3)      # tall, moustache, slick
    c.f(P([(-78,112),(-82,60),(-46,22),(20,16),(70,40),(82,112),(66,72),(30,52),(-20,56),(-62,74)]),30); [c.l(P([(-50+k*16,34),(-30+k*16,26),(4+k*14,44)]),1.8,150) for k in range(6)]
    c.l(P([(-2,190),(-24,189),(-50,196),(-62,182)]),7,24,1,.05); c.l(P([(2,190),(24,189),(50,196),(62,182)]),7,24,1,.05)
    c.f(P([(-18,268),(18,268),(26,470),(-26,470)]),232); c.f([(X(x),Y(y)) for x,y in((-8,282),(8,282),(13,400),(0,416),(-13,400))],36,False); return c
def Cc():
    c,P,X,Y=person(3,186,.86,.94,236,150,1.4,True,brow=-2,nose=.9,mouth=-3)      # grandma, short
    c.f(P([(-86,130),(-92,80),(-60,34),(0,22),(60,34),(92,80),(86,130),(66,84),(20,66),(-24,66),(-66,84)]),222); c.f(P([(-32,22),(-34,-8),(0,-24),(34,-8),(32,22),(0,30)]),226); c.l(P([(-32,18),(-36,-8),(0,-25),(36,-8),(32,18)]),2.6)
    c.hair([(X(a),Y(74-abs(a)*-.1),a/90,-.8) for a in range(-70,71,10)],90,36,1.7,120,5); c.l(P([(-86,130),(-92,80),(-60,34),(0,22),(60,34),(92,80),(86,130)]),2.8)
    for s in(-1,1): t=np.linspace(0,6.28,22); c.l([(X(s*31+25*np.cos(k)),Y(132+21*np.sin(k))) for k in t],3.4,24,1,1)
    c.l(P([(-7,128),(0,124),(7,128)]),3.2); [c.d.ellipse([v*S for v in(X(k)-7,Y(276+18*(1-(k/64)**2))-7,X(k)+7,Y(276+18*(1-(k/64)**2))+7)],fill=244,outline=60,width=4) for k in range(-60,61,15)]; return c
def D():
    c,P,X,Y=person(4,2,.9,.95,234,30,0,brow=4,eye=.7,mouth=-2)      # tall, clean, hood
    c.f(P([(-118,300),(-112,120),(-84,30),(0,-14),(86,30),(114,120),(120,300),(64,268),(80,190),(78,110),(52,56),(0,42),(-52,56),(-78,110),(-80,190),(-64,268)]),42); c.l(P([(-64,268),(-81,190),(-79,110),(-52,55),(0,41),(52,55),(79,110),(81,190),(64,268)]),4,14,1,1); c.hair([(X(a),Y(52),.35,1) for a in range(-44,30,8)],70,34,2.4,34,4); [c.l(P([(s*30,262),(s*34,320),(s*30,370)]),4,210) for s in(-1,1)]; return c
def Ee():
    c,P,X,Y=person(5,-4,1.05,1.0,190,92,.3,brow=0,nose=1.15)      # tall, big beard
    t=[(X(70*np.sin(a)),Y(168+62*np.cos(a)),np.sin(a)*.5,1) for a in np.linspace(-1.5,1.5,26)]; c.f(P([(-76,140),(-60,178),(-26,184),(0,181),(26,184),(60,178),(76,140),(74,206),(44,256),(0,274),(-44,256),(-74,206)]),42); c.f(P([(-24,198),(0,195),(24,198),(0,208)]),150); c.l(P([(-24,200),(0,201),(24,200)]),3,20); c.hair(t,170,30,2.2,36,5)
    c.hair([(X(80*np.sin(a)),Y(92-66*np.cos(a)),np.sin(a),-np.cos(a)) for a in np.linspace(-1.5,1.5,24)],420,24,4,34,9); return c
def cat():
    c=C(9); chart(c); c.sh([(110,330),(270,330),(290,420),(90,420)],150,14)
    c.f([(118,420),(112,372),(186,352),(262,372),(256,420)],168)
    for s in(-1,1): c.f([(186+s*x,y) for x,y in((22,300),(72,232),(84,318))],160,False); c.f([(186+s*x,y) for x,y in((40,296),(66,254),(72,308))],96,False)
    c.f([(186,284),(244,294),(272,336),(252,384),(186,404),(120,384),(100,336),(128,294)],178); [c.l([(186+k*15,287),(186+k*12,304),(186+k*9,318)],6,84) for k in(-1,0,1)]; [c.l([(186+s*82,y),(186+s*64,y+4),(186+s*50,y+3)],5,90) for s in(-1,1) for y in(334,350)]
    c.f([(186,356),(214,366),(208,390),(186,396),(164,390),(158,366)],236)
    for s in(-1,1): c.f([(186+s*x,y) for x,y in((14,344),(30,326),(50,332),(40,350))],240); c.d.ellipse([v*S for v in(186+s*33-5,328,186+s*33+5,349)],fill=14); c.l([(186+s*x,y) for x,y in((12,345),(30,324),(53,332))],4); [c.l([(186+s*26,374+k*5),(186+s*78,364+k*12),(186+s*120,362+k*17)],2.2,20) for k in range(3)]
    c.f([(177,360),(195,360),(186,370)],34,False); c.l([(170,380),(180,384),(186,374),(192,384),(202,380)],3); return c
def card(c,seed,prnt,w=310,h=440):
    "mugshot with a box for the thumb"
    im=c.i.resize((CW,CH),Image.LANCZOS).convert('RGB'); ph=xerox(im,w-28,int((w-28)*CH/CW),seed,1.25); P=Image.new('RGB',(w+24,h+24),(238,234,222)); P.paste(ph,(26,26)); d=ImageDraw.Draw(P); y0=26+ph.height+12; d.rectangle((w-88,y0,w-4,h+2),outline=(60,58,62),width=3)
    if prnt:
        r=np.random.default_rng(seed); X0,Y0=w-46,(y0+h+2)/2
        for k in range(1,7): d.ellipse((X0-k*4.1,Y0-k*4.6+k*.8,X0+k*4.1,Y0+k*4.6+k*.8),outline=(48,44,58),width=2)
        for _ in range(26): a,b=r.uniform(0,6.28),r.uniform(3,25); d.ellipse((X0+b*np.cos(a)-2,Y0+b*np.sin(a)-2,X0+b*np.cos(a)+2,Y0+b*np.sin(a)+2),fill=(238,234,222))
    P=P.convert('RGBA'); P.putalpha(rough(w,h,4,seed)); return P
if __name__=='__main__':
    o=Image.new('RGB',(6*340,470),(150,110,70))
    for i,(f,p) in enumerate(((A,1),(B,0),(Cc,0),(D,1),(Ee,1),(cat,0))): k=card(f(),i+3,p); o.paste(k,(i*340,2),k)
    o.save('faces.png')
