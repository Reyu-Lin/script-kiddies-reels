import sys; sys.path.insert(0,'/home/claude/look')
from faces import *; import est; est.OY=0
FPS,T=12,10; N=FPS*T
# what each material lets through, as in a real baggage scanner
OR=np.array([.98,.60,.16]); GR=np.array([.42,.74,.30]); BL=np.array([.16,.34,.74])
S=2
class Lay:                       # optical density, layers simply add up
    def __init__(s,w,h): s.w,s.h=w,h; s.D=np.zeros((h,w,3),'f4')
    def add(s,draw,mat,k,edge=.55,r=9):
        im=Image.new('L',(s.w*S,s.h*S)); draw(ImageDraw.Draw(im)); m=np.asarray(im.resize((s.w,s.h),Image.LANCZOS)).astype('f4')/255
        rim=np.clip(m-cv2.GaussianBlur(m,(0,0),r),0,1)*2; s.D+=(m*k+rim*k*edge*2)[...,None]*(-np.log(np.asarray(mat))).astype('f4')
def q(*a): return [v*S for v in a]
def P_(p): return [(x*S,y*S) for x,y in p]
def poly(p): return lambda d:d.polygon(P_(p),fill=255)
def rr(x,y,w,h,r): return lambda d:d.rounded_rectangle(q(x-w/2,y-h/2,x+w/2,y+h/2),r*S,fill=255)
def frame_(x,y,w,h,r,t): 
    def f(d): d.rounded_rectangle(q(x-w/2,y-h/2,x+w/2,y+h/2),r*S,outline=255,width=int(t*S))
    return f
def el(x,y,a,b): return lambda d:d.ellipse(q(x-a,y-b,x+a,y+b),fill=255)
def ri(x,y,a,t): return lambda d:d.ellipse(q(x-a,y-a,x+a,y+a),outline=255,width=int(t*S))
def ln(p,t): 
    def f(d): d.line(P_(p),fill=255,width=int(t*S),joint='curve'); [d.ellipse(q(x-t/2,y-t/2,x+t/2,y+t/2),fill=255) for x,y in(p[0],p[-1])]
    return f
BW,BH=520,640; cx,cy=BW/2,BH/2+20
def cloth(L,seed,n=5):
    r=np.random.default_rng(seed)
    for i in range(n): 
        x,y=r.uniform(120,400),r.uniform(170,540); L.add(poly(spl([(x+r.uniform(70,120)*np.cos(a),y+r.uniform(45,90)*np.sin(a)) for a in np.linspace(0,6.28,8)[:-1]],True)),OR,.16,.5,5)
def suitcase(L): L.add(rr(cx,cy,440,540,44),OR,.20,.7); L.add(frame_(cx,cy,440,540,44,9),GR,.55); L.add(frame_(cx,58,150,70,22,12),BL,.7); [L.add(el(x,BH-26,20,16),BL,.9) for x in(96,BW-96)]; [L.add(ln([(x,70),(x,560)],5),BL,.35) for x in(190,330)]
def duffel(L): L.add(poly(spl([(50,250),(120,170),(260,150),(400,170),(470,250),(486,420),(440,560),(260,588),(80,560),(34,420)],True)),OR,.24,.7); L.add(ln(spl([(110,200),(260,176),(410,200)],False),8),GR,.8); L.add(ln(spl([(130,190),(170,60),(260,34),(350,60),(390,190)],False),15),OR,.7)
def pack(L): L.add(poly(spl([(80,600),(60,360),(96,170),(180,96),(260,82),(340,96),(424,170),(460,360),(440,600),(260,618)],True)),OR,.24,.7); L.add(ln(spl([(210,92),(220,34),(300,34),(310,92)],False),12),OR,.8); L.add(ln(spl([(110,300),(120,180),(260,120),(400,180),(410,300)],False),6),BL,.6); L.add(rr(cx,520,280,120,24),OR,.18,.7)
def disk(L,x,y,k=1.):       # the stolen hard drive: case, platter, spindle, arm
    L.add(rr(x,y,128*k,178*k,8),BL,.55); L.add(ri(x,y-22*k,56*k,6),BL,1.1); L.add(el(x,y-22*k,52*k,52*k),BL,.35); L.add(el(x,y-22*k,15*k,15*k),BL,1.6); L.add(poly([(x+44*k,y+66*k),(x+30*k,y+72*k),(x-14*k,y-6*k),(x-6*k,y-12*k)]),BL,1.6); L.add(el(x+38*k,y+60*k,15*k,15*k),BL,1.4); [L.add(el(x+a*54*k,y+b*79*k,5,5),BL,1.6,0) for a in(-1,1) for b in(-1,1)]
def tag(L,x,y,a):
    from PIL import ImageFont
    im=Image.new('L',(L.w*S,L.h*S)); d=ImageDraw.Draw(im); f=ImageFont.truetype(FONT,42*S)
    for k,l in enumerate(('SCRIPT','KIDDIES')): d.text((x*S,(y-21+k*42)*S),l,font=f,fill=255,anchor='mm')
    im=im.rotate(a,center=(x*S,y*S),resample=Image.BICUBIC); m=np.asarray(im.resize((L.w,L.h),Image.LANCZOS)).astype('f4')/255; L.D+=(m*1.7)[...,None]*(-np.log(BL)).astype('f4'); L.add(poly([(x+u*np.cos(np.radians(-a))-v*np.sin(np.radians(-a)),y+u*np.sin(np.radians(-a))+v*np.cos(np.radians(-a))) for u,v in((-92,-50),(92,-50),(92,50),(-92,50))]),BL,.35)
import subprocess
FONT=[x for x in subprocess.run("fc-list : file | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.split() if x.endswith('Bold.ttf')][0]
def num_(L,n,x,y):
    from PIL import ImageFont
    im=Image.new('L',(L.w*S,L.h*S)); ImageDraw.Draw(im).text((x*S,y*S),str(n),font=ImageFont.truetype(FONT,84*S),fill=255,anchor='mm'); m=np.asarray(im.resize((L.w,L.h),Image.LANCZOS)).astype('f4')/255
    L.add(rr(x,y,70,86,10),BL,.22); L.D+=(m*1.9)[...,None]*(-np.log(BL)).astype('f4')
def bag1():                 # trap: a portable CD player, round disc in a square case
    L=Lay(BW,BH); suitcase(L); cloth(L,3); L.add(rr(200,290,190,196,26),GR,.6); L.add(el(200,284,80,80),GR,.35); L.add(ri(200,284,80,4),BL,.7); L.add(ri(200,284,18,7),BL,.9); [L.add(rr(136+k*32,372,22,9,3),BL,1.) for k in range(5)]
    L.add(ln(spl([(290,330),(350,380),(300,450),(210,440),(180,500)],False),4),BL,.8); [L.add(el(x,y,17,17),BL,.8) for x,y in((180,508),(236,520))]; L.add(rr(368,250,62,150,12),OR,.7); L.add(rr(368,160,34,26,4),GR,.9); [L.add(poly([(320+k,440),(332+k,440),(332+k,560),(320+k,560)]),OR,.5) for k in(0,26,52)]; num_(L,1,120,130); return L.D
def bag2(t):                # the bear
    L=Lay(BW,BH); duffel(L); cloth(L,8,3); x,y=258,400
    L.add(el(x,y,100,122),OR,.62); L.add(el(x,y-160,78,70),OR,.62); [L.add(el(x+s*62,y-214,28,28),OR,.55) for s in(-1,1)]; [L.add(poly(spl([(x+s*80,y-70),(x+s*150,y-30),(x+s*156,y+14),(x+s*120,y+20),(x+s*84,y-10)],True)),OR,.55) for s in(-1,1)]; [L.add(el(x+s*78,y+128,46,40),OR,.55) for s in(-1,1)]
    [L.add(el(x+s*28,y-170,8,8),BL,1.5) for s in(-1,1)]; L.add(el(x,y-146,12,9),BL,.8); L.add(rr(x,y+6,104,128,14),GR,.9); L.add(ri(x,y-10,40,5),BL,1.1); L.add(el(x,y-10,36,36),BL,.35); L.add(el(x,y-10,13,13),BL,1.3); [L.add(rr(x+k*30,y+52,22,20,3),BL,1.2) for k in(-1,1)]; num_(L,2,402,300); return L.D
def bag3():                 # laptop, charger, name plate
    L=Lay(BW,BH); pack(L); cloth(L,5,3); L.add(rr(256,330,300,210,12),GR,.5); L.add(frame_(256,330,300,210,12,6),BL,.6); [L.add(rr(140+i*25.5,270+j*24,19,17,3),GR,.5,.3) for i in range(10) for j in range(4)]; L.add(rr(256,398,86,44,5),GR,.5); L.add(rr(336,300,70,84,4),BL,.45); L.add(rr(182,300,56,60,4),BL,.6)
    disk(L,168,440,.78); L.add(rr(392,214,58,40,8),BL,.9); L.add(ln(spl([(366,214),(300,190),(230,216),(180,190),(150,220)],False),5),BL,.8); L.add(poly(spl([(100,380),(190,350),(250,420),(236,520),(140,540),(90,470)],True)),OR,.3); tag(L,340,512,-5); num_(L,3,258,146); return L.D
def bag4(t):                # the cat, asleep, bones and all
    L=Lay(BW,BH); L.add(rr(cx,350,430,470,30),OR,.12,.8); L.add(frame_(cx,350,430,470,30,10),GR,.6); [L.add(ln([(70+i*42,150),(70+i*42,210)],6),GR,.6) for i in range(10)]; L.add(ln(spl([(180,118),(200,64),(320,64),(340,118)],False),16),GR,.7)
    b=1+.018*np.sin(2*np.pi*t*4); X,Y=262,400; body=[(X+u*b,Y+v*b) for u,v in((-150,60),(-160,-20),(-110,-110),(0,-140),(110,-110),(156,-10),(140,90),(40,130),(-80,124))]; L.add(poly(spl(body,True)),OR,.55)
    sp=spl([(X-54,Y+34),(X-96,Y-40),(X-40,Y-108),(X+50,Y-104),(X+112,Y-34),(X+104,Y+50)],False); s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(sp),axis=0).T))]; sp=np.array(sp)
    for u in np.arange(0,s[-1],15): L.add(el(np.interp(u,s,sp[:,0]),np.interp(u,s,sp[:,1]),6,6),GR,1.3,.2)
    for k in range(9):
        u=s[-1]*(.26+k*.052); p=np.array([np.interp(u,s,sp[:,0]),np.interp(u,s,sp[:,1])]); c=np.array([X+6,Y+20]); d_=(c-p)*.62*b; n_=np.array([-d_[1],d_[0]])*.16; L.add(ln(spl([tuple(p),tuple(p+d_*.5+n_),tuple(p+d_)],False),4.5),GR,1.1,.2)
    hx,hy=X-62,Y+70; L.add(poly(spl([(hx-62,hy-6),(hx-50,hy-50),(hx,hy-60),(hx+48,hy-46),(hx+58,hy),(hx+30,hy+42),(hx-30,hy+44)],True)),OR,.5); f=6*(max(0,np.sin(2*np.pi*t*3))**12)
    L.add(poly([(hx-54,hy-34),(hx-50-f,hy-92),(hx-14,hy-56)]),OR,.6); L.add(poly([(hx+16,hy-56),(hx+48+f,hy-92),(hx+52,hy-32)]),OR,.6); L.add(poly(spl([(hx-42,hy-4),(hx-34,hy-38),(hx,hy-46),(hx+34,hy-38),(hx+42,hy-4),(hx+20,hy+30),(hx-20,hy+30)],True)),GR,.6); [L.add(el(hx+s_*20,hy-8,12,13),GR,1.) for s_ in(-1,1)]; [L.add(poly([(hx+s_*13-4,hy+26),(hx+s_*13+4,hy+26),(hx+s_*13,hy+42)]),GR,1.4) for s_ in(-1,1)]
    w=np.sin(2*np.pi*t*2)*16; tl=np.array(spl([(X+104,Y+50),(X+90,Y+112),(X+10,Y+146),(X-80,Y+140+w*.3),(X-140,Y+112+w)],False)); s=np.r_[0,np.cumsum(np.hypot(*np.diff(tl,axis=0).T))]
    for i,u in enumerate(np.arange(0,s[-1],14)): L.add(el(np.interp(u,s,tl[:,0]),np.interp(u,s,tl[:,1]),5.4-i*.13,5.4-i*.13),GR,1.3,.2)
    L.add(ln([tuple(z) for z in tl[::4]],22),OR,.3); num_(L,4,424,254); return L.D
D1,D2,D3=bag1(),bag2(0),bag3()
PO=[(276,690,-3),(802,714,4),(272,1346,3),(790,1370,-4)]
nx=noise(W,H,(1,70),4)[:H,:W]; ST=feed(['The stolen hard drive','is in one of these bags.'],1000,250,4.1,96,96,24,51)
def frame(n):
    n=(n+14)%N; t=n/N; e=lambda z:1-(1-np.clip(z,0,1))**3; A=np.zeros((H,W,3),'f4'); s4=bag4(t)
    for i,(D,(x,y,a)) in enumerate(zip((D1,D2,D3,s4),PO)):
        o=(1-e((t-.0-.018*i)/.09))*1500-np.clip((t-.93-.008*i)/.05,0,1)**2*1900; M=cv2.getRotationMatrix2D((BW/2,BH/2),a,1.02); M[:,2]+=(x-BW/2,y-BH/2+o); A+=cv2.warpAffine(D,M,(W,H),flags=cv2.INTER_LINEAR)
    k=int(t*N)%2; belt=(((np.arange(H)+t*3600)%180)<5).astype('f4'); belt=cv2.GaussianBlur(belt[:,None],(1,0) if 0 else (1,5),1); A+=(belt.reshape(H,1)*.035+(np.roll(nx,n*37,0)-.5)*.035)[...,None]
    im=250*np.exp(-A*1.05)*np.array([.985,1.,.99]); g=np.random.default_rng(n).normal(0,1,(H//2,W//2)).astype('f4'); im+=cv2.resize(g,(W,H))[...,None]*3.4*(1.25-im.mean(-1,keepdims=True)/250); im=im.astype('f4')
    im[:, ::4]*=.985
    place(im,ST,540,214,-1.2,10,.4)
    return im.clip(0,255).astype('u1')
def sound(m,P):
    w=P.nz(T,60,420); m.put(w,0,.11); m.put(P.tone([98,196,294],T,.02),0,.03)
    q=lambda b:(b-14/FPS)%T
    for i in range(4): p=(-.4,.4,-.4,.4)[i]; m.put(P.edge(P.nz(.12,120,1400),.004,.09),q(.55+i*.2),.20,p); m.put(P.tone([84,126],.18,16),q(.55+i*.2),.17)
    for b in np.arange(1.6,9.2,1.9): m.put(P.tone([1240],.09,14),q(b),.04)
    m.put(P.edge(P.nz(.8,200,1800),.3,.4),q(9.25),.14)
