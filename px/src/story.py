# narrated story films: each line of voice shows one set; sets stand 20 units apart
from play import *
from trojan_v import virus
class Story:
    """sets: list of functions(x) -> upd(t,i,v); show: set index per line; cams: optional {line:(dz,h)}"""
    def __init__(s,name,titl,hl,lines,sets,show,music,gaps=.18,cams={},sfx=None,lab2=None,ty=26,capy=352,walls=None):
        import px; s.__dict__.update(locals()); s.V=Voice(name,lines,gap=gaps if isinstance(gaps,(list,tuple)) else [gaps]*(len(lines)-1)+[0]); s.T=s.V.t; s.TT=round((s.V.end+.4)*12)/12; ENDY[0]=318; px.ENDT=round(s.TT-s.T[-1],2)
    def line(s,t): return max(j for j in range(len(s.T)) if t>=s.T[j]-.06 or j==0)
    def build(s):
        U=[]; W_=s.walls or ['#5b4a78']*9
        for k,f in enumerate(s.sets):
            x=20*k; box(x,2.2,-1,18,.2,16,mat(W_[k],.9,bump=2),0); box(x,0,-1.1,18,12,1.1,mat('#5a4032',.7,bump=3),0); box(x,2.06,0,18,.1,.3,'#3a2a22',.01); warm(1.05,x); grp(); U.append(f(x)); grp()
        def upd(t):
            i=s.line(t); v=t-s.T[i]; k=s.show[i]; z,h=s.cams.get(i,(2.95,7.0)); cam((20*k+.9,-18,z+1.5),(20*k,0,z),h-.25*ease(v/3)); U[k](t,i,v)
        return upd
    def lab(s,d,t,p):
        if t<s.T[1]-.05: title(d,s.titl,s.ty,{k:YE for k in s.hl})
        s.V.cap(d,t,s.capy,skip=(len(s.lines)-1,)); s.lab2 and s.lab2(d,t,s.line(t),t-s.T[s.line(t)])
    def sound(s,m):
        s.V.put(m); [m.music(*a) for a in (s.music if isinstance(s.music,list) else [s.music])]; [m.put(edge(nz(.1,400,3000),.02,.05),s.T[i]-.04,.14) for i in range(1,len(s.T)) if s.show[i]!=s.show[i-1]]; s.sfx and s.sfx(m,s.T)
    def go(s): main(s.name,[Shot(s.TT,s.build,s.lab)],s.sound,ws=.5)
def act(x,spec,y=-.5,z=0,r=0,k=1.05): return Actor(x,y,z,r,k,**spec)
def cap2(**rows):
    "l3=('LINE','LINE2') labels per line"
    def f(d,t,i,v):
        q=rows.get(f'l{i}'); q and v>.25 and tag(d,135,80 if i==0 else 34,q[0],q[1] if len(q)>1 else None,None,seg(v,.25,.8))
    return f
