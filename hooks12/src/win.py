import sys; sys.path.insert(0,'/home/claude/look')
from faces import *; import est; est.OY=0
FPS,T=12,9; N=FPS*T; INK=np.array([27,26,33],'f4'); PAP=np.array([233,224,203],'f4')
r=np.random.default_rng(12); K=2
WX=[205,540,875]; WY=[640,962,1284]; WW,WH=250,252
def seq(seed,lo=2,hi=7):
    q=np.random.default_rng(seed); o=[]
    while len(o)<N: v=q.choice([.36,.48,.62,.78,.92]); o+= [v]*int(q.integers(lo,hi))
    return o[:N]
SHOW=seq(3); HACK=seq(41); HACK=SHOW[:9]+HACK[9:-4]+SHOW[-4:]; ODD=(2,1)          # column, row of the window on its own rhythm
base=Image.new('L',(W*K,H*K),255); d=ImageDraw.Draw(base)     # 255 paper, 0 ink
def poly(p,f,sp=True): d.polygon([(x*K,y*K) for x,y in (spl(p) if sp else p)],fill=f)
def cut(x0,y0,x1,y1,w,f=255):
    "a gouge: fat in the middle, pointed at both ends"
    a=np.array([x0,y0],'f4'); b=np.array([x1,y1],'f4'); n=np.array([-(b-a)[1],(b-a)[0]])/max(1,np.hypot(*(b-a))); m=(a+b)/2+n*r.normal(0,1.5); d.polygon([tuple(v*K) for v in(a,m+n*w/2,b,m-n*w/2)],fill=f)
# sky: carved in long strokes, darker near the roof
poly([(0,0),(W,0),(W,H),(0,H)],0,False)
for y in range(8,560,15):
    x=-r.uniform(0,90)
    while x<W: l=r.uniform(60,210); cut(x,y+r.normal(0,2),x+l,y+r.normal(0,2),r.uniform(1.5,3.4+y/130)); x+=l+r.uniform(8,34)
# moon
d.ellipse([v*K for v in(842,118,972,248)],fill=255); [cut(872+18*i,150+9*i,905+17*i,146+9*i,4,0) for i in range(4)]
# building
B=[(38,478),(1042,462),(1052,1530),(28,1530)]; poly([(x+dx,y+dy) for (x,y),(dx,dy) in zip(B,((-9,-9),(9,-9),(9,0),(-9,0)))],255,False); poly(B,0,False)
for y in range(494,1520,22):
    for x in range(44+(y//22%2)*26,1030,52):
        if not any(abs(x+22-a)<WW/2+24 and abs(y-b)<WH/2+34 for a in WX for b in WY) and r.random()<.62: cut(x+r.normal(0,2),y+r.normal(0,1.5),x+40+r.normal(0,3),y+r.normal(0,1.5),r.uniform(1.6,3.4))
for x,h in((150,96),(420,84),(700,104)): [cut(x+s*a,478-h+b,x+s*c,478-h+e,5) for s,a,b,c,e in((1,0,0,1,h),(1,-46,16,46,8),(1,-34,42,34,36),(1,-22,66,22,62))]
for x,y in((560,352),): poly([(x,y+56),(x+86,y+52),(x+88,478),(x-2,478)],255,False); poly([(x+7,y+64),(x+79,y+60),(x+81,478),(x+5,478)],0,False)
for a in WX:
    for b in WY:
        poly([(a-WW/2-15,b-WH/2-15),(a+WW/2+15,b-WH/2-13),(a+WW/2+15,b+WH/2+6),(a-WW/2-15,b+WH/2+6)],255,False); poly([(a-WW/2-24,b+WH/2+8),(a+WW/2+24,b+WH/2+8),(a+WW/2+20,b+WH/2+30),(a-WW/2-20,b+WH/2+30)],255,False)
        [cut(a-WW/2-14+k*20,b+WH/2+15+k%3*4,a-WW/2+6+k*20,b+WH/2+15+k%3*4,2.4,0) for k in range(14)]
# street: van with an aerial
poly([(0,1530),(W,1530),(W,H),(0,H)],0,False)
for y in range(1546,1910,19):
    x=-r.uniform(0,90)
    while x<W: l=r.uniform(50,170); (r.random()<.55) and cut(x,y,x+l,y+r.normal(0,2),r.uniform(1.4,3.6)); x+=l+r.uniform(12,60)
V=[(585,1498),(935,1494),(1000,1590),(1044,1612),(1046,1722),(560,1722),(560,1520)]; poly([(x+(x-800)*.022,y+(y-1620)*.05) for x,y in V],255,False); poly(V,0,False); poly([(885,1520),(930,1518),(978,1590),(886,1592)],255,False); poly([(600,1524),(846,1522),(848,1584),(600,1586)],255,False)
for x in(664,948): d.ellipse([v*K for v in(x-50,1680,x+50,1780)],fill=255); d.ellipse([v*K for v in(x-43,1687,x+43,1773)],fill=0); d.ellipse([v*K for v in(x-16,1714,x+16,1746)],fill=255)
d.text((600*K,1604*K),'SCRIPT KIDDIES',font=ImageFont.truetype('/home/claude/px/jersey-15.ttf',74*K),fill=255); cut(640,1498,640,1420,5)
B0=np.asarray(base.resize((W,H),Image.LANCZOS)).astype('f4')/255
# rooms: silhouettes, black, with a carved rim
def head(g,x,y,s=1,hair=0):
    e=ImageDraw.Draw(g); P=lambda p:[((x+a*s)*K,(y+b*s)*K) for a,b in spl(p)]
    e.polygon(P([(-96,150),(-88,78),(-44,52),(-22,40),(-22,14),(22,14),(22,40),(44,52),(88,78),(96,150)]),fill=0); e.polygon(P([(0,-58),(34,-44),(42,-6),(28,26),(0,38),(-28,26),(-42,-6),(-34,-44)]),fill=0)
    H_={1:[(-54,-20),(-60,-52),(-20,-80),(30,-78),(60,-46),(52,-14),(0,-20)],2:[(-50,40),(-56,-30),(-26,-72),(26,-72),(56,-30),(52,44),(30,60),(-30,60)],4:[(-60,-22),(-50,-50),(0,-68),(50,-50),(82,-26),(40,-26),(0,-30)]}
    if hair in H_: e.polygon(P(H_[hair]),fill=0)
    if hair==3: e.polygon(P([(-22,-58),(-26,-88),(0,-104),(26,-88),(22,-58)]),fill=0)
    if hair==5: [e.polygon([((x+a*s)*K,(y+b*s)*K) for a,b in((-30+k*13,-40),(-26+k*13,-92+abs(k-2)*7),(-12+k*13,-44))],fill=0) for k in range(5)]
def sofa(g,y,x0=-118,x1=118): ImageDraw.Draw(g).polygon([((125+a)*K,b*K) for a,b in spl([(x0,WH+30),(x0,y+18),(x0+20,y),(x1-20,y),(x1,y+18),(x1,WH+30)])],fill=0)
def catsil(g,x,y,s=1):
    e=ImageDraw.Draw(g); P=lambda p,q=True:[((x+a*s)*K,(y+b*s)*K) for a,b in (spl(p) if q else p)]
    e.polygon(P([(-34,0),(-38,-44),(-20,-78),(20,-78),(38,-44),(36,0)]),fill=0); e.polygon(P([(0,-116),(27,-106),(32,-86),(16,-68),(-16,-68),(-32,-86),(-27,-106)]),fill=0); [e.polygon(P([(q*30,-92),(q*27,-130),(q*8,-110)],False),fill=0) for q in(-1,1)]; e.line(P([(30,-6),(62,-8),(74,-34),(66,-52)]),fill=0,width=int(13*s*K))
rooms=[]
for j in range(3):
    for i in range(3):
        g=Image.new('L',(WW*K,WH*K),255); e=ImageDraw.Draw(g); q=j*3+i
        if q==0: head(g,104,142,1.05,4); sofa(g,194); catsil(g,206,197,.62)
        if q==1: head(g,70,150,.86,2); head(g,176,138,.92,1); sofa(g,190)
        if q==2: head(g,125,158,.98,3); sofa(g,208,-100,100)
        if q==3: head(g,96,134,1.05,0); e.polygon([(a*K,b*K) for a,b in((176,150),(232,150),(222,190),(186,190))],fill=0); sofa(g,194,-118,60)
        if q==4: head(g,160,176,.78,5); head(g,66,124,1.0,1); sofa(g,206)
        if q==5: sofa(g,214); catsil(g,120,217,1.12)      # empty chair, and the cat
        if q==6: head(g,160,122,1.0,4); e.line([(70*K,WH*K),(92*K,120*K)],fill=0,width=7*K); e.polygon([(a*K,b*K) for a,b in((44,106),(120,94),(106,54),(64,60))],fill=0)
        if q==7: head(g,146,144,1.0,2); sofa(g,198); catsil(g,42,201,.6)
        if q==8: head(g,82,146,.95,5); head(g,180,168,.8,3); sofa(g,202)
        rooms.append(np.asarray(g.resize((WW,WH),Image.LANCZOS)).astype('f4')/255)
wob=noise(WW,WH,(40,30),6)-.5; yw,xw=np.mgrid[:WH,:WW]
def room(q,v):
    "light is cut into the block: the brighter the TV, the wider the lines"
    ph=(yw+xw*.12+wob*16+q*5)/13; tri=np.abs((ph%1)-.5)*2; edge=np.clip((v*1.12-tri)*7,0,1); s=rooms[q]
    rim=np.clip(cv2.GaussianBlur(s,(0,0),3.2)*2.2-.55,0,1)*(1-s); return np.maximum(edge*s,(rim>.42)*(rim<.8)*.9*(v>.3))
gr=noise(W,H,(2,2),9)*.5+noise(W,H,(7,5),8)*.5; spk=(r.random((H,W))>.99955).astype('f4'); spk=cv2.GaussianBlur(cv2.dilate(spk,np.ones((3,3))),(0,0),.7); fib=noise(W,H,(3,60),4)
ST=feed(['Eight homes are watching','the same show. One is not.'],1008,248,4.55,94,86,24,31)
def frame(n):
    m=B0.copy()
    for q in range(9):
        i,j=q%3,q//3; a,b=WX[i],WY[j]; v=(HACK if (i,j)==ODD else SHOW)[n]; m[b-WH//2:b-WH//2+WH,a-WW//2:a-WW//2+WW]=room(q,v)
    jx=np.random.default_rng(n//3); m=np.clip((cv2.GaussianBlur(m,(0,0),.9)-.5)*3+.5,0,1); ink=(1-m)*(.90+.10*(gr>.22))*(1-spk*.75); ink=np.where(gr<.085,ink*.8,ink)
    bg=PAP*(.965+.05*fib)[...,None]*(1-ink[...,None])+INK*ink[...,None]
    place(bg,ST,536,240,-1.6,9,.5); bg+=jx.normal(0,2.4,(H,W,1)); return bg.clip(0,255).astype('u1')
def sound(m,P):
    # the show leaks through the walls, the other window has a keyboard
    lv=np.repeat(SHOW,int(P.SR/FPS))[:m.L.shape[0]] if hasattr(m,'L') else None
    for n in range(1,N):
        if SHOW[n]!=SHOW[n-1]: m.put(P.edge(P.nz(.16,120,520),.02,.12),n/FPS,.22+.3*SHOW[n],-.2)
    m.put(P.edge(P.nz(T,180,480),.2,.2),0,.05,-.2); m.put(P.tone([98,147],T),0,.035)
    q=np.random.default_rng(1)
    for b in np.arange(.5,T-.4,1.15):
        for k in range(int(q.integers(3,8))): m.put(P.edge(P.nz(.028,1700,6200),.002,.02),b+k*.1+q.uniform(0,.04),.10,.5)
