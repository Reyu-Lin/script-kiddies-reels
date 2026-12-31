import sys; sys.path.insert(0,'/home/claude/look')
from faces import *; import est; est.OY=0
FPS,T=12,9; N=FPS*T; K=2; FL=1010; BOT=868      # floor line at the doors, bottom edge of the doors
C5=[108,324,540,756,972]; DW=196
def cv(): return Image.new('RGB',(W*K,H*K))
def P(p,sp=True): return [(x*K,y*K) for x,y in (spl(p) if sp else p)]
rr=np.random.default_rng(5)
def shoe(d,x,y,kind,side=1,lift=0):
    y-=lift; S_=lambda p:[(x+a*side,y+b) for a,b in p]
    if kind=='sneak': d.polygon(P(S_([(-22,-64),(20,-66),(26,-34),(62,-20),(66,0),(-26,0),(-28,-30)])),fill=(196,62,44)); d.polygon(P(S_([(-27,-12),(66,-12),(67,3),(-27,3)]),False),fill=(238,232,214)); [d.line(P(S_([(6+k*11,-48+k*9),(22+k*11,-56+k*10)]),False),fill=(238,232,214),width=4*K) for k in range(3)]
    if kind=='boot': d.polygon(P(S_([(-26,-128),(24,-128),(26,-48),(60,-34),(66,-4),(66,2),(-28,2),(-30,-50)])),fill=(118,74,40)); d.polygon(P(S_([(-30,-10),(67,-10),(67,4),(-30,4)]),False),fill=(48,38,34)); [d.line(P(S_([(-4,-112+k*20),(24,-108+k*20)]),False),fill=(226,196,120),width=4*K) for k in range(4)]
    if kind=='slip': d.polygon(P(S_([(-26,-30),(6,-44),(48,-38),(64,-14),(60,2),(-26,2)])),fill=(214,126,142)); d.ellipse([v*K for v in(x+30*side-15,y-52,x+30*side+15,y-24)],fill=(244,238,226))
    if kind=='shine': d.polygon(P(S_([(-26,-52),(18,-54),(26,-30),(60,-22),(68,-6),(66,2),(-28,2),(-29,-30)])),fill=(30,30,36)); d.polygon(P(S_([(30,-22),(50,-18),(56,-12),(34,-14)])),fill=(170,180,190)); d.polygon(P(S_([(-28,-6),(67,-6),(67,4),(-28,4)]),False),fill=(14,14,18))
def leg(d,x,col,top,w=44,bot=FL-46,cuff=None):
    d.polygon(P([(x-w/2-3,top),(x+w/2+3,top),(x+w/2,bot),(x-w/2,bot)],False),fill=col); dk=tuple(int(c*.72) for c in col); d.polygon(P([(x+w*.12,top),(x+w/2+3,top),(x+w/2,bot),(x+w*.2,bot)],False),fill=dk)
    if cuff: d.polygon(P([(x-w/2-5,bot-20),(x+w/2+5,bot-20),(x+w/2+4,bot+6),(x-w/2-4,bot+6)],False),fill=cuff)
def behind(t,up):
    "everything behind the doors. up: how high we draw, the wet floor sees more than we do"
    im=cv(); d=ImageDraw.Draw(im); d.rectangle((0,0,W*K,H*K),fill=(58,84,82))
    for x in range(0,W,54): d.line((x*K,0,x*K,FL*K),fill=(44,68,68),width=3)
    for y in range(20,FL,54): d.line((0,y*K,W*K,y*K),fill=(44,68,68),width=3)
    for x in(0,216,432,648,864,1080): d.rectangle(((x-9)*K,0,(x+9)*K,(FL-34)*K),fill=(150,120,70))
    tap=lambda f,p=0:max(0,np.sin(2*np.pi*(t*f+p)))**3*15
    L=[(0,(58,84,140),'sneak',(232,226,210),tap(4/3)),(1,(150,96,70),'slip',None,0),(2,(62,66,78),'shine',None,tap(2/3,.3)),(3,(92,104,62),'boot',(74,84,48),0)]
    for i,c,s,cf,tp in L:
        x=C5[i]
        for sd in(-1,1): lf=tp if sd>0 else 0; leg(d,x+sd*29,c,up,46,FL-44-lf if s!='boot' else FL-104,cf); shoe(d,x+sd*30,FL,s,sd,lf)
    x=C5[4]      # four paws and a tail
    for a,q in((-52,0),(-20,1),(28,2),(60,3)):
        lf=max(0,np.sin(2*np.pi*(t*4/9+q*.5)))**5*22; d.polygon(P([(x+a-15,740),(x+a+17,740),(x+a+13,FL-14-lf),(x+a-13,FL-14-lf)],False),fill=(214,124,46)); d.polygon(P([(x+a-19,FL+1-lf),(x+a-17,FL-18-lf),(x+a,FL-26-lf),(x+a+19,FL-17-lf),(x+a+20,FL+1-lf)]),fill=(226,140,60)); [d.line(P([(x+a+z,FL-10-lf),(x+a+z,FL-1-lf)],False),fill=(120,62,20),width=3*K) for z in(-6,6)]; d.line(P([(x+a-14,800),(x+a+4,806)],False),fill=(150,80,26),width=9*K)
    sw=26*np.sin(2*np.pi*t*4/9); d.line([(a*K,b*K) for a,b in spl([(x-60,790),(x-84,860),(x-78+sw*.3,920),(x-60+sw,942)],False)],fill=(214,124,46),width=19*K)
    # held in the hands. from here only the puddle can see it
    hd=(226,176,140)
    def fl(x,y,c): d.polygon(P([(x-36,y-36),(x+28,y-36),(x+36,y-28),(x+36,y+36),(x-36,y+36)],False),fill=c); d.rectangle(((x-16)*K,(y-36)*K,(x+16)*K,(y-14)*K),fill=(176,176,170)); d.rectangle(((x-26)*K,(y+0)*K,(x+26)*K,(y+36)*K),fill=(236,230,212))
    fl(C5[0],760,(46,80,160)); d.ellipse([v*K for v in(C5[0]+22,742,C5[0]+56,776)],fill=hd)
    x=C5[2]; d.polygon(P([(x-62,772),(x+58,756),(x+60,776),(x-60,792)],False),fill=(206,200,184)); [d.rectangle(((x-50+k*17)*K,(769-k*2.2)*K,(x-39+k*17)*K,(777-k*2.2)*K),fill=(80,78,74)) for k in range(6)]
    x=C5[1]; a=7*np.sin(2*np.pi*t*2/3); [d.ellipse([v*K for v in(x-46+k*58+a,744+k*14,x+2+k*58+a,796+k*14)],outline=(226,230,234),width=9*K) for k in(0,1)]; d.ellipse([v*K for v in(x-66+a,752,x-36+a,784)],fill=hd); d.line(P([(x+2+a,772),(x+13+a,778)],False),fill=(206,210,214),width=7*K)
    x=C5[3]; d.polygon(P([(x-64,744),(x-30,738),(x-24,764),(x+24,764),(x+30,738),(x+64,744),(x+60,776),(x+30,786),(x-30,786),(x-60,776)]),fill=(186,48,40)); d.line([(a_*K,b*K) for a_,b in spl([(x+44,780),(x+66,810),(x+40,836),(x+62,860)],False)],fill=(30,30,34),width=6*K)
    return im
def doors():
    im=cv(); d=ImageDraw.Draw(im); m=Image.new('L',im.size); q=ImageDraw.Draw(m); COL=[(196,150,58),(188,138,52),(200,154,62),(190,142,54),(197,149,57)]
    for i,x in enumerate(C5):
        b=BOT+rr.normal(0,3); p=[(x-DW/2,-10),(x+DW/2,-10),(x+DW/2,b),(x-DW/2,b+2)]; d.polygon(P(p,False),fill=COL[i]); q.polygon(P(p,False),fill=255); d.polygon(P([(x-DW/2,b-26),(x+DW/2,b-27),(x+DW/2,b),(x-DW/2,b+2)],False),fill=(150,108,38)); d.line(P([(x-DW/2+8,-10),(x-DW/2+8,b)],False),fill=(222,180,92),width=5*K); d.line(P([(x+DW/2-6,-10),(x+DW/2-6,b)],False),fill=(142,100,34),width=6*K)
        d.rounded_rectangle([v*K for v in(x+52,628,x+80,690)],8,fill=(178,178,168)); d.ellipse([v*K for v in(x+56,640,x+76,660)],fill=(196,52,40))
    for i,x in enumerate(C5): t_=str(i+1); f_=ImageFont.truetype('/home/claude/px/jersey-15.ttf',120*K); d.text((x*K-f_.getlength(t_)/2,706*K),t_,font=f_,fill=(92,58,24))
    # scratched with a key
    f=ImageFont.truetype('/home/claude/px/jersey-15.ttf',10); q2=np.random.default_rng(2)
    def scr(p,w=3,c=(240,214,150)): d.line([((x+q2.normal(0,.9))*K,(y+q2.normal(0,.9))*K) for x,y in p],fill=c,width=w*K)
    G={'S':[[(1,.1),(.2,0),(0,.25),(.9,.65),(.8,.95),(0,1)]],'C':[[(1,.1),(.3,0),(0,.5),(.3,1),(1,.9)]],'R':[[(0,1),(0,0),(.8,.1),(.8,.45),(0,.5),(1,1)]],'I':[[(.4,0),(.45,1)]],'P':[[(0,1),(0,0),(.9,.1),(.9,.5),(0,.55)]],'T':[[(0,0),(1,0)],[(.5,0),(.5,1)]],'K':[[(0,0),(0,1)],[(1,0),(0,.5),(1,1)]],'D':[[(0,0),(0,1),(.7,.9),(1,.5),(.7,.1),(0,0)]],'E':[[(1,0),(0,0),(0,1),(1,1)],[(0,.5),(.8,.5)]]}
    for j,w in enumerate(('SCRIPT','KIDDIES')):
        for k,ch in enumerate(w):
            for st in G[ch]: a=(20.5 if j else 23); scr([(762-82+k*(a+3)*.98+u*a*.74,470+j*52-k*2+v*38) for u,v in st],4)
    scr([(70,560),(90,600),(130,520)],3); scr([(300,540),(352,540),(352,590),(300,590),(300,540)],3); [scr([(900+k*12,400),(904+k*12,440)],3) for k in range(4)]; scr([(894,434),(952,404)],3)
    return im,m
D0,DM=doors(); D0=np.asarray(D0.resize((W,H),Image.LANCZOS)).astype('f4'); DM=np.asarray(DM.resize((W,H),Image.LANCZOS)).astype('f4')[...,None]/255
g1=noise(W,H,(3,3),1)-.5; g2=noise(W,H,(140,9),2)-.5; g3=noise(W,H,(9,120),3)-.5; g4=noise(W,H,(220,160),4)-.5
yy,xx=np.mgrid[:H,:W].astype('f4')
ST=feed(['One of these','hackers is','a cop.'],630,420,5.35,114,84,26,17)
DROPS=[(.4,300,1330),(2.3,770,1450),(4.1,500,1240),(6.0,880,1340),(7.3,220,1500)]
# puddle outline
pm=Image.new('L',(W,H)); ImageDraw.Draw(pm).polygon([tuple(p) for p in spl([(-40,1052),(200,1030),(520,1036),(840,1028),(1120,1046),(1120,1520),(960,1590),(700,1556),(420,1620),(170,1560),(-40,1600)])],fill=255); PM=np.asarray(pm.filter(ImageFilter.GaussianBlur(2))).astype('f4')[...,None]/255
def frame(n):
    t=n/FPS; B_=np.asarray(behind(t,0).resize((W,H),Image.LANCZOS)).astype('f4'); im=B_*(.62+.38*np.clip((yy-BOT)/150,0,1))[...,None]
    im*=(1-.42*np.clip(1-(yy-BOT)/46,0,1)*(yy>=BOT))[...,None]; wall=im*(1-DM)+D0*DM
    # floor
    tile=np.stack([np.full((H,W),v,'f4') for v in(112,128,120)],-1); per=1+np.maximum(yy-FL,0)/420; u=(xx-540)/per; ln=(np.abs(((u+45)%90)-45)<1.7/per**.2)|(np.abs((((yy-FL)/per**.9)+30)%60-30)<1.1); tile*=np.where(ln,.72,1.)[...,None]
    dx=2.6*np.sin(yy/9+t*2*np.pi*2/3)+1.5*np.sin(yy/23-t*2*np.pi/3); dy=np.zeros((H,W),'f4')
    for s,cx,cy in DROPS:
        a=t-s
        if 0<a<2.2: q=np.hypot(xx-cx,(yy-cy)*2.6); w=np.exp(-((q-a*210)/34)**2)*9*np.exp(-a*1.5)*np.sin((q-a*210)/9); dx+=w; dy+=w*.8
    ref=cv2.remap(B_,(xx+dx).astype('f4'),(2*FL-yy+4+dy).astype('f4')*1.,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); ref=cv2.GaussianBlur(ref,(0,0),1.1); ref=ref*np.array([.80,.92,.94])*(1.02-.34*np.clip((yy-FL)/520,0,1))[...,None]+8
    seen=np.clip((1610-yy)/90,0,1)[...,None]; fl=tile*(1-PM*(.12+.80*seen))+ref*PM*.80*seen; ed=np.clip(cv2.GaussianBlur(PM[...,0],(0,0),4)*(1-PM[...,0])*3,0,1); fl+=ed[...,None]*46
    bg=np.where((yy<FL)[...,None],wall,fl); bg*=(1-.35*np.exp(-np.clip(yy-FL,0,999)/16)*(yy>=FL))[...,None]
    # paint on rough paper, late sun from the right
    bg*=(1+.13*g1+.10*g2+.09*g3+.10*g4)[...,None]; sun=1/(1+np.exp(-np.minimum((xx*.5+yy*.36-640),(980-(xx*.5+yy*.36)))/16)); bg*=(np.array([.84,.88,.95])+sun[...,None]*np.array([.34,.26,.10]))
    place(bg,ST,350,352,2.2,9,.4); bg+=np.random.default_rng(n//2).normal(0,2.6,(H,W,1)); return bg.clip(0,255).astype('u1')
def sound(m,P):
    m.put(P.edge(P.nz(T,60,260),.2,.2),0,.10)
    for s,cx,cy in DROPS: m.put(P.tone([1180+cy*.4],.12,26),s,.26,(cx-540)/700,.9)
    for k in np.arange(.19,T,.75): m.put(P.thud(170,.07,34),k,.22,-.6)
    for k in np.arange(.55,T-.2,1.5): m.put(P.tone([2900,4100],.09,30),k,.05,0)
    q=np.random.default_rng(4)
    for b in(1.2,3.4,5.2,7.6):
        for k in range(7): m.put(P.edge(P.nz(.026,1700,6200),.002,.02),b+k*.11+q.uniform(0,.03),.12,-.35)
