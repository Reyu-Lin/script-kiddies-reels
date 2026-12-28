# python3 film.py name R.png B.png "LINE" hi out.mp4 [rain y0 y1]
import sys,subprocess; from sky import *
from PIL import Image, ImageDraw, ImageFont
FT='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def title(im,s,hi,y,size,col=(255,206,50)):
    f=ImageFont.truetype(FT,size); d=ImageDraw.Draw(im); ws=s.split(' '); sp=f.getlength(' ')*1.05; tot=sum(f.getlength(w) for w in ws)+sp*(len(ws)-1); x=(1080-tot)/2
    for w in ws: d.text((x,y),w,font=f,fill=col if w.strip('?') in hi else (255,255,255),stroke_width=max(4,size//16),stroke_fill=(16,12,28),anchor='lm'); x+=f.getlength(w)+sp
def base(p,bg,lines,hi,ys,size,grad=0,patch=None):
    im=comp(p,bg)
    if patch: q=comp(patch,bg); a,b,c,d=PB; im[a:b,c:d]=q[a:b,c:d]
    if grad: k=np.clip(1-np.arange(1920)/grad,0,1)[:,None,None]**.8*.72; im=im*(1-k)+np.array([12,10,30])*k
    P=Image.fromarray(np.clip(im,0,255).astype(np.uint8)); [title(P,l,hi,y,size) for l,y in zip(lines,ys)]
    return np.array(P)
PB=(160,600,230,850)
def film(A,B,out,T=8,rain=None,wav=None,fl=1.0):
    ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-']+(['-i',wav] if wav else [])+['-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(T),out],stdin=subprocess.PIPE)
    r=np.random.default_rng(2); drops=[(r.uniform(0,1080),r.uniform(0,1),r.uniform(.5,1),r.integers(3,6)) for _ in range(150)]
    for f in range(T*30):
        p=(f/30/fl)%1; k=.5+.5*np.tanh(5*np.sin(2*np.pi*p)); im=cv2.addWeighted(A,float(k),B,float(1-k),0)
        if rain:
            y0,y1=rain; L=im[y0:y1].copy(); h=y1-y0
            for x,o,a,n in drops: yy=((f/240*n*4+o)%1)*(h+120)-60; ln=34+int(26*a); cv2.line(L,(int(x-yy*.12),int(yy)),(int(x-yy*.12-ln*.12),int(yy+ln)),(190,210,245),1+int(a>.75),cv2.LINE_AA)
            im[y0:y1]=cv2.addWeighted(L,.42,im[y0:y1],.58,0)
        ff.stdin.write(im.tobytes())
    ff.stdin.close(); ff.wait()
