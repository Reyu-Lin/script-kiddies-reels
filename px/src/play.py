# Small stage language for dialogue films.
from toon import *
VO={'boss':150,'kid':300,'red':240,'gran':420,'cop':170,'cop2':200,'new':330}
PHONE=set()
class Play:
    """cast {id:(spec dict,x,y,z,rz,k)}; beats: dict(d, cam=id|(p,q,h), h, say=(id,[lines]), pose={id:kwargs or fn(v)->kwargs}, fn=callable(v,ctx), off='down'|'left'|'right' for a voice outside the frame, sfx=fn(m,t))"""
    def __init__(s,name,titl,cast,sett,beats,music=('oficina2',6,.16),ty=40,tdur=None,hl=(),endy=322,ws=.55):
        s.__dict__.update(locals()); b=0; s.t0=[]
        for q in beats:
            if 'say' in q: q['d']=round(max(q['d'],sum(map(len,q['say'][1]))*.045+1.0)*12)/12
            s.t0.append(b); b+=q['d']
        s.T=b
    def build(s):
        s.ctx=s.sett() or {}; s.A={i:Actor(x,y,z,r,k,**sp) for i,(sp,x,y,z,r,k) in s.cast.items()}; s.xyz={i:(x,y,z,k) for i,(sp,x,y,z,r,k) in s.cast.items()}
        s.HS={}
        for a in PHONE:
            x,y,z,k=s.xyz[a]; e=.1 if s.cast[a][0].get('hood') else 0; m_=mat('#e0364a' if a!='kid' else '#22262f',.35)
            with rig(x,y,z,0,k) as h: limb([(.73+e,-.55-e,2.42),(.87+e,-.6-e,2.76),(.77+e,-.55-e,3.12)],.105,m_); sph(.66+e,-.53-e,2.38,.19,m_); sph(.68+e,-.53-e,3.16,.19,m_)
            s.HS[a]=h; grp()
        def upd(t):
            i=[j for j in range(len(s.beats)) if t>=s.t0[j]-1e-6][-1]; q=s.beats[i]; v=t-s.t0[i]; sayer=q.get('say',(None,))[0]; n=sum(map(len,q['say'][1])) if sayer else 0; td=.1+n*.05; pts={}
            for a,A in s.A.items():
                kw=dict(mood='flat',look=(0,0),seed=len(a)*3+ord(a[0])); p=q.get('pose',{}).get(a,{}); p=p(v) if callable(p) else p
                if sayer==a: kw.update(talk=.1<v<td); v<td and kw.update(R=talkhands(t,ord(a[0])))
                elif sayer in s.xyz and abs(s.xyz[sayer][0]-s.xyz[a][0])>.3: kw.update(look=(max(-1,min(1,(s.xyz[sayer][0]-s.xyz[a][0])*.7)),0))
                kw.update(p); A.set(t,**kw); a in s.HS and (s.HS[a].show(kw.get('R',(0,))[0]==133),s.HS[a].set(kw.get('x',0),0,kw.get('z',0))); x,y,z,k=s.xyz[a]; pts[a]=(x+kw.get('x',0),y,z+3.05*k+kw.get('z',0))
            c=q.get('cam'); c=c(v) if callable(c) else c; h=q.get('h',5.2)
            if isinstance(c,str): x,y,z,k=s.xyz[c]; P=(x+.7,y-16,z+2.55*k+1.0); Q=(x,y,z+2.35*k-(q.get('dz',0)))
            else: P,Q,h=c
            cam(P,Q,h-.25*ease(v/q['d'])*q.get('push',1))
            if 'fn' in q: q['fn'](v,s.ctx)
            elif 'idle' in s.ctx: s.ctx['idle'](t,s.ctx)
            upd.pts=pts
        return upd
    def lab(s,d,t,p):
        i=[j for j in range(len(s.beats)) if t>=s.t0[j]-1e-6][-1]; q=s.beats[i]; v=t-s.t0[i]
        if s.titl and t<(s.tdur or s.beats[0]['d']): title(d,s.titl,s.ty,{k:YE for k in s.hl})
        if 'say' in q:
            a,L=q['say'][:2]; n=sum(map(len,L)); u=(v-.08)/(n*.045); hh=len(L)*14+9
            if v<.08: return
            if 'off' in q: o=q['off']; y=q.get('y',330); bubble(d,135,y,L,{'down':(135,y+hh+18),'left':(4,y+hh+14),'right':(266,y+hh+14),'up':(135,y-16)}[o],u=u)
            else: x,y=p[a]; y=max(y,60+hh); by=q.get('y',max(34,y-hh-16)); bubble(d,min(200,max(70,x)),by,L,(min(250,max(20,x)),min(by+hh+20,max(by+hh+8,y-3))),u=u)
        if 'cap' in q: tag(d,135,q.get('cy',36),*q['cap'],None,min(1,v/.5)) if len(q['cap'])>1 else tag(d,135,q.get('cy',36),q['cap'][0],None,None,min(1,v/.3))
        if 'draw' in q: q['draw'](d,v,p)
    def sound(s,m):
        n,ss,g=s.music; m.music(n,0,ss,g)
        for q,t in zip(s.beats,s.t0):
            if t: m.put(edge(nz(.1,400,3000),.02,.05),t-.04,.16)
            if 'say' in q: a=q['say'][0]; k=max(2,int(sum(map(len,q['say'][1]))*.045/.075)); blip(m,t+.1,k,VO.get(a,220),.42,int(t*10)+3)
            if 'sfx' in q: q['sfx'](m,t)
    def go(s): ENDY[0]=s.endy; main(s.name,[Shot(s.T,s.build,s.lab)],s.sound,ws=s.ws)
def knock(m,t,n=3,g=1.1): [m.put(thud(95,.16,22)+.6*np.resize(nz(.16,300,1500)*ex(.16,40),len(tt(.16))),t+i*.17,g) for i in range(n)]
def sting(m,t): m.put(tone([110,165,220],.9,3),t,.6); m.put(thud(55,.7,5),t,1)
def ding(m,t): m.put(bell(.9),t,.6)
def bookprop(c='#b5473c'):
    "open book held in front of the chest"
    [box(e*.28,0,0,.54,.06,.72,mat(c,.6),.02,(0,0,e*-14)) for e in(-1,1)]
def door(x,y,z=0,c='#7a4d2e',w=2.6,h=5.2):
    box(x,y,z,w+.5,.1,h+.25,'#3a2a22',.03); box(x,y-.08,z,w,.1,h,mat(c,.5,bump=3),.03); [box(x,y-.14,z+.5+i*2.4,w*.7,.04,1.8,mat('#8f5d38',.5),.04) for i in range(2)]; sph(x+w*.4,y-.25,z+2.5,.14,mat('#e0b040',.3,0,.6)); sph(x,y-.16,z+3.9,.09,mat('#c9ced4',.3,0,.6))
def deskpc(x,y,z=0,scr='#5dff9a',k=4.6,w=2.4):
    box(x,y,z+1.35,w,1.4,.12,mat('#8a5a38',.5,bump=3),.03); [box(x+e*(w/2-.15),y,z,.16,1.2,1.35,'#6a4228',.02) for e in(-1,1)]
    with at(x,y+.15,z+1.47,0,k*.62): crt(scr,1.4)
    with at(x,y-.45,z+1.47,0,k*.55): keyb()
# ---- narrated films
from say import say
CAPF=ImageFont.truetype('/home/claude/px/jersey-10.ttf',38)
class Voice:
    def __init__(s,name,lines,t0=.15,gap=.14,**k):
        s.lines=lines; s.w=say(name,lines,**k); s.t=[]; t=t0
        for p,d in s.w: s.t.append(t); t+=d+(gap if not isinstance(gap,(list,tuple)) else gap[len(s.t)-1])
        s.end=t
    def chunks(s,i,n=15):
        o=[]; c=''
        for w in s.lines[i].upper().replace(' DOT IO','.IO').replace('P O V','POV').replace('F B I','FBI').replace('C D','CD').split():
            if c and len(c)+1+len(w)>n: o.append(c); c=w
            else: c=(c+' '+w).strip()
        return o+[c]
    def cap(s,d,t,y=300,skip=()):
        for i,(a,(p,D)) in enumerate(zip(s.t,s.w)):
            if a<=t<a+D+.12 and i not in skip:
                ch=s.chunks(i); L=sum(map(len,ch)); u=(t-a)/D*L; k=0
                for c in ch:
                    if u<k+len(c) or c is ch[-1]: break
                    k+=len(c)
                f=CAPF; w=d.textlength(c,font=f); pop=max(0,1-(u-k)/2.5); txt(d,(W/2,y-round(3*pop)),c.rstrip('.,'),f,YE if any(q.isdigit() for q in c) else WH,ow=2)
    def put(s,m,g=1.):
        from snd import load
        for a,(p,D) in zip(s.t,s.w): m.voice(load(p),a,g)
def pop(r,t,t0,z=0,**k):
    "make a rig appear with a springy pop at t0"
    v=t-t0; r.show(v>=0)
    if v>=0: q=boing(v+.02,.35,2.6,6)*ease((v+.06)/.12); r.set(sz=q,sx=max(.05,2-q) if v>.1 else q,sy=1,**k)
def popsfx(m,t,f=300,g=.45): q=tt(.12); m.put(edge(np.sin(PI2*np.cumsum(np.linspace(f,f*2.4,len(q)))/44100),.005,.04),t,g); m.put(thud(110,.12,22),t,.5)
