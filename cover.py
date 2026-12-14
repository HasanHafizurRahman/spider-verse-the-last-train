# Composed in camera so the mask and reflection are rendered at thumbnail print resolution.
from night import *
def cover(w=2560):
 s=init(w,1)
 t=1/24
 towers(t,0,-.03)
 focus(3)
 p=lens(t)
 z=16.04
 cast(0,'hold',1169-24*z,369+66.8*z,z,.055,head=(-.55,.08,.015),lid=1,root=(0,-67,23),hands=(2,2),fl=961)
 lib.bindtex(10,None,0,0)
 glow(1251,69,447,'ff1359',.43)
 R(0,0,1280,720,G(-12,291,841,413,'0b0525','110932ef','1a0b36a7','0e102400'))
 for j in range(3):
  with T(-4,193+527*j,1,-.21):
   for g in range(13):
    x=550+219*sin(j*12+g*3.62);y=g*15
    P([RED,MAG,CYN,N][g%4]+'52',-65,y,x*.5,y-5,x,y+1,-42,y+7)
 glow(187,41,693,'155cff',.28);glow(1152,614,539,'00a8ff',.17)
 rainfield(.17,.55,1.1,.53,257)
 with T(354,312,.606,-.113):
  title(0,0,1,1,0)
  L('fff1e8',2,-407,-197,-244,-197)
  L('fff1e8',2,246,-197,415,-197)
  txt(0,-183,'ONE MORE SECOND',37,'ffde6f',422,'Barlow Condensed',-.11,align=.5)
 flare(778,446,.48,.3,'77f8ff')
 grade(s,6,.97,1.14,1.09)
 s.write_to_png('opening.png')
if __name__=='__main__':cover()
