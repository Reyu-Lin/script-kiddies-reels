import sys,glob; from film import *
import soundfile as sf
sys.path.insert(0,'/tmp/sk/t3'); V='/home/claude/tts/am_michael_%d.wav'; F='/tmp/sk/t3/'
gap=[.12,.30,.18,.22,.18,.30,.22,0]; dur=[len(sf.read(V%i)[0])/24000 for i in range(8)]; T0=[]; t=.12
for d,g in zip(dur,gap): T0.append(t); t+=d+g
T=round(t+.55,2); print([round(x,2) for x in T0],T)
rd=lambda p:cv2.imread(p)[...,::-1]
def fit(im,w=1000,h=700,bg=(6,14,10)):  # nearest-neighbour fill of the screen
    s=max(w/im.shape[1],h/im.shape[0]); q=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_NEAREST); y=(q.shape[0]-h)//2; x=(q.shape[1]-w)//2; return q[y:y+h,x:x+w]
room=lambda n,k,z=1.0:(lambda im:fit(im[int(im.shape[0]*(1-1/z)/2):int(im.shape[0]*(1+1/z)/2),int(im.shape[1]*(1-1/z)/2):int(im.shape[1]*(1+1/z)/2)]))(rd(F+f'art/room/{n}_{k}.png'))
foot=lambda n,i,y,h:fit(rd(F+f'foot/{n}/{i:04d}.jpg')[y:y+h])
MP=rd(F+'foot/rev/0121.jpg')
def screen(t):
    a=[t-x for x in T0]; k=lambda n,q=5:int(t*q)%n
    if a[2]<-.1: return room('L1',k(9),1.05)
    if a[3]<-.1: 
        i=min(194,int(60+max(0,a[2])*42)); return foot('pc',i,960,756) if i<160 else room('L2',k(9),1.05)
    if a[4]<-.05: i=int(np.clip((a[3]+.1)/1.75*118,0,121)); return foot('rev',i,290,756)
    if a[5]<-.05: u=max(0,a[4]); return room(['L1','L2','L3','L4'][min(3,int(u/.66))],k(9),1.05)
    if a[6]<-.05: return room('H3',int(t*7)%18,1.05)
    if a[7]<-.05: u=np.clip(a[6]/2.4,0,1); return room('M3',k(9),1.05+.75*u)
    return room('L4',k(9),1.05)
CH=[["I MADE ANOTHER","TYCOON GAME"],["BUT HEAR ME OUT"],["IN THIS ONE,","EVERY PRODUCT","YOU LAUNCH","IS A CRIME"],["FOUR CRITICS","SCORE IT","OUT OF TEN"],["EARN ENOUGH,","AND YOU MOVE OUT","OF GRANDMA'S","BASEMENT"],["GET GREEDY,","AND THIS HAPPENS"],["OH, AND ONE OF","YOUR EMPLOYEES","MIGHT BE A COP"],["FULL GAME","AND FREE DEMO","ON ITCH.IO"]]
HI={'TYCOON','GAME','CRIME','TEN','BASEMENT','COP','ITCH.IO','FREE','DEMO','HEAR'}
caps=[]
for i,c in enumerate(CH):
    n=[len(x) for x in c]; s=T0[i]
    for j,x in enumerate(c): e=s+dur[i]*n[j]/sum(n); caps.append((s,e if j<len(c)-1 else (T0[i+1] if i<7 else T),x)); s=e
bg=sky(1080,1920,moon=None); M=np.clip(comp('mF.png',bg),0,255).astype(np.uint8); G=M.max(2); 
# screen rectangle = near-black area
x0,x1,y0,y1=[int(a) for a in sys.argv[2:6]]; w,h=x1-x0,y1-y0
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); u=(xx/w-.5)*2; v=(yy/h-.5)*2; r2=u*u+v*v; mx=((u*(1+.035*r2)/1.035+1)/2*999).astype(np.float32); my=((v*(1+.035*r2)/1.035+1)/2*699).astype(np.float32)
rm=np.zeros((h,w),np.float32); cv2.rectangle(rm,(0,0),(w-1,h-1),1.,-1); 
q=26; rm[:]=0; cv2.rectangle(rm,(q,0),(w-1-q,h-1),1.,-1); cv2.rectangle(rm,(0,q),(w-1,h-1-q),1.,-1); [cv2.circle(rm,c,q,1.,-1) for c in((q,q),(w-1-q,q),(q,h-1-q),(w-1-q,h-1-q))]; rm=cv2.GaussianBlur(rm,(0,0),1.2)[...,None]
vig=(1-.30*np.clip(r2/2,0,1)[...,None]); sl=np.where((np.arange(h)//2)%2==0,1.0,.86)[:,None,None]; glare=M[y0:y1,x0:x1].astype(np.float32)*.55
f0=ImageFont.truetype(FT,96); cc={}
def cap(s):
    if s in cc: return cc[s]
    P=Image.new('RGBA',(1080,190)); d=ImageDraw.Draw(P); ws=s.split(' '); sp=f0.getlength(' ')*1.05; x=(1080-sum(f0.getlength(a) for a in ws)-sp*(len(ws)-1))/2
    for a in ws: d.text((x,95),a,font=f0,fill=(255,206,50,255) if a.strip(",'") in HI else (255,255,255,255),stroke_width=8,stroke_fill=(14,10,24,255),anchor='lm'); x+=f0.getlength(a)+sp
    cc[s]=np.array(P).astype(np.float32); return cc[s]
def frame(t):
    s=cv2.remap(screen(t),mx,my,cv2.INTER_LINEAR).astype(np.float32); s=s*vig*sl*1.12; im=M.copy(); a=im[y0:y1,x0:x1].astype(np.float32); im[y0:y1,x0:x1]=np.clip(a*(1-rm)+(s+glare)*rm,0,255)
    g=cv2.GaussianBlur(cv2.resize(im[y0:y1,x0:x1],(w//8,h//8)),(0,0),9); mean=s.mean((0,1)); 
    glow=np.zeros((240,135,3),np.uint8); glow[y0//8-6:y0//8-6+g.shape[0]+12,max(0,x0//8-6):x1//8+6]=np.clip(mean*.55,0,255); glow=cv2.resize(cv2.GaussianBlur(glow,(0,0),10),(1080,1920)); glow[y0+4:y1-4,x0+4:x1-4]=0; im=cv2.add(im,(glow*.45).astype(np.uint8))
    u=t-T0[5]
    if -.05<u<gap[5]+dur[5]:
        c=np.array([255,40,40] if int(u*3.6)%2==0 else [40,90,255],np.float32)/255; wt=np.full((1920,1080,1),1,np.float32); wt[y0:y1,x0:x1]=.35; im=np.clip(im*(1-.45*wt)+im.mean(2,keepdims=True)*c*1.9*.45*wt+c*38*wt,0,255).astype(np.uint8)
    z=1+.07*t/T; A=np.float32([[z,0,540*(1-z)],[0,z,((y0+y1)/2)*(1-z)]]); im=cv2.warpAffine(im,A,(1080,1920),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for a,b,c in caps:
        if a<=t<b: q=cap(c); k=q[...,3:]/255; Y=1395; im[Y:Y+190]=im[Y:Y+190]*(1-k)+q[...,:3]*k; break
    return im
if sys.argv[1]=='still':
    for i,t in enumerate([.6,3.6,6.6,8.5,11.2,13.6,16.8]): cv2.imwrite(f'ts{i}.jpg',cv2.resize(frame(min(t,T-.1))[...,::-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    sys.exit()
from snd import *
m=Mix(T); m.music('sotano1',0,8,.42)
for i in range(8): a,sr=sf.read(V%i); a=np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a); m.voice(a,T0[i],1.05)
m.put(tone([1050,2100],.12,6),0,.25); m.put(static(.25)*.5,0,.25)
for j in range(4): m.put(key(),T0[2]+.5+j*.3,.5)
for j in range(4): m.put(tone([880*2**(j*3/12),1760*2**(j*3/12)],.35,6),T0[3]+.25+j*.4,.28)
for j in range(1,4): m.put(thud(110,.3,10),T0[4]+.66*j,.6); m.put(tone([660*1.2**j,1320*1.2**j],.3,6),T0[4]+.66*j,.2)
t=tt(2.3); m.put(edge(band(np.sin(PI2*np.cumsum(850+260*np.sin(PI2*1.3*t))/SR),300,3000),.1,.4),T0[5]-.05,.32); m.put(thud(50,1.,4),T0[6]+1.55,.8)
m.save('a_tyc.wav'); import subprocess; subprocess.run('ffmpeg -y -v error -i a_tyc.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 a_tyc_n.wav',shell=True,check=True)
ff=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i a_tyc_n.wav -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t {T} o_tycoon.mp4'.split(),stdin=subprocess.PIPE)
for f in range(int(T*30)): ff.stdin.write(frame(f/30).tobytes())
ff.stdin.close(); ff.wait()
