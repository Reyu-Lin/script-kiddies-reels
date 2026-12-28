from ad import *
def acts(t,i,v):
    return {'new':[dict(mood='smile',R=(150,15,20)),dict(mood='flat',look=(0,.8)),dict(mood='fear',look=(0,.8),wide=1.1),dict(mood='smile',look=(0,.8),L=(75,0,75),R=(75,0,75)),dict(mood='flat',look=(0,0),R=(100,-20,110)),dict(mood='smile',L=(160,20,10),R=(160,20,10),z=hop(t,3,.15)),dict(mood='smile',look=(0,0))][i]}
NEW=dict(top='#e07a3a',hair='#f0c04a',style='spike',skin='#f0c6a6',tie='#2f6d62')
Ad('problems',["My new job: I get paid to cause problems.","Today, a foreign ministry wants something from a university.","If I fail, someone tips off the police. That is the whole contract.","But look at the money.","So I said what any professional would say.","Yes.","Full game and free demo on itch dot io."],['PAID TO CAUSE','PROBLEMS'],(1,),{'new':(NEW,0,-.3,.35,0,1.2)},room('#3f6a5a','#6a4a38'),
  {1:('cli',0,12,560),2:('cli',10,8,560),3:('unit',60,24,350)},acts,('oficina3',8,.17),gaps=[.15,.15,.2,.25,.45,.25,0],sfx=lambda m,T:popsfx(m,T[5],500)).go()
