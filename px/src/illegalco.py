from ad import *
def ex(): box(0,-1.5,0,4.2,1.1,1.5,mat('#6a3f22',.4,bump=3),.05); return {}
def acts(t,i,v):
    return {'boss':[dict(mood='smile',R=(80,10,60),L=(10,14,10)),dict(mood='flat',look=(.8,0)),dict(mood='smug',L=(75,0,75),R=(75,0,75)),dict(mood='smug',look=(0,.8),R=(140,14,30)),dict(mood='smile',look=(0,.8),R=(20,14,10)),dict(mood='sad',look=(0,.8),R=(110,-10,90)),dict(mood='fear' if v<2 else 'smug',look=(0,0) if v<2 else (.9,0),R=(20,14,10) if v<2.2 else (95,45,0)),dict(mood='smug',look=(0,0),L=(75,0,75),R=(75,0,75))][i],
        'new':dict(hide=i<6 or v<1.9,x=0,mood='fear' if i==6 else 'smile',look=(-.8,0),wide=1.15,z=-2.4*(1-ease((v-1.9)/.25)) if i==6 else 0)}
NEW=dict(top='#e07a3a',hair='#f0c04a',style='spike',skin='#f0c6a6')
Ad('illegalco',["I made a game where you start a company.","There is just one problem.","The company is illegal.","You pick a target, you pick a trick, and you launch it like a product.","Then critics review it. Yes. Crimes get reviews.","You pay rent. You pay salaries. You pretend this is normal.","And when the police get close, you do what every boss does. You blame the intern.","Full game and free demo on itch dot io."],['I MADE A GAME','ABOUT A COMPANY'],(1,),{'boss':(BOSS,-.3,-.2,.35,0,1.15),'new':(NEW,1.45,-.4,.2,-10,.95)},room('#4f6a78','#6a4a38',ex),
  {3:('pc',52,14,1130),4:('rev',30,24,280),5:('unit',0,30,350)},acts,('local1',10,.17),sfx=lambda m,T:(sting(m,T[2]+.1),m.put(siren(1.8),T[6],.1),popsfx(m,T[6]+1.9,300))).go()
