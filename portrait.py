"""The present on the right, the summer in Miles's hand at left."""
from together import *
def portrait(w=2560):
 t=78.75
 s=init(w,round(t*24))
 cabin(t,-262,.18,3.9)
 glow(931,162,409,'ffdf64',.53)
 glow(1104,565,381,'dc2a65',.24)
 human(1,1105,280,1.38,-.33,.115,.14,.947,-.07,.68,.028,.34,.077,.16)
 human(0,706,435,1.39,-.283,.106,-.299,.862,.013,.51,.04,.435,.25,.16,flip=-1)
 reaching(474,607,2.91,-.66,.93,.65,.05)
 R(0,0,1280,720,G(10,354,694,529,'090422','1a0933f8','171139d7','19062d00'))
 with mask([-1,-1,589,-1,494,218,541,193,318,721,-1,721]):
  burst(92,603,.372,'fa326745',42)
  for j in range(9):
   x=36*sin(j*1.7)
   P([RED,CYN,Y][j%3]+'33',-25,197+41*j,434+x,92+41*j,-10,243+41*j)
 glow(149,513,378,'316bff',.34)
 dust(t,False,.83)
 glow(857,65,388,'ff9048',.19)
 photo(219,513,.386,-.169,False)
 with T(288,169,.524,-.102):
  title(0,0,1,1,0)
  L('fff1e8',2,-419,-182,-201,-182)
  L('fff1e8',2,201,-182,431,-182)
  txt(10,-168,'T W O   B E A T S',33,'ffde6f',303,'Barlow Condensed',-.11,align=.5)
 grade(s,7,.65,1.07,1.01)
 s.write_to_png('portrait.png')
if __name__=='__main__':portrait()
