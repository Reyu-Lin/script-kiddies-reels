from play import *
V=Voice('worstsec',["In this game, your worst hacker runs security.","This is Gary. Gary is security.","A cable was in his way.","A light was blinking, so he covered it.","Someone knocked, so he let them in.","Now it is very quiet. Gary did a great job.","Full game and free demo on itch dot io."],gap=[.2,.35,1.3,1.1,1.5,.6,0])
T=V.t; TT=round((V.end+.4)*12)/12
def build():
    basement('#5a6a9a','#5a4a42'); warm(1.05); S1,f1=c_server(-1.5,1.0,0,k=.86); door(2.0,2.0,0,'#c8642f',w=1.7,h=4.4); grp(); socket(.45,2.05,.6); grp()
    with rig() as cb: tube([(-.6,1.2,.3),(-.2,.6,.12),(.2,.4,.12),(.45,1.6,1.3)],.09,mat(INK,.6)); 
    grp()
    with rig() as cb2: tube([(-.6,1.2,.3),(-.2,.3,.1),(.5,-.2,.1),(1.1,-.6,.1)],.09,mat(INK,.6)); 
    grp()
    with rig(-.93,-.12,3.56) as tape: box(0,0,0,.75,.06,.42,mat('#f1ece0',.6),.01)
    grp(); G=Actor(0,-1.2,0,k=.98,top='#c9a56a',leg='#6a5a3a',hair='#6a4a2a',cap='#8a6a3a',badge_=True,belly=1.15,skin='#f0c6a6'); C=Actor(0,-.7,0,k=.95,**COP); C2=Actor(0,-.5,0,k=.95,**dict(COP,hair='#1b1512',skin='#c98d63'))
    def upd(t):
        i=max(j for j in range(7) if t>=T[j]-.05 or j==0); v=t-T[i]; cam((.9,-19,4.6),(0,0,2.75),7.6-.3*ease(t/18)); out=t>T[2]+1.35; cov=t>T[3]+1.75
        lights(S1,t,not out); S1.pw.show(True); f1.set((.6,-.2),'smile' if not out else 'sad',0,out or blinks(t)); cb.show(not out); cb2.show(out); tape.show(cov)
        a=T[2]; p=dict(mood='smile',look=(0,0)); x=.55
        if i==1: p.update(R=(150,15,20),L=(10,14,10))
        if i>=2 and t<T[3]-.1: x=.55; p.update(mood='flat' if t<a+1.3 else 'smile',look=(0,-1) if t<a+1.4 else (0,0),z=0,walk=0,lean=0,L=(10,16,10),R=(10,16,10)); d=t-a-1.2; p.update(z=hop(max(0,d),2,.3)*(0<d<.5))
        if i==3: u=ease(seg(t,T[3],T[3]+.7)); x=.55-1.15*u; p.update(mood='smile',look=(-.6,.8),walk=4 if u<1 else 0,L=(160,8,8) if u>=1 else (10,14,10))
        if i==4: u=ease(seg(t,T[4]+.1,T[4]+.9)); x=-.6+1.3*u; p.update(look=(.9,0),walk=4 if u<1 else 0,R=(80,30,20) if u>=1 else (10,14,10))
        if i>=5: x=.0; p.update(mood='smug',L=(20,30,40),R=(20,30,40))
        G.set(t,x=x/.98,seed=3,**p)
        e=T[4]+1.9
        for c,x0,x1,k in((C,3.6,1.45,0),(C2,3.9,-1.35,1)): u=ease(seg(t,e+k*.25,e+.9+k*.25)); c.root.show(u>0); c.set(t,x=(x0+(x1-x0)*u)/.95,y=0 if not k else 1.0,mood='mad' if t<T[5]+.4 else 'smug',look=(-.8 if not k else .8,-.1),walk=4 if u<1 else 0,L=(20,14,20),R=(20,14,20),seed=5+k)
        upd.pts={}
    return upd
def lab(d,t,p):
    if t<T[1]-.05: title(d,['WORST HACKER','= SECURITY'],30,{1:YE})
    V.cap(d,t,350,skip=(6,))
def sound(m):
    V.put(m); m.music('oficina1',0,24,.16,T[4]+1.8); m.music('tension',T[4]+1.8,6,.16); a=T[2]+1.3; m.put(click(),a,1.3); m.put(thud(120,.2,14),a,1); q=tt(.9); m.put(edge(np.sin(PI2*np.cumsum(330*np.exp(-q*3.2))/44100),.01,.1),a+.05,.45); m.put(edge(nz(.25,1800,7000),.02,.05),T[3]+1.7,.35); knock(m,max(0,T[4]-.6)); m.put(edge(nz(.4,200,900)*(np.sin(PI2*11*tt(.4))>0),.02,.1),T[4]+1.5,.3); [m.put(thud(95,.15,18),T[4]+2+i*.24,.8) for i in range(6)]; sting(m,T[5]+.1)
import px; ENDY[0]=318; px.ENDT=round(TT-T[6],2)
if __name__=='__main__': main('worstsec',[Shot(TT,build,lab)],sound,ws=.5)
