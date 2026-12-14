import ink as d
from ink import *
N='090620'; B='161637';Y='ffcf4e';CYN='4efafa';WH='fff9ed';RED='ff1239';MAG='ff2788';PUR='642c93'
skin=['12132b','fff7e9','ff3533']
def logo(s,k):
 with T(0,54,s):
  co=RED if k==0 else '0aacbe'
  if not k:
   E(0,3,65,43,None,'c20232',4)
   I('M-63 23 Q-37 66 26 44 M49 -29 Q21 -50 -11 -40',2.8,RED)
   for x,y in [(-35,38),(18,35),(48,10),(-57,-23),(-23,-33)]:
    P(RED,x,y,x+2,y+22,x+4,y+2)
    E(x+5,y+9,1.4,2,RED)
   D('M0 -21 L9 -12 6 -5 13 8 0 28 -13 8 -6 -5 -9 -12Z',co)
   for sign in [-1,1]:
    with T(s=sign,sy=1):
     P(co,5,-5,16,-21,9,-46,25,-17,11,1,43,-13,33,-32,53,-9,15,5,47,6,48,34,40,12,10,11,26,23,20,43,18,24,6,14)
  else:
   for i in range(8):
    with T(a=tau*i/8):
     D('M0 0 Q-20 -25 0 -44 Q18 -24 0 0',co,N,.7)
     D('M0 -6 Q-9 -20 0 -34 Q10 -19 0 -6','0f3a67')
   E(0,0,12,14,Y,N,1)
