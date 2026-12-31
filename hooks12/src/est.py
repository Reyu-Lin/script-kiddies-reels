import numpy as np,cv2,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R=np.random.default_rng(7); W,H=1080,1920; OY=58
def noise(w,h,s,seed=0):
    r=np.random.default_rng(seed); return cv2.resize(r.random((max(2,h//s[1]),max(2,w//s[0]))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
def cardboard():
    n=.5*noise(W,H,(90,2),1)+.35*noise(W,H,(24,1),2)+.35*noise(W,H,(300,200),3)
    y=np.arange(H)[:,None]; flute=.5+.5*np.sin(y/7.5+.4*noise(W,H,(400,300),5))
    v=.80+.16*(n-.6)+.035*flute; o=np.stack([v*186,v*142,v*96],-1)
    sp=R.random((H,W)); o[sp>.9993]*=.6; return o
def rough(w,h,j=3,seed=1):
    "hand cut outline"
    r=np.random.default_rng(seed); p=[]
    for (x0,y0),(x1,y1) in zip([(0,0),(w,0),(w,h),(0,h)],[(w,0),(w,h),(0,h),(0,0)]):
        for t in np.linspace(0,1,5)[:-1]: p.append((x0+(x1-x0)*t+r.uniform(-j,j),y0+(y1-y0)*t+r.uniform(-j,j)))
    m=Image.new('L',(w+24,h+24)); ImageDraw.Draw(m).polygon([(x+12,y+12) for x,y in p],fill=255); return m
def place(bg,im,cx,cy,rot,lift=9,al=.42):
    im=im.rotate(rot,expand=True,resample=Image.BICUBIC); a=np.asarray(im).astype('f4'); h,w=a.shape[:2]; x,y=int(cx-w/2),int(cy+OY-h/2)
    A=np.zeros((H,W),'f4'); C=np.zeros((H,W,3),'f4'); X0,Y0=max(0,x),max(0,y); X1,Y1=min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0: return
    A[Y0:Y1,X0:X1]=a[Y0-y:Y1-y,X0-x:X1-x,3]/255; C[Y0:Y1,X0:X1]=a[Y0-y:Y1-y,X0-x:X1-x,:3]
    for s,d,k in((lift*1.6,lift*1.5,al),(2.5,3,al*.8)): bg*=(1-k*cv2.warpAffine(cv2.GaussianBlur(A,(0,0),s),np.float32([[1,0,int(d)],[0,1,int(d*1.2)]]),(W,H))*(1-A))[...,None]
    bg[:]=bg*(1-A[...,None])+C*A[...,None]
def xerox(im,w,h,seed,con=1.5):
    g=np.asarray(im.convert('L').resize((w//2,h//2),Image.LANCZOS)).astype('f4')/255; g=np.clip((g-np.percentile(g,3))/(np.percentile(g,96)-np.percentile(g,3)),0,1); g=np.clip((g-.5)*con+.56,0,1)
    yy,xx=np.mgrid[:h//2,:w//2]; t=np.pi/4; u=(xx*np.cos(t)+yy*np.sin(t))*2*np.pi/3.4; v=(-xx*np.sin(t)+yy*np.cos(t))*2*np.pi/3.4
    th=.5+.25*(np.cos(u)+np.cos(v)); b=(g>th*.92).astype('f4'); r=np.random.default_rng(seed); b[r.random(b.shape)>.997]=0
    b=cv2.GaussianBlur(cv2.resize(b,(w,h),interpolation=cv2.INTER_LINEAR),(0,0),.8); b*=1-.10*noise(w,h,(5,h),seed)
    return Image.fromarray(np.stack([36+b*204,34+b*201,36+b*190],-1).clip(0,255).astype('u1'))
def photo(im,w,h,seed,edge=16):
    P=Image.new('RGB',(w+24,h+24),(238,234,222)); P.paste(xerox(im,w-2*edge,h-2*edge,seed),(12+edge,12+edge)); P=P.convert('RGBA'); P.putalpha(rough(w,h,4,seed)); return P
def dots(line,px=6.2,size=16,font='/home/claude/px/dotgothic16.ttf',seed=0,col=(38,36,52),bold=True):
    "real pin printer: every font pixel becomes an ink dot, ribbon fades"
    f=ImageFont.truetype(font,size); ws=line.split(' '); w=int(sum(f.getlength(x) for x in ws)+5*(len(ws)-1))+2; m=Image.new('1',(w,size+4)); d=ImageDraw.Draw(m); d.fontmode='1'; xx=0
    for x in ws: d.text((xx,0),x,font=f,fill=1); xx+=int(f.getlength(x))+5
    a=np.asarray(m); S=3
    o=Image.new('L',(int(w*px*S)+30,int((size+4)*px*S)+30)); q=ImageDraw.Draw(o); r=np.random.default_rng(seed)
    for y,x in zip(*np.nonzero(a)):
        for k in range(3 if bold else 1):
            cx,cy=(x+.5+.38*k)*px*S+15+r.normal(0,.5),(y+.5)*px*S+15+r.normal(0,.6); e=px*S*.60; q.ellipse((cx-e,cy-e,cx+e,cy+e),fill=int(r.uniform(215,255)))
    o=o.resize((o.width//S,o.height//S),Image.LANCZOS); A=np.asarray(o).astype('f4')*(.86+.14*noise(o.width,o.height,(40,o.height),seed)); I=Image.new('RGBA',o.size,col+(0,)); I.putalpha(Image.fromarray(A.clip(0,255).astype('u1'))); return I
def feed(lines,w,h,px,lh,x0=92,y0=40,seed=3,tear=True):
    "continuous paper with green bars and tractor holes"
    g=np.ones((h,w,3),'f4')*np.array([241,239,228]); 
    for i in range(0,h,2*lh): g[i:i+lh]*=np.array([.90,.965,.90])
    g*=(.975+.05*noise(w,h,(3,3),seed))[...,None]; im=Image.fromarray(g.clip(0,255).astype('u1')).convert('RGBA'); d=ImageDraw.Draw(im); al=Image.new('L',(w,h),255); q=ImageDraw.Draw(al)
    for y in range(26,h,52):
        for x in(30,w-30): q.ellipse((x-11,y-11,x+11,y+11),fill=0); d.arc((x-12,y-12,x+12,y+12),0,360,fill=(190,188,176,255),width=2)
    for x in(58,w-58): [d.line((x,y,x,y+7),fill=(196,194,182,255),width=2) for y in range(0,h,14)]
    if tear:
        r=np.random.default_rng(seed); q.polygon([(0,h)]+[(x,h-6-r.uniform(0,9)) for x in range(0,w+12,12)]+[(w,h)],fill=0)
    for i,l in enumerate(lines): t=dots(l,px,seed=i); im.alpha_composite(t,(x0,y0+i*lh))
    im.putalpha(al); return im
def tape(w,h,seed):
    g=np.ones((h,w,3),'f4')*np.array([226,207,160])*(.93+.12*noise(w,h,(4,h),seed))[...,None]; im=Image.fromarray(g.clip(0,255).astype('u1')).convert('RGBA'); a=Image.new('L',(w,h)); r=np.random.default_rng(seed)
    ImageDraw.Draw(a).polygon([(r.uniform(0,7),y) for y in range(0,h+1,5)]+[(w-r.uniform(0,7),y) for y in range(h,-1,-5)],fill=228); im.putalpha(a); return im
RED=(206,38,30)
def marker(bg,pts,w=15,seed=0):
    "felt pen: streaky, multiplies on what is under"
    S=2; m=Image.new('L',(W*S,H*S)); d=ImageDraw.Draw(m); r=np.random.default_rng(seed); p=np.array(pts,'f4')+np.array([0,OY]); t=np.linspace(0,len(p)-1,len(p)*24); P=np.stack([np.interp(t,range(len(p)),p[:,k]) for k in(0,1)],1); P=np.stack([np.convolve(np.pad(P[:,k],12,'edge'),np.ones(25)/25,'valid') for k in(0,1)],1)
    for i,(x,y) in enumerate(P):
        e=w*S/2*(1+.12*np.sin(i/9)); d.ellipse(((x*S-e),(y*S-e),(x*S+e),(y*S+e)),fill=255)
    A=np.asarray(m.resize((W,H),Image.LANCZOS)).astype('f4')/255*(.80+.2*noise(W,H,(4,30),seed)); bg[:]=bg*(1-A[...,None])+(bg/255*.25+.78)*np.array(RED)*A[...,None]
def finish(bg,light):
    y,x=np.mgrid[:H,:W]/np.array([H,W])[:,None,None]; bg*=light(x,y)[...,None]; bg*=np.array([1.03,1.0,.955]); bg+=R.normal(0,3.2,(H,W,1)); return bg.clip(0,255).astype('u1')
