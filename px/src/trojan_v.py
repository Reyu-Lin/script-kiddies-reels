from toon import *
def virus(k=1,c='#b04de0'):
    sph(0,0,.62,.5,mat(c,.45)); 
    for a in range(0,360,45): x,z=math.cos(math.radians(a)),math.sin(math.radians(a)); limb([(x*.45,.05,.62+z*.45),(x*.68,.05,.62+z*.68)],.05,mat(c,.45)); sph(x*.72,.05,.62+z*.72,.1,mat(c,.45))
    grp(); return Face(0,-.46,.66,.62)
