from faces import *
import subprocess,sys
sys.path.insert(0,'/home/claude/case')
FPS=12; T=11.0; N=int(FPS*T)
cards=[card(f(),i+3,p) for i,(f,p) in enumerate(((A,1),(B,0),(Cc,0),(D,1),(Ee,1),(cat,0)))]
POS=[(195,335,-4),(545,300,2),(888,345,-2),(205,800,3),(552,772,-3),(905,835,5)]
def strip(lines,w,h,px,lh,seed,x0=84,y0=22): return feed(lines,w,h,px,lh,x0,y0,seed)
def fit(lines,px,lh,seed,pad=20):
    w=max(dots(l,px).width for l in lines)+168; return strip(lines,w,lh*len(lines)+2*pad+30,px,lh,seed,84,pad)
Q=fit(['Who deleted the evidence?'],4.45,96,5,24); print(Q.size)
CL=[fit(t,7.2,128,20+i,18) for i,t in enumerate([['The hacker is','under 5 feet.'],['The hacker','has whiskers.'],['The hacker','left no prints.']])]; print([c.size for c in CL])
def floppy():
    w=300; im=Image.new('RGBA',(w,w),(0,0,0,0)); d=ImageDraw.Draw(im); d.polygon([(0,0),(w-22,0),(w,22),(w,w),(0,w)],fill=(38,38,42,255)); d.rectangle((78,0,214,96),fill=(158,156,150,255)); d.rectangle((166,14,196,82),fill=(44,44,46,255)); d.rectangle((34,122,w-34,w),fill=(236,230,214,255)); [d.line((46,y,w-46,y),fill=(176,190,206,255),width=2) for y in(186,238,288)]
    n=noise(w,w,(3,3),4); a=np.asarray(im).astype('f4'); a[...,:3]*=(.9+.16*n)[...,None]; im=Image.fromarray(a.clip(0,255).astype('u1')); f=ImageFont.truetype(HAND,58); d=ImageDraw.Draw(im)
    im=im.resize((w*3,w*3),Image.LANCZOS); d=ImageDraw.Draw(im); q=np.random.default_rng(6)
    G={'S':[[(1,.12),(.4,0),(.05,.22),(.5,.48),(.95,.72),(.5,1),(0,.9)]],'C':[[(1,.12),(.4,0),(.02,.5),(.4,1),(1,.88)]],'R':[[(.05,1),(0,0)],[(0,.05),(.8,.05),(.75,.45),(.05,.5)],[(.3,.5),(1,1)]],'I':[[(.45,0),(.5,1)]],'P':[[(.05,1),(0,0)],[(0,.03),(.95,.1),(.85,.5),(.05,.55)]],'T':[[(-.1,.05),(1.1,0)],[(.5,.02),(.55,1)]],'K':[[(0,0),(.05,1)],[(.95,0),(.05,.55)],[(.2,.45),(1,1.02)]],'D':[[(.05,0),(.05,1)],[(-.05,.02),(.8,.2),(.85,.75),(-.02,1)]],'E':[[(.05,0),(.05,1)],[(0,.02),(.9,0)],[(.05,.5),(.7,.47)],[(.05,1),(.95,.96)]]}
    for j,(t,y,a,x0) in enumerate((('SCRIPT',140,27,52),('KIDDIES',200,23,46))):
        for k,ch in enumerate(t):
            sx,sy,sr=q.uniform(.9,1.1),q.uniform(.92,1.1),q.normal(0,2.4)
            for st in G[ch]:
                c=spl([((x0+k*(a+6)+u*a*.86*sx+q.normal(0,.5)),(y+sr+v*42*sy-k*1.4+q.normal(0,.5))) for u,v in st],False) if len(st)>2 else np.linspace((x0+k*(a+6)+st[0][0]*a*.86*sx,y+sr+st[0][1]*42*sy-k*1.4),(x0+k*(a+6)+st[1][0]*a*.86*sx,y+sr+st[1][1]*42*sy-k*1.4),24)
                for m_,(x,yy_) in enumerate(c): e=(2.9+.7*np.sin(m_/7))*3; d.ellipse((x*3-e,yy_*3-e,x*3+e,yy_*3+e),fill=(28,38,92,255))
    im=im.resize((w,w),Image.LANCZOS)
    return im
import glob; HAND=(glob.glob('/usr/share/fonts/truetype/google-fonts/**/PermanentMarker*.ttf',recursive=True)+glob.glob('/usr/share/fonts/truetype/google-fonts/**/RockSalt*.ttf',recursive=True)+glob.glob('/usr/share/fonts/truetype/google-fonts/**/Caveat*.ttf',recursive=True)+['/home/claude/px/jersey-15.ttf'])[0]; print(HAND)
FL=floppy()
def pawcut():
    "photocopied cat arm, cut out by hand"
    k=2; w,h=600,270; m=Image.new('L',(w*k,h*k)); d=ImageDraw.Draw(m); g=Image.new('L',(w*k,h*k),250); e=ImageDraw.Draw(g); Q=lambda p:[(a*k,b*k) for a,b in spl(p)]
    arm=[(640,58),(420,62),(240,74),(150,62),(96,84),(80,136),(98,188),(154,208),(244,194),(420,206),(640,214)]; toes=[(78,84,36,27),(52,118,38,27),(52,156,38,27),(80,190,36,26)]
    d.polygon(Q(arm),fill=255); d.line(Q(arm)+Q(arm)[:1],fill=255,width=46)
    for x,y,a,b in toes: d.ellipse([v*k for v in(x-a-20,y-b-20,x+a+20,y+b+20)],fill=255)
    for x,y,a,b in toes: e.polygon([((x-a-15)*k,(y+3)*k),((x-a+6)*k,(y-7)*k),((x-a+6)*k,(y+8)*k)],fill=20)
    e.polygon(Q(arm),fill=172); e.line(Q(arm)+Q(arm)[:1],fill=26,width=9)
    for x,y,a,b in toes: e.ellipse([v*k for v in(x-a,y-b,x+a,y+b)],fill=206,outline=26,width=9)
    e.polygon(Q([(96,96),(170,86),(190,136),(170,190),(98,184),(84,140)]),fill=196)
    for x in range(260,600,62): e.polygon(Q([(x,66),(x+26,68),(x+18,120),(x+4,140),(x-2,104)]),fill=70); e.polygon(Q([(x+26,208),(x+50,208),(x+38,164),(x+26,158)]),fill=70)
    im=xerox(g.resize((w,h)).convert('RGB'),w,h,4,1.2).convert('RGBA'); im.putalpha(m.resize((w,h),Image.LANCZOS)); return im
PW=pawcut()
wood=cardboard()
for i in(3,1,0,2,4): place(wood,cards[i],*POS[i])
for x,y,r,s in((188,118,-6,1),(545,86,4,2),(880,128,-3,3),(560,556,3,4)): place(wood,tape(120,42,s),x,y,r,2,.25)
place(wood,cards[5],*POS[5]); place(wood,Q,520,1118,-1.5,12)
arc=[(888+182*np.cos(t)*(1+.02*t),330+238*np.sin(t)*(1-.014*t)) for t in np.linspace(-2.4,4.4,44)]
sh=lambda x,y:1.12-.34*np.clip((x*.6+y*.45-.3),0,1)-.24*(1/(1+np.exp(-60*(np.abs(((x*1.1+y*.5)+.2)%.66-.33)-.285))))
yy,xx=np.mgrid[:H,:W]/np.array([H,W])[:,None,None]; LT=sh(xx,yy)[...,None]*np.array([1.03,1.0,.955])
IN=[1.3,3.5,5.7]; CP=[(545,1362,1.5),(530,1366,-2),(552,1360,1)]
def frame(n):
    t=n/FPS; bg=wood.copy()
    u=np.clip((t-9.0)/.9,0,1); u=round(u*u*(3-2*u)*6)/6; ret=np.clip((t-10.1)/.5,0,1)
    fx,fy,fr=905+262*u,800+30*u,-7-16*u
    # clue strips, one on top of the last
    for i,s in enumerate(IN):
        if t>=s:
            k=n-int(np.ceil(s*FPS)); dy,dr,l=[(60,3,34),(-8,-1.2,16),(3,.4,11)][k] if k<3 else (0,0,10)
            if i+1<len(IN) and t>=IN[i+1]+.17: continue
            place(bg,CL[i],CP[i][0],CP[i][1]+dy,CP[i][2]+dr,l)
    place(bg,FL,fx,fy,fr,11)
    m=np.clip((t-7.7)/.75,0,1)
    if m>0: marker(bg,arc[:max(2,int(len(arc)*m))],16)
    if t>8.6: a=np.clip((t-8.6)/.4,0,1); place(bg,PW,1540-405*a+262*u+420*ret,770+30*u,-6,18)
    r=np.random.default_rng(n//2); bg*=LT*(1+r.normal(0,.006)); bg+=r.normal(0,3.2,(H//2,W//2,1)).repeat(2,0).repeat(2,1); return bg.clip(0,255).astype('u1')
if __name__=='__main__':
    if len(sys.argv)>1:
        for k in sys.argv[1:]: Image.fromarray(frame(int(float(k)*FPS))).save(f'a_{k}.png')
        sys.exit()
    from snd2 import *
    SRT=T; m=Mix(T); m.put(edge(nz(T,60,240),.3,.3),0,.06)
    def slap(t,g=1): m.put(thud(120,.16,20),t,.75*g); m.put(edge(nz(.07,700,5200),.001,.06),t,.5*g)
    def prn(t,d):
        for j in np.arange(0,d,.021): m.put(edge(nz(.012,1800,6500),.001,.009),t+j,.20+.08*np.sin(j*40),.2)
    for i,s in enumerate(IN): prn(s-.75,.6); m.put(edge(nz(.13,1500,7000),.01,.09),s-.13,.3); slap(s+.1)
    for j in range(3): m.put(edge(nz(.22,1700,4200),.05,.08),7.7+j*.25,.20,.3)
    for j in range(6): m.put(edge(nz(.09,240,1400),.01,.05),9.05+j*.15,.36,.4)
    m.save('/home/claude/look/s.wav'); subprocess.run('ffmpeg -y -v error -i s.wav -af loudnorm=I=-16:TP=-1.5 -ar 44100 sn.wav',shell=True,check=True)
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i sn.wav -vf fps=30 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -shortest who_deleted_the_evidence.mp4',shell=True,stdin=subprocess.PIPE)
    from multiprocessing import Pool
    with Pool(2) as q:
        for f in q.imap(frame,range(N),4): p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
