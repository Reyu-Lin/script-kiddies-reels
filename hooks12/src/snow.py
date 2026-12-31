import sys; sys.path.insert(0,'/home/claude/look')
from faces import *; import est; est.OY=0
FONT='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'
FPS,T=12,10; N=FPS*T; r=np.random.default_rng(21); yy,xx=np.mgrid[:H,:W].astype('f4')
base=26*(noise(W,H,(420,380),1)-.5)+9*(noise(W,H,(120,110),2)-.5)+2.2*(noise(W,H,(26,24),3)-.5)+1.1*(noise(W,H,(5,5),4)-.5)+.55*(noise(W,H,(2,2),5)-.5)
POLE=(560,968)
HO=[('1',172,560,300,210,-6),('2',900,574,300,214,7),('3',172,1090,236,230,3),('4',912,1168,236,236,-4),('5',622,1512,330,206,2)]
F7={'1':[[(-10,-26),(6,-40),(6,40)]],'2':[[(-22,-24),(-6,-40),(16,-34),(20,-14),(-22,38),(24,38)]],'3':[[(-20,-36),(16,-36),(-2,-6),(18,6),(16,32),(-8,42),(-22,30)]],'4':[[(8,40),(8,-40),(-24,14),(24,14)]],'5':[[(20,-38),(-16,-38),(-18,-6),(8,-8),(22,12),(12,36),(-20,36)]]}
def rot(p,a): a=np.radians(a); return p[0]*np.cos(a)-p[1]*np.sin(a),p[0]*np.sin(a)+p[1]*np.cos(a)
hgt=np.zeros((H,W),'f4'); col=np.zeros((H,W,3),'f4'); msk=np.zeros((H,W),'f4')
for n,cx,cy,w,h,a in HO:      # roofs from above: ridge, tiles showing where the snow slid
    t=np.radians(a); u=(xx-cx)*np.cos(t)+(yy-cy)*np.sin(t); v=-(xx-cx)*np.sin(t)+(yy-cy)*np.cos(t); ins=np.clip(np.minimum(w/2-np.abs(u),h/2-np.abs(v))/3,0,1)
    roof=70+58*(1-np.abs(v)/(h/2)); hgt=np.where(ins>0,np.maximum(hgt,roof*ins),hgt)
    e=(noise(W,H,(46,40),int(n)+30)-.5)*46; bare=np.clip((np.abs(v)-(h/2-34)+e*.8)/5,0,1)*ins*(v>0)+np.clip((np.abs(v)-(h/2-12)+e*.5)/5,0,1)*ins*(v<=0)
    tone=np.array({'1':(150,58,44),'2':(70,86,104),'3':(120,82,52),'4':(158,72,48),'5':(84,98,84)}[n],'f4'); tl=.80+.20*(((v/17)%1)>.16)*(((u/22+np.floor(v/17)*.5)%1)>.09); msk=np.maximum(msk,bare); col=np.where(bare[...,None]>0,tone*tl[...,None],col)
    gl=Image.new('L',(W,H)); gd=ImageDraw.Draw(gl)
    for st in F7[n]: gd.line([(cx+rot((-w*.2+p*1.02,-h*.235+q_*1.02),a)[0],cy+rot((-w*.2+p*1.02,-h*.235+q_*1.02),a)[1]) for p,q_ in st],fill=255,width=17,joint='curve'); [gd.ellipse([cx+rot((-w*.2+p*1.02,-h*.235+q_*1.02),a)[0]-8,cy+rot((-w*.2+p*1.02,-h*.235+q_*1.02),a)[1]-8,cx+rot((-w*.2+p*1.02,-h*.235+q_*1.02),a)[0]+8,cy+rot((-w*.2+p*1.02,-h*.235+q_*1.02),a)[1]+8],fill=255) for p,q_ in st]
    g=cv2.GaussianBlur(np.asarray(gl).astype('f4')/255,(0,0),1.6); g=np.clip((g-.5+.35*(noise(W,H,(7,7),int(n)+60)-.5))*5+.5,0,1); hgt=hgt-g*5; col=np.where(g[...,None]>0,np.array([44,30,34],'f4')*tl[...,None],col); msk=np.maximum(msk,g)
    for q in((w*.28,-h*.16),):
        X,Y=rot(q,a); c=np.clip(np.minimum(21-np.abs(u-q[0]),17-np.abs(v-q[1]))/2,0,1); hgt=np.maximum(hgt,c*165); i2=np.clip(np.minimum(13-np.abs(u-q[0]),9-np.abs(v-q[1]))/2,0,1); msk=np.maximum(msk,c*(1-0)); col=np.where((c>0)[...,None],np.array([128,66,52],'f4')*(1-.78*i2)[...,None],col)
num=0.
def path(p,step): 
    c=spl(p,False,60); s=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; t=np.arange(0,s[-1],step); return np.stack([np.interp(t,s,c[:,k]) for k in(0,1)],1)
P_=np.zeros((H,W),'f4')
def ell(L,x,y,a,rx,ry,v): cv2.ellipse(L,(int(x*8),int(y*8)),(int(rx*8),int(ry*8)),np.degrees(a),0,360,v,-1,cv2.LINE_AA,3)
def boots(p,step=39,kind=0):
    q=path(p,step)
    for i in range(len(q)-1):
        a=np.arctan2(*(q[i+1]-q[i])[::-1]); s=1 if i%2 else -1; x,y=q[i]+np.array([-np.sin(a),np.cos(a)])*s*10+r.normal(0,1.2,2); L=np.zeros((H,W),'f4') if 0 else P_
        ell(L,x+7*np.cos(a),y+7*np.sin(a),a,13,8.6,1.); ell(L,x-11*np.cos(a),y-11*np.sin(a),a,8,6.8,1.)
        if kind==1: [cv2.line(L,(int(x+k*np.cos(a)-7*np.sin(a)),int(y+k*np.sin(a)+7*np.cos(a))),(int(x+k*np.cos(a)+7*np.sin(a)),int(y+k*np.sin(a)-7*np.cos(a))),.55,2) for k in(0,6,12)]
def cats(p,step=29):
    q=path(p,step)
    for i in range(len(q)-1):
        a=np.arctan2(*(q[i+1]-q[i])[::-1]); s=1 if i%2 else -1; x,y=q[i]+np.array([-np.sin(a),np.cos(a)])*s*8.5; ell(P_,x,y,a,8.2,8.8,1.); [ell(P_,x+14.5*np.cos(a+b),y+14.5*np.sin(a+b),a,4.3,3.7,1.) for b in(-.8,-.28,.28,.8)]
# visits between neighbours, all of them passing close to the pole and going on
boots([(262,676),(360,790),(384,930),(350,1050),(296,1110)],38,1)            # 1 to 3
boots([(842,694),(760,800),(690,905),(716,1040),(790,1110),(806,1130)],40)              # 2 to 4
boots([(850,1296),(846,1350),(800,1384),(752,1420)],39,1)   # 4 to 5
boots([(318,640),(470,690),(610,742),(742,700),(782,668)],37)                             # 1 to 2
cats([(618,1408),(660,1300),(636,1190),(560,1110),(482,1040),(470,940),(530,872),(610,880),(640,940),(600,985)])   # 5: only these reach it
ell(P_,560,972,0,34,26,.8)
P1=np.clip(cv2.GaussianBlur(P_,(0,0),1.5),0,1); rim=np.clip(cv2.GaussianBlur(P_,(0,0),5)*1.6-P1,0,1)
# pole, wire and their long shadow
O=Image.new('RGBA',(W*2,H*2),(0,0,0,0)); o=ImageDraw.Draw(O); SH=Image.new('L',(W,H)); s=ImageDraw.Draw(SH); px,py=POLE
s.line([(px,py),(px+250,py+172)],fill=255,width=15); s.line([(px+214,py+186),(px+262,py+120)],fill=255,width=9)
w1=spl([(px-30,py-60),(300,860),(-20,820)],False); s.line([(a+130,b+92) for a,b in w1],fill=190,width=4)
w2=[(1100,900),(900,888),(742,905),(676,962),(702,1010),(664,1040)]; s.line([(a+22,b+15) for a,b in spl(w2,False)],fill=170,width=5)
o.line([(a*2,b*2) for a,b in w1],fill=(34,34,40,255),width=9); o.line([(a*2,b*2) for a,b in spl(w2,False)],fill=(34,34,40,255),width=10)
for k,c in enumerate(((206,60,44),(232,176,60),(236,232,220))): o.line([(664*2,1040*2),((650+k*8)*2,(1056+k*3)*2)],fill=c+(255,),width=7)
o.polygon([(a*2,b*2) for a,b in((px-13,py+4),(px+13,py+6),(px+2,py-74),(px-22,py-76))],fill=(108,74,46,255)); o.polygon([(a*2,b*2) for a,b in((px-68,py-92),(px+42,py-60),(px+38,py-46),(px-72,py-78))],fill=(126,88,56,255)); o.ellipse([(px-24)*2,(py-92)*2,(px+4)*2,(py-64)*2],fill=(150,108,70,255)); [o.ellipse([(px+a-6)*2,(py+b-6)*2,(px+a+6)*2,(py+b+6)*2],fill=(226,230,232,255)) for a,b in((-60,-88),(-34,-80),(14,-66),(34,-60))]
vx,vy=206,1530
from PIL import ImageFont
V=Image.new('RGBA',(760,320),(0,0,0,0)); v=ImageDraw.Draw(V); v.rounded_rectangle([20,30,730,290],34,fill=(196,62,44,255)); v.polygon([(600,52),(664,66),(664,254),(600,268)],fill=(38,44,56,255)); v.line([(588,30),(588,290)],fill=(150,42,30,255),width=4); [v.rectangle([x,14,x+70,32],fill=(30,30,34,255)) or v.rectangle([x,288,x+70,306],fill=(30,30,34,255)) for x in(90,520)]
for k,l in enumerate(('SCRIPT','KIDDIES')):
    fo=ImageFont.truetype(FONT,92); v.text((300,104+k*108),l,font=fo,fill=(244,232,206,255),anchor='mm')
V=V.resize((380,160),Image.LANCZOS).rotate(8,expand=True,resample=Image.BICUBIC); s.polygon([(vx-170,vy+40),(vx+170,vy-10),(vx+196,vy+66),(vx+170,vy+120),(vx-120,vy+130)],fill=255)
O.alpha_composite(V.resize((V.width*2,V.height*2),Image.BICUBIC),(vx*2-V.width,vy*2-V.height))
O=np.asarray(O.resize((W,H),Image.LANCZOS)).astype('f4'); shp=cv2.GaussianBlur(np.asarray(SH).astype('f4')/255,(0,0),2.4)
# shadows thrown by the houses, sun low at the top left
sh=np.zeros((H,W),'f4'); dx,dy=.82,.57
for k in range(1,34): L_=k*5.; M=np.float32([[1,0,dx*L_],[0,1,dy*L_]]); sh=np.maximum(sh,((cv2.warpAffine(hgt,M,(W,H))-L_*.92)>hgt+2).astype('f4'))
sh=cv2.GaussianBlur(sh,(0,0),2.2); sh=np.maximum(sh,shp*.9*(hgt<20))
SUN=np.array([255,246,226],'f4'); SKY=np.array([138,164,206],'f4')
def shade(z,k=1.):
    z=z.astype('f4'); gx,gy=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=3)/8,cv2.Sobel(z,cv2.CV_32F,0,1,ksize=3)/8; l=np.array([-.66,-.46,.60]); n=1/np.sqrt(1+(gx*k)**2+(gy*k)**2); return np.clip((-gx*k*l[0]-gy*k*l[1]+l[2])*n,0,1.4)
fl=[(r.uniform(0,W),r.uniform(0,H),r.uniform(1.6,5.4),r.integers(1,4),r.uniform(0,6.3),r.uniform(8,30)) for _ in range(230)]
SM=cv2.GaussianBlur(noise(W,H,(60,60),70),(0,0),9)
ST=feed(['Someone cut the phone line.','The snow is hiding the tracks.'],1012,246,3.62,92,92,24,44)
def frame(n):
    t=n/T/FPS; cov=np.clip((t-.10)/.86,0,1)**1.7; dep=(1-cov*.90)*np.clip(1.25-cov*(.55+.9*SM),.05,1) if t<.97 else np.ones((H,W),'f4')*((t-.97)/.03)
    z=base+hgt-num-P1*8.6*dep+rim*2.4*dep; L=shade(z,1.); snow=(SKY*(.62+.26*L)[...,None])*(1-0)+SUN*(np.clip(L-.30,0,1)*1.02*(1-sh))[...,None]*.62; snow=snow*(1-(P1*dep*.24)[...,None])
    c=col*(.34+.80*L*(1-.7*sh))[...,None]; im=snow*(1-msk[...,None])+c*msk[...,None]; im*=(.975+.05*noise(W,H,(2,2),6))[...,None]; spark=(noise(W,H,(2,2),90+n%6)>.985)*(1-sh)*(1-msk); im+=spark[...,None]*30
    A=O[...,3:]/255; im=im*(1-A)+O[...,:3]*A*(.82)
    f=np.zeros((H,W),'f4')
    for x,y,rd,k,p,a in fl: yy_=(y+t*H*k)%(H+40)-20; xx_=x+a*np.sin(2*np.pi*t*k+p); cv2.circle(f,(int(xx_*8),int(yy_*8)),int(rd*8),1.,-1,cv2.LINE_AA,3)
    f=cv2.GaussianBlur(f,(0,0),1.3)*.82; fs=np.roll(f,(26,34),(0,1))*.20; im=im*(1-fs[...,None])*(1-f[...,None])+252*f[...,None]
    place(im,ST,540,252,1.4,8,.34); im+=np.random.default_rng(n).normal(0,2,(H,W,1)); return im.clip(0,255).astype('u1')
def sound(m,P):
    w=P.nz(T,140,900); q=np.arange(len(w))/P.SR; m.put(w*(.55+.45*np.sin(2*np.pi*q*3/T-1.2)),0,.13); m.put(P.edge(P.nz(T,2600,7000),.3,.3),0,.012)
    for b in(.5,.62,3.7,3.86,3.98,7.1): m.put(P.edge(P.nz(.05,900,6500),.002,.04),b,.30,.1); m.put(P.tone([118,236],.10,18),b,.13,.1)
    for b in(1.8,5.4,8.6): m.put(P.tone([392,784,1178],2.2,1.7),b,.035,-.4,.9)
