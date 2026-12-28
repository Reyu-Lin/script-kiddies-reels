from play import *
# the recycle bin restores what you delete, and judges you
def s():
    basement('#5a7a9a','#5a4a42'); warm(1.05); box(0,.3,0,6,2.0,1.0,mat('#8a5a38',.5,bump=3),.05); grp()
    with rig(0,-.1,1.0) as Bn:
        cyl(0,0,0,.95,2.0,mat('#c9d4dc',.35,0,.2),1.25,.05); [cyl(0,0,.35+i*.5,1.02+.07*i*1.0,.07,mat('#9aa8b4',.35,0,.3),1.03+.07*i) for i in range(4)]; grp(); tube([(1.25*math.cos(a),1.25*math.sin(a),2.0) for a in[i*6.283/24 for i in range(24)]],.08,mat('#e4ecf2',.3,0,.3),cyclic=True); grp(); f=Face(0,-1.22,1.25,1.1)
    grp(); F=[]
    for i,(c,n) in enumerate((('#f7f3ea',0),('#ffe08a',1),('#ff9ab8',2))):
        with rig(0,-.4,3.0) as p: box(0,0,0,1.0,.08,1.25,mat(c,.5),.04); [box(0,-.05,.25+k*.2,.7,.01,.06,'#8a93a5',0) for k in range(3)]; q=Face(0,-.07,.88,.4)
        F.append((p,q)); grp()
    return dict(Bn=Bn,f=f,F=F)
A=((.9,-19,5.4),(0,0,3.0),7.6)
def st(m='flat',look=(0,0),talk=0,fl=None,mode=None,shk=0):
    def g(v,c):
        c['Bn'].set(*(shake(v,.04) if shk and v<.5 else (0,0,0)),sz=1+.05*math.sin(v*10)*(talk and v<talk)); c['f'].set(look,m,(.25+.6*(int(v*9)%2)) if talk and v<talk else 0,blinks(v))
        for i,(p,q) in enumerate(c['F']):
            p.show(i==fl)
            if i==fl:
                if mode=='in': u=min(1,v/.55); p.set(-2.2*(1-u),0,1.6*4*u*(1-u)*.6+1.6*(1-u)-2.0*u*u,ry=300*u,k=1-.3*u); p.show(u<1)
                if mode=='out': u=min(1,v/.6); p.set(1.9*u*0+0,-.8*u,-2.0+(1.75+2.0)*ease(u),k=.7+.45*u,ry=8*math.sin(v*3))
                q.set((0,0),'fear' if mode=='in' else 'smile',.5 if mode=='in' else 0,blinks(v))
    return g
bb=lambda L,y=40:(lambda d,v,p:bubble(d,135,y,L,(135,y+len(L)*14+30),u=(v-.1)/(sum(map(len,L))*.045)))
sy=lambda n:(lambda m,t:blip(m,t+.1,n,170,.48,int(t*7)))
thr=lambda m,t:(m.put(edge(nz(.4,900,5000),.05,.1),t,.25),m.put(thud(130,.3,12),t+.55,1),popsfx(m,t+.02,400,.2))
B=[dict(d=2.0,cam=A,fn=st('flat',(-.6,.6),fl=0,mode='in',shk=0),cap=('DELETE: DIET_PLAN.TXT',),cy=96,sfx=thr),
 dict(d=2.1,cam=A,fn=st('smug',(0,0),1.3),draw=bb(['AGAIN?']),sfx=sy(2)),
 dict(d=1.8,cam=A,fn=st('flat',(-.6,.6),fl=1,mode='in'),cap=('DELETE: MY_NOVEL.DOC',),sfx=thr),
 dict(d=2.4,cam=A,fn=st('sad',(0,0),1.4),draw=bb(['IT WAS ONE PAGE.','I LIKED IT.']),sfx=sy(8)),
 dict(d=1.8,cam=A,fn=st('flat',(-.6,.6),fl=2,mode='in'),cap=('DELETE: LETTER_TO_ANNA.TXT',),sfx=thr),
 dict(d=1.9,cam=A,fn=st('mad',(0,0),1.2),draw=bb(['NO.']),sfx=sy(1)),
 dict(d=2.2,cam=A,fn=st('smile',(0,.8),fl=2,mode='out'),cap=('RESTORED. AND SENT.',),sfx=lambda m,t:(popsfx(m,t,300),ding(m,t+.6),m.put(edge(nz(.4,1200,7000),.05,.15),t+.9,.2))),
 dict(d=2.7,cam=((.5,-17,4.4),(0,0,2.6),5.2),fn=st('smug',(0,0),1.5),draw=bb(['30 YEARS I WAITED','FOR THIS.'],36),sfx=sy(8))]
Play('recycle',['YOUR RECYCLE BIN','READS EVERYTHING'],{},s,B,('oficina1',34,.17),hl=(1,),ty=26,tdur=1.95).go()
