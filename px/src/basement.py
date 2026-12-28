from play import *
V=Voice('basement',["You live in grandma's basement. You are broke.","So you buy one old computer, and you write one terrible virus.","The internet reviews it. Four out of ten.","But it pays. So you get a second computer.","Then you hire people you should not trust.","One of them might be a cop.","Suddenly the basement is full, and grandma has questions.","Just keep the noise down, and never open the door.","Full game and free demo on itch dot io."],gap=[.1,.15,.35,.15,.15,.45,.35,.9,0])
T=V.t; TT=V.end+.5
def build():
    basement('#5b4a78','#5a4032'); warm(1.0)
    box(0,2.05,6.6,60,.1,.3,'#33285a',.02); tube([(0,0,9),(0,0,7.35)],.03,mat(INK)); cyl(0,0,7.0,.5,.4,mat('#e8a13a',.6,1.2),.18); point(0,-.4,6.7,120,'#ffd08a',.2); window(1.45,2.05,4.6,1.5,.9); box(-1.8,1.9,0,1.0,.8,.9,mat('#b98a5a',.8),.02); box(-1.75,1.9,.9,.8,.7,.6,mat('#c99a68',.8),.02); grp()
    G={}
    with rig(-1.25,.95,1.25) as a: box(0,.05,-1.25,1.8,1.2,1.3,mat('#6a4a78',.7),.04); deskpc(0,0,w=1.9,k=3.9)
    with rig(1.25,.95,1.25) as b: box(0,.05,-1.25,1.8,1.2,1.3,mat('#6a4a78',.7),.04); deskpc(0,0,w=1.9,k=3.9,scr='#6fd3ff')
    with rig(-1.35,1.5,4.75) as sh: shelf(0,.35,0,2.0,seed=5); [cash(-.6+i*.45,.2,.05,3+i) for i in range(1)]
    with rig(0,1.75,3.1) as neon: text('NO COPS',0,0,2.75,.75,mat('#ff4d9a',.4,3.5))
    S1,f1=c_server(0,1.3,1.6,k=.6); box(0,1.4,0,1.4,1.0,1.6,mat('#4a4260',.7),.04)
    grp(); disk=[]
    with rig(.62,-1.75,1.55) as fl:
        with at(k=2.2): floppy(0,0,0,'#e04d8a',rot=(80,0,8))
    grp(); cards=[]
    for i,(x,n) in enumerate(((-1.55,'4'),(-.52,'3'),(.52,'5'),(1.55,'4'))):
        with rig(x,-2.2,4.6+.12*(i%2)) as c: box(0,0,0,.86,.1,1.05,mat('#f7f3ea',.5),.06); box(0,-.06,.82,.86,.02,.2,mat('#d8392f',.5),.02); text(n,0,-.09,.42,.85,mat('#22303f',.5))
        cards.append(c); grp()
    dol=[]
    for i in range(10):
        with rig(-1.6+i*.36,-1.2-.1*(i%3),0) as c: cyl(0,0,0,.17,.05,mat('#ffcf3a',.3,.25,.4),rot=(90,0,0)); text('$',0,-.06,.02,.26,mat('#8a5a10',.5))
        dol.append(c)
    grp()
    kid=Actor(0,-1.0,0,**KID); red=Actor(1.55,-.55,0,**RED); mole=Actor(-1.55,-.55,0,top='#7a6a5a',leg='#4a4a5a',hair='#2a2018',style='mustache' if 0 else 'short',belly=1.1,skin='#e8b590'); gran=Actor(-1.0,-2.3,0,k=.98,**GRAN)
    with rig(-1.55,-.55,0) as hat: cyl(0,0,3.05,.95,.08,mat('#6a4a30',.7)); cyl(0,0,3.1,.62,.45,mat('#6a4a30',.7),.52,.08); cyl(0,0,3.12,.64,.12,mat('#2a2018',.7))
    grp()
    with rig() as rl: point(-2.0,-3,5.5,2600,'#ff2a2a',.3)
    with rig() as bl: point(2.0,-3,5.5,2600,'#2a5aff',.3)
    def upd(t):
        cam((.9,-19,4.7),(0,0,2.75),8.6-.5*ease(t/24)); al=t>T[7]+.9
        pop(a,t,T[1]+.45); pop(fl,t,T[1]+2.2); (t>T[2]) and fl.show(False)
        for i,c in enumerate(cards): t<T[3]+.2 and pop(c,t,T[2]+.1+.22*i); t>=T[3]+.2 and c.show(False)
        for i,c in enumerate(dol): u=(t-T[3]-.05-i*.05); c.show(0<u<1.0); c.set(0,0,2+5.2*u-6*u*u,rz=u*500)
        pop(b,t,T[3]+1.25); pop(sh,t,T[6]+.05); pop(neon,t,T[6]+.2); pop(S1,t,T[6]+.35); 
        if t>=T[6]+.35: lights(S1,t); f1.set((0,0),'smile',0,blinks(t,2))
        base_=dict(mood='smile',z=0)
        kf=dict(mood='sad',look=(0,-.3),L=(5,8,5),R=(5,8,5)) if t<T[1] else dict(mood='smile',look=(-.8,.1),L=(60,5,50),R=(60,5,50)) if t<T[1]+2.1 else dict(mood='smug',look=(.4,.2),R=(75,18,75)) if t<T[2] else dict(mood='fear',look=(0,1),L=(120,20,40),R=(120,20,40)) if t<T[3] else dict(mood='smile',L=(160,25,10),R=(160,25,10),z=hop(t,3,.15)) if t<T[4] else dict(mood='smile',look=(0,0),L=(20,30,30),R=(20,30,30)) if t<T[5] else dict(mood='fear',look=(-1,0)) if t<T[6] else dict(mood='fear',look=(-.6,-.4),L=(20,14,10),R=(20,14,10))
        red_=dict(mood='smile',look=(-.6,0),R=(150,20,40+20*math.sin(t*9))) if t<T[5] else dict(mood='flat',look=(-1,0)) if t<T[6] else dict(mood='fear',look=(-.8,0)); mo=dict(mood='smile',look=(.6,0)) if t<T[5] else dict(mood='fear' if int(t*2.4)%2 else 'smile',look=(-1 if int(t*2.4)%2 else 1,0)) if t<T[6] else dict(mood='smile',look=(.8,0))
        if al: kf=dict(mood='fear',wide=1.15,L=(135,20,40),R=(135,20,40),x=.05*math.sin(t*40)); red_=dict(kf,x=.05*math.cos(t*38)); mo=dict(mood='smug',look=(0,0))
        kid.set(t,seed=1,**kf); red.set(t,seed=2,**red_); mole.set(t,seed=3,**mo); red.root.show(t>=T[4]+.3); mole.root.show(t>=T[4]+.9); hat.show(t>=T[4]+.9)
        for A,t0 in((red,T[4]+.3),(mole,T[4]+.9)):
            v=t-t0
            if 0<=v<.5: A.root.set(sz=boing(v+.02,.3,2.6,6)*ease((v+.06)/.12))
        g=t-T[6]-1.55; gran.root.show(g>=0 and t<T[8]+9); up=-3.4*(1-ease(g/.35)); gran.set(t,z=up,mood='mad' if not al else 'fear',look=(.7,.4) if not al else (0,0),talk=.3<g<1.6,L=(75,30,-10+70),R=talkhands(t),seed=4,rz=12)
        f=int(t*5)%2; rl.show(al and f==0); bl.show(al and f==1)
    return upd
def lab(d,t,p):
    if t<T[1]-.05: title(d,['FREE DEMO','RUN A HACKER','CREW FROM','GRANDMA\'S','BASEMENT'],30,{0:YE})
    V.cap(d,t,352,skip=(8,))
def sound(m):
    V.put(m); m.music('sotano1',0,14,.2,T[7]+.8); m.music('tension',T[7]+.9,0,.3)
    for t,f in((T[1]+.45,260),(T[1]+2.2,420),(T[3]+1.25,280),(T[4]+.3,300),(T[4]+.9,240),(T[6]+.05,300),(T[6]+.2,360),(T[6]+.35,220)): popsfx(m,t,f)
    for i in range(4): popsfx(m,T[2]+.1+.22*i,500+60*i,.25)
    [m.put(tone([1900+120*i,2850+180*i],.18,16),T[3]+.05+i*.06,.22) for i in range(10)]; sting(m,T[5]+.9); m.put(thud(70,.4,9),T[6]+1.55,.9); knock(m,T[7]+.1); knock(m,T[7]+1.0); m.put(siren(TT-T[7]-1.0),T[7]+.95,.13)
ENDY[0]=316; import px; px.ENDT=round(TT-T[8],2)
if __name__=='__main__': main('basement',[Shot(round(TT*12)/12,build,lab)],sound,ws=.5)
