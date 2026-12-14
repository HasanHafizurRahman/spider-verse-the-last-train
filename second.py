"""A stationary world through the glass. Real time runs only on the warm side."""
from dive import *
from night import wash
def outer_view(t):
 u=(t-33)/3;v=sm(u)
 # Project the carriage from a locked instant. A slight track right changes parallax.
 with T(719-67*u,366-20*u,.954+.154*u,-.035+.047*u):
  d.c.translate(-640,-353)
  abyssline(19,.66)
  cast(1,'swan',922,239,.43,-.35,hands=(0,1))
  rain(.483,1.7,.216);bits(.947,.967)
  for j in range(29):
   x=(j*346.671)%1440-100-41*v;y=(j*713.51+738*sin(7*j))%630+34
   z=1.41+8.01*sin(218*j)**10
   E(x,y,z,z*1.13,rad(x-z*.2,y-z*.38,z*1.43,'b8f6ffae','14246870','d7fdffa5'),WH+'62',.67)
   E(x-z*.35,y-z*.41,z*.19,z*.28,'edfdffd8')
 R(0,0,1280,720,G(0,480,1190,170,'640922dd','13062102','3e178521','0965acc7'))
 for j in range(5):
  x=71-123*v+j*245
  P('ffeeb420',x-88,730,x+179,-1,x+227,-1,x+91,730)
  L('fffbdc55',2,x-65,730,x+191,0)
 # foreground fitted subway window
 with T(733-196*v,338,1.02+.28*v,.047-.061*u):
  for k in (-1,1):
   with T(0,0,k,0,1):
    D('M-25 -270 L406 -270 Q463 -270 463 -208 L463 183 Q463 246 411 246 L-25 246 -25 524 1004 514 1010 -531 -25 -518Z',H(448,710,N,'91384b','f69658','622037'),N,8)
    for w,a,c in [(9,9,'0c1124'),(4,14,'ffd18b'),(6,20,'642545'),(1.5,24,'ffe1c5')]:
     with T(s=1+a*.002,sy=1+a*.0038):I('M0 -270 L406 -270 Q463 -270 463 -208 L463 183 Q463 246 411 246 L0 246',w,c)
    chrome(553,42)
    for j in range(9):E(510,51*j-230,4,4,'ffd686',N,1.5)
   R(-649,292,1298,170,V(297,434,N,'d44639','57113b'),N,6,22)
   L('ffb37e',4,-624,308,640,308)
 with T(-26,0):
  cast(0,'stand',39-86*v,551+43*v,3.1+.78*v,.09,spin=(2.66-.24*v,.04,0),head=(.31,-.1,.09),hot=.3)
 glow(10,191,378,'f88148',.46)
 dust(t,False,.49)
 letter(738,136,'One second',266,(t-33.39)*4,Y,-1)
 letter(792,225,'out there.',241,(t-34.24)*4,Y,-1)
 clock(766,579,1,1.16)
def arrive(t):
 if t<33:
  travel(t)
  if t>=31.47:letter(207,155,'What about them?',376,(t-31.49)*3.6)
 elif t<36:outer_view(t)
 elif t<39.25:
  family(t)
  if t>36.1:letter(172,158,'In here?',195,(t-36.126)*4.68,Y,1)
  if t>37.38:letter(136,247,'A whole train ride.',394,(t-37.36)*3,Y,1)
 elif t<47.34:family(t)
 elif t<48.75:
  # The gold emblem on the headphones resolves into a pair of knocks.
  u=(t-47.34)/1.41
  cabin(t,70,-.1,7)
  human(1,835+59*sm(u),350+90*sm(u),2.01+.497*u,-1.08+.31*u,.13-.19*u,.019,blink(u,.41),.26,.32+.25*u,.018,.22,0,.082,0)
  for v in (47.66,48.14):
   q=t-v
   if 0<q<.41:
    tapfx(1004+97*u,367+91*sm(u),q,Y)
    glow(1004+97*u,367+91*sm(u),118,Y,.57*exp(-q*7))
  glow(274,409,371,'fb8468',.33);halation(t,.14)
 else:family(t)
