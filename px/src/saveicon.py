from play import *
def s():
    basement('#d9b48a','#8a6a4a'); warm(1.05); shelf(-1.0,1.95,4.9,2.2,seed=6); plant(2.1,1.4,0,4); box(0,.2,0,4.6,1.3,1.5,mat('#6a8a9a',.5),.06); box(1.3,.1,1.5,1.5,1.0,.12,mat('#c9ced4',.3,0,.4),.03); box(1.3,.5,1.62,1.5,.08,1.0,mat('#c9ced4',.3,0,.4),.03); box(1.3,.45,1.68,1.36,.03,.86,mat('#8fc4ff',.3,1),.01); grp()
    F,f=c_floppy(-1.05,-.35,1.5,k=.78); K=None
    return dict(F=F,f=f,idle=lambda t,c:f.set((.6,.2),'smile',0,blinks(t)))
def fl(m='smile',look=(.7,.4),o=0,jump=0,**k):
    def g(v,c): c['F'].set(0,0,hop(v,3,.18)*(v<jump),**({a:(b(v) if callable(b) else b) for a,b in k.items()})); c['f'].set(look,m,o*(.3+.6*(int(v*8)%2)) if o else 0,blinks(v,1))
    return g
A=((.9,-19,4.4),(0,0,2.75),7.6); FC=((-.5,-17,3.6),(-1.05,0,2.45),4.6)
fs=lambda L,y=70,x=78:(lambda d,v,p:bubble(d,x,y,L,(x-6,y+len(L)*14+30),u=(v-.1)/(sum(map(len,L))*.045)))
sn=lambda n,f=330:(lambda m,t:blip(m,t+.1,n,f,.4,int(t*7)))
B=[dict(d=2.5,cam=A,say=('zoe',['COOL! YOU 3D PRINTED','THE SAVE ICON!']),y=62,fn=fl('smile',jump=0),pose={'zoe':lambda v:dict(mood='smile',look=(-.8,-.2),L=(95,-10,20),wide=1.05)},sfx=lambda m,t:popsfx(m,t+.1,500)),
 dict(d=1.7,cam=FC,fn=fl('fear',(0,0)),sfx=lambda m,t:(m.put(thud(60,.6,6),t+.1,1),m.put(edge(tone([330,262],.7),.02,.3),t+.3,.25))),
 dict(d=2.4,cam=FC,fn=fl('mad',(.8,.3),1),draw=fs(['I HELD ENTIRE','VIDEO GAMES.'],48,135),sfx=sn(9)),
 dict(d=2.2,cam=A,say=('zoe',['HOW MUCH IS','1.44 MB?']),y=70,fn=fl('mad'),pose={'zoe':dict(mood='flat',look=(-.8,-.2))}),
 dict(d=2.4,cam=A,say=('zoe',['LIKE... HALF','A SELFIE?']),y=70,fn=lambda v,c:fl('mad' if v<1.4 else 'sad',(.8,.3) if v<1.4 else (0,-1))(v,c),pose={'zoe':dict(mood='smile',look=(0,.6),R=(100,-10,100))}),
 dict(d=2.0,cam=FC,fn=fl('sad',(0,-1),1),draw=fs(['...A THIRD.'],70,135),sfx=sn(5,280)),
 dict(d=2.4,cam=A,say=('zoe',['CAN I KEEP YOU?']),y=70,fn=lambda v,c:fl('sad' if v<1.2 else 'smile',(.8,.4))(v,c),pose={'zoe':dict(mood='smile',look=(-.8,-.2),L=(80,-10,20))}),
 dict(d=2.6,cam=((-.4,-17,3.8),(-.5,0,2.6),5.4),fn=fl('smile',(0,0),jump=2.4),draw=fs(['SAVED.'],62,110),pose={'zoe':lambda v:dict(x=-1.0*ease(v/.4),mood='smile',look=(-.6,-.2),L=(70,-20,30))},sfx=lambda m,t:(ding(m,t+.3),sn(3)(m,t)))]
VO['zoe']=390
Play('saveicon',['A KID MEETS','A FLOPPY DISK'],{'zoe':(dict(top='#e04d8a',leg='#4a5a9a',hair='#5a3018',style='long',skin='#e8b590'),1.35,-1.35,0,-14,.88)},s,B,('sotano3',30,.15),hl=(1,),ty=26,tdur=2.4).go()
