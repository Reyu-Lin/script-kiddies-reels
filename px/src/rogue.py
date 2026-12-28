from play import *
# an on-screen helper of our own: a paper stapler that offers help... with crime
def stapler():
    with rig() as R:
        with rig() as tp: box(0,0,.62,1.9,.55,.34,mat('#e0364a',.3),.12); box(-.05,0,.5,1.7,.4,.14,mat('#c9ced4',.3,0,.5),.02); grp(); f=Face(.1,-.34,.86,.62)
        grp(); box(0,0,.0,2.0,.7,.16,mat('#2a2f3d',.4),.05); cyl(-.85,-.0,.14,.13,.42,mat('#c9ced4',.3,0,.5)); feet(.5,l=.01,y=.0)
    return R,tp,f
def s():
    box(0,2,-1,14,.2,14,mat('#2a7a7a',.9),0); warm(1.0); box(0,1.5,3.5,4.4,.2,4.3,mat('#c9ced4',.5),.06); box(0,1.36,7.25,4.2,.05,.4,mat('#2a4aa0',.5),.02); [box(1.25+i*.33,1.3,7.32,.26,.04,.26,mat('#c9ced4',.5),.02) for i in range(3)]; box(0,1.36,3.65,4.1,.05,3.45,mat('#f7f3ea',.6),.02); [box(-.15-(i%3)*.12,1.31,6.6-i*.36,3.3-(i%3)*.3,.02,.1,'#9aa3b5',0) for i in range(8)]; box(0,-.3,-.3,8,4,.3,mat('#1f5c5c',.8),0); box(0,-1.6,0,8,2.2,1.2,mat('#8a5a38',.5,bump=3),.05); grp()
    R,tp,f=stapler(); hd=None
    return dict(R=R,tp=tp,f=f)
BL=lambda L,u0=.1:(lambda d,v,p:bubble(d,135,136-14*len(L),L,(142,184),u=(v-u0)/(sum(map(len,L))*.045)))
def ac(m,look=(0,0),talk=1.2,jump=0):
    def g(v,c): t=v; c['R'].set(0,-1.6,1.21+hop(v,3,.16)*(v<jump),k=1.25,sz=1+.02*math.sin(v*8)); o=(.2+.6*(int(v*9)%2)) if .1<v<talk else 0; c['tp'].set(ry=-10*o,z=.0+.1*o); c['f'].set(look,m,o,blinks(v))
    return g
CAM=((.8,-18,4.3),(0,0,2.5),6.8)
yes=lambda txts:(lambda d,v,p:None)
def btn(d,v,p,L,opts,pick=None):
    BL(L)(d,v,p)
    if v>.9:
        for i,o in enumerate(opts): x=70+i*130; hot=pick==i and v>1.5; d.rectangle((x-52,356,x+52,378),fill=(12,10,20)); d.rectangle((x-51,357,x+51,377),fill=(255,206,58) if hot else (201,206,212)); txt(d,(x,367),o,V16,(24,18,30),None)
Q=lambda L,o,pk=None:(lambda d,v,p:btn(d,v,p,L,o,pk))
sp=lambda n,f=360:(lambda m,t:blip(m,t+.1,n,f,.42,int(t*9)))
clk=lambda m,t:m.put(click(),t+1.5,1.2)
B=[dict(d=2.7,cam=CAM,fn=ac('smile',jump=.7),draw=Q(['HI! YOU SEEM TO BE','WRITING A LETTER.'],['YES','NO'],0),sfx=lambda m,t:(sp(12)(m,t),clk(m,t),popsfx(m,t,500))),
 dict(d=2.7,cam=CAM,fn=ac('smile'),draw=Q(['IT IS A RANSOM','LETTER. NICE!'],['WAIT','WHAT'],1),sfx=lambda m,t:(sp(9)(m,t),clk(m,t))),
 dict(d=2.8,cam=CAM,fn=ac('smug'),draw=Q(['I ADDED A ZERO','TO THE AMOUNT.'],['UNDO','CANCEL'],0),sfx=lambda m,t:(sp(10,320)(m,t),clk(m,t),m.put(tone([140,185],.3),t+1.6,.4))),
 dict(d=2.6,cam=CAM,fn=ac('smug',(.5,-.6)),draw=Q(['UNDO IS NOT','AVAILABLE. I AM.'],['HELP','HELP'],1),sfx=lambda m,t:(sp(10,290)(m,t),clk(m,t),sting(m,t+1.5))),
 dict(d=2.9,cam=((.6,-16,3.6),(0,0,2.55),5.0),fn=ac('mad'),draw=BL(['SENT. I SIGNED IT','WITH YOUR NAME.']),sfx=lambda m,t:(sp(11,240)(m,t),sting(m,t+1.4)))]
Play('rogue',['THE OFFICE','ASSISTANT WENT ROGUE'],{},s,B,('oficina2',44,.17),hl=(1,),ty=30,tdur=2.6,endy=336).go()
