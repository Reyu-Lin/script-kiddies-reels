# narrated ad: a character below, REAL captures of the game above
from play import *
FD='/tmp/sk/t3/foot'; IMG={}
def shot(folder,i,y0=400,h=700):
    k=(folder,i)
    if k not in IMG: IMG[k]=cv2.imread(f'{FD}/{folder}/{i:04d}.jpg')[...,::-1]
    return IMG[k][y0:y0+h]
class Ad:
    """segs: {line: (folder, first frame, frames per second, y0)}; acts(t,line,v)->{actor:pose}"""
    def __init__(s,name,lines,titl,hl,cast,sett,segs,acts,music,gaps=.15,sfx=None,bub=None,ty=22,capy=252,voice='am_michael',speed=1.08):
        import px; s.__dict__.update(locals()); s.V=Voice(name,lines,gap=gaps if isinstance(gaps,(list,tuple)) else [gaps]*(len(lines)-1)+[0],voice=voice,speed=speed); s.T=s.V.t; s.TT=round((s.V.end+.4)*12)/12; ENDY[0]=318; px.ENDT=round(s.TT-s.T[-1],2); POST[0]=s.post
    def line(s,t): return max(j for j in range(len(s.T)) if t>=s.T[j]-.06 or j==0)
    def build(s):
        s.ctx=s.sett() or {}; A={i:Actor(x,y,z,r,k,**sp) for i,(sp,x,y,z,r,k) in s.cast.items()}
        def upd(t):
            i=s.line(t); v=t-s.T[i]; P=s.acts(t,i,v); cam(*(((.9,-19,4.6),(0,0,4.55),8.2) if i in s.segs else ((.8,-17,4.2),(0,0,3.05),6.5-.25*ease(v/2))))
            for a,o in A.items(): p=dict(mood='smile',look=(0,0),seed=ord(a[0])); q=P.get(a,{}); o.root.show(not q.get('hide',False)); q={k:w for k,w in q.items() if k!='hide'}; p.update(q); o.set(t,**p)
            if 'fn' in s.ctx: s.ctx['fn'](t,i,v)
        return upd
    def post(s,f,t):
        i=s.line(t)
        if i in s.segs:
            fo,a,fps,y0=s.segs[i]; v=t-s.T[i]; g=shot(fo,min(a+int(v*fps),len(os.listdir(f'{FD}/{fo}'))-1),y0); u=ease(min(1,v/.22)) if i-1 not in s.segs else 1; h=int(700*u); 
            if h>8: f=f.copy(); y=246; k=int(646*h/700); f[y-12:y+k+12,30:1050]=(255,206,58); g=cv2.resize(g,(996,646),interpolation=cv2.INTER_AREA); f[y:y+k,42:1038]=g[:k]
        return f
    def lab(s,d,t,p):
        if t<s.T[1]-.05: title(d,s.titl,s.ty,{k:YE for k in s.hl})
        s.V.cap(d,t,s.capy if s.line(t) in s.segs else 350,skip=(len(s.lines)-1,)); s.bub and s.bub(d,t,s)
    def sound(s,m):
        s.V.put(m); n,ss,g=s.music; m.music(n,0,ss,g)
        for i in s.segs: i-1 not in s.segs and popsfx(m,s.T[i],420,.3)
        s.sfx and s.sfx(m,s.T)
    def go(s): main(s.name,[Shot(s.TT,s.build,s.lab)],s.sound,ws=.5)
def room(wall='#5b4a78',floor='#5a4032',extra=None):
    def f(): basement(wall,floor); warm(1.05); return (extra() if extra else None) or {}
    return f
