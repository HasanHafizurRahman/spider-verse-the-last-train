"""Miles at nine. Everything in the summer sequence lives inside the photograph."""
from beats import *
import cairo as C
blue='065184'
paper='ffefc9'
def courtplate():
 R(0,0,1830,876,V(0,815,'007da2','18bad0','bcf7de','fff4a8'))
 r=random.Random(395)
 for j in range(16):
  x=r.random()*1820;y=r.uniform(88,465)
  for i in range(8):
   a=x+r.uniform(-200,179);w=r.uniform(15,112)
   E(a,y-w*.25,w,w*.51,'faffcc',None)
  L('fcfccef5',5,x-210,y+32,x+189,y+32)
 for l in range(2):
  x=0
  while x<1844:
   w=r.uniform(71,189)
   y=r.uniform(257+l*132,535+l*107)
   a=r.choice(['276887','377b8a','4878a4'] if l==0 else ['263f63','203f6b','9c4253'])
   b=r.choice(['7bd9cf','8cd2b8','ffc68b'] if l==0 else ['ed8250','ed6251','eca43b'])
   R(x,y,w,942,b,a,3);R(x,y,w*.19,912,a)
   R(x-7,y-15,w+14,16,a);R(x-7,y-16,w+14,4,paper)
   if r.random()<.4:tank(x+w*.67,y-14,.76,a,'ffd363')
   for j in range(7):
    for k in range(4):
     X=x+w*(.27+.183*k);Y1=y+j*53+17
     R(X,Y1,w*.119,36,a)
     R(X+1,Y1+2,w*.055,r.uniform(4,26),'ffef9c')
     R(X-2,Y1+35,w*.133,4,paper)
     if j%2:L(a,2,X-w*.12,Y1+41,X+w*.16,Y1+41,X+w*.16,Y1+23)
   x+=w
  if l==0:R(0,0,1830,891,'85c8c537')
 for j in range(67):
  x=r.uniform(0,1820);y=r.uniform(607,772)
  for i in range(30):
   X=x+r.uniform(-66,54);a=y+abs(x-X)*.6+r.uniform(-52,58)
   E(X,a,r.uniform(9,33),r.uniform(9,28),['96cc5c','fed43b','61b175','097571','024f65'][int(clamp((a-y+51)/128)*4)])
 for h in (82,97,125):Q('123444c4',3,-50,h,453,h+168,1920,0)
def court(t,pan=0,h=0,blur=True):
 R(0,0,1280,720,'007da2')
 layer('july',-246-pan,h-40,1820,885,courtplate,.91)
 for j in range(2):
  for k in range(-7,18):
   x=k*94+pan*.36
   L('11314e97',3.3,x,4,x+(-1)**j*696,734)
   L('c4fad093',1.1,x+2,1,x+2+(-1)**j*696,734)
 for x in [226+pan*.43,999+pan*.43]:
  R(x,-10,36,910,H(x,x+36,'1d2550','f3d6a4','326481','163155'))
  for k in range(5):R(x-4,125*k+148,43,8,'20454c',N,2)
 glow(829,74,352,'fff3a4',.62)
 if blur:focus(2.66)
@lru_cache(maxsize=2)
def printplate(scale):
 old=d.c,d.size,d.t
 p=init(1920,1464)
 # fixed instant, independent of all dialogue
 court(0,92)
 with T(634,338):
  burst(0,-87,1,'fff09996',23)
  human(1,140,9,1.25,-.33,.041,.246,.83,.18,.98,.23,.06,0,.1,1,mute=True)
  human(0,-146,82,.871,.076,-.014,-.053,.97,.16,.91,.29,.01,0,.11,flip=-1,young=1,mute=True)
  ball(-315,248,106,-.26)
  D('M-205 227 Q-165 266 -95 218 L-79 231 Q-137 290 -218 237Z',paper,blue,3)
  R(-583,-378,1244,836,'ffe8981b')
  for j in range(45):
   x=522*sin(j*14);y=380*cos(j*31);L('fff5d950',1,x,y,x+23,y-8)
 d.c,d.size,d.t=old
 return p
def photo(x,y,z,a,hand=True):
 p=printplate(1)
 with T(x,y,z,a):
  for j in (19,9,4):R(-454+j, -341+j*1.61,913,721,'10093248',r=6)
  R(-453,-344,910,728,'fff5d8',N,4,7)
  R(-449,-340,902,718,V(-333,373,'ffdaa0','fffce9','f4cd96'),r=4)
  with clip(-430,-323,864,583,2):
   with T(-640,-353,1/1.5):
    d.c.set_source_surface(p);d.c.paint()
   R(-430,-323,864,583,rad(-45,-62,558,'45214000','5c233400','270c46a8'))
   P('fffad536',-360,262,-128,-324,-88,-324,-269,264)
   I('M411 -311 L390 -221 352 -179 375 -92',1.7,'fff8cc95')
  R(-431,-324,866,585,None,'371d3587',2)
  txt(-256,346,'Miles, age 9',60,'351637',384,'Caveat',-.1)
  I('M185 308 Q209 271 257 310 Q302 258 329 295 Q341 329 270 353 Q218 344 185 308',7,'c61838')
  Q('6b3044',2,-368,361,-236,341,-74,362)
  if hand:
   D('M-725 663 L-708 409 Q-692 257 -558 203 L-493 139 Q-451 126 -462 182 L-464 302 -322 173 Q-277 139 -246 168 Q-219 196 -263 251 L-356 379 -427 667Z',G(-588,245,-376,469,'eb0b36','521033','0e1431','05081e'),N,8)
   D('M-520 359 L-342 197 Q-271 138 -253 182 Q-330 180 -407 313Z','ff4855')
   I('M-463 301 L-526 362 M-462 304 Q-383 319 -355 371 M-370 220 Q-314 222 -302 293',3,'f63543')
   for k in range(6):Q('be284c',1.86,-669+12*k,277+22*k,-569,318+29*k,-509+k*18,374+31*k)
   Q('ffbe71',4,-456,288,-276,116,-253,185)
def film_edge(t,bright=0):
 k=int(t*16);r=random.Random(77+k)
 for j in (-1,1):
  with T(640,355,j,0,1):
   R(415,-411,268,900,H(410,627,'2b1227','190e23','0d0717'))
   R(415,-385,6,818,paper)
   R(408,-384,7,820,N)
   L('ffea9071',2,478,-312,478,314)
   for i in range(-5,6):
    y=i*78+(k*9)%78
    R(433,y-29,29,47,'ad4a36' if i%4 else 'e98b48',N,2,6)
    R(433,y-25,27,42,'fabe682a',r=6)
   glow(501,281*cos(t*2+j),177,'ff4e28',.31+.16*sin(k*3+j))
  with T(640+j*511,360,1,-pi/2):
   txt(0,5,'35     •     B R O O K L Y N     •     2 3',13,'e49a64',252,'Barlow Condensed',0,align=.5)
 with clip(232,50,817,620):
  for j in range(41):
   x=r.uniform(230,1052);y=r.uniform(51,669);v=r.random()*3
   E(x,y,v,v*.55,'ffffddd9')
  for j in range(4):
   x=(970*j+sin(t*.44+j)*529)%826+233;L('ffffee63',r.uniform(.32,1.21),x,14,x+r.random()*6,690)
  R(222,37,881,665,rad(633,347,513,'ffecaa07','827a5100','0a133948'))
  if bright>0:glow(973,167,621,'fff3ac',bright)
def label(t,text,inside=False):
 with T(274 if inside else 61,567 if inside else 594,1.0,-.038):
  with clip(-20,-32,427*ease(t*4.63)+1,112):
   P('100623c9',-3,2,374,-7,369,52,-12,58)
   P('fdebce' if inside else Y,-4,-5,366,-15,362,40,-15,48,k=N,b=3)
   txt(171,28,text,29,N,308,'Barlow Condensed',-.082,align=.5)
def photograph(t):
 u=t-57.75
 cabin(t,-190+50*u,0,5)
 photo(501+93*sm(u*.51),437-55*sm(u*1.41),.66+.033*u+.616*sm((u-1.96)*2.26),-.16+.108*sm(u*.91))
 glow(30,117,549,'ffbf69',.58);dust(t)
 if t<59.945:
  letter(824,154,'Remember',273,(t-57.84)*4,Y,1)
  letter(881,243,'that shot?',256,(t-58.72)*4,Y,1)
 if u>2.06:R(0,0,1280,720,al('fffbcb',sm((u-2.06)*3.85)))
def bounce(t):
 u=(t-60.125)/.708333
 R(0,0,1280,720,V(0,712,'007393','2caaa8','327d8b','116381'))
 with T(620,390,1,-.14):
  R(-904,67,1710,33,'edbf668c')
  R(-900,73,1670,19,'fffdb1')
  for j in range(88):
   x=689*sin(j*517);y=334*cos(j*71)
   P('18366e63',x,y,x+21,y-3,x+9,y+4)
  P('0236538e',-591,-419,-346,-433,453,419,165,400)
  E(70-251*u,173,244,33,'0a254e91')
  with T(-273,113,.89,-.08):
   D('M-91 -296 L-79 -62 -83 -42 Q-104 13 -91 40 L153 41 Q194 31 172 -1 L37 -62 18 -290Z','f5ddb4',N,7)
   D('M-79 -151 L30 -142 39 -65 170 -3 176 19 -81 17Z',RED,N,5)
   for j in range(4):L(WH,6,32+18*j,-61+9*j,12+18*j,-33+9*j)
   I('M-67 -20 Q7 0 124 -25 Q25 33 -67 -20',4,Y)
  v=abs(sin((t-60.16)*pi/.284))
  y=-1-142*v-490*sm((u-.56)*2.26)
  ball(143-120*u,y,174+12*u,1.21+u*3.1)
  for q in (60.16,60.444):tapfx(103,169,t-q)
 if u<.23:R(0,0,1280,720,al('fff9ba',1-sm(u/.22)))
def release(t):
 # The camera rises with the ball. From the player's POV, the last fingers peel off.
 u=(t-64.96)/.79
 court(t,68*u,75*u)
 focus(3.2)
 h=595-273*ease(u*1.34)
 x=544+137*u
 ball(x,h-89-857*sm((u-.45)*1.68),154-49*u,.12+1.1*u+3*sm(u*2-1))
 reaching(x-98-122*sm(u),h+131+75*sm(u),3.08,-2.82-.73*u,.48-.37*sm((u-.34)*3),.6,.06)
 reaching(x+132+132*sm(u),h+98+87*sm(u),3.15,2.53+.26*u,.6-.44*sm((u-.34)*3),.55,.23)
 for j in range(9):
  x=298+j*92;w=u*(370+128*sin(j))
  P('fffcddab',x,407+w,x+47,99+w,x+4,431+w)
 glow(920,81,370,'fffad1',.62)
def splash(t):
 u=(t-65.75)/1.059
 court(t,54-89*u,72)
 focus(2.5)
 dy=sm((u-.48)*4.1)
 with T(680-45*u,356-60*u,.89+.34*u,-.158+.13*u):
  R(-278,-364,554,412,'ffedd24c',N,14,7)
  R(-260,-342,520,372,None,'ffe2b1',8)
  R(-109,-164,218,162,None,WH,11)
  R(-37,-16,74,81,N)
  E(0,37,155,31,None,'801b31',12)
  for i in range(-6,7):
   k=i/6
   Q('653347',4,k*153,31,k*145,104,94*k-45*dy,177+dy*65)
  v=sm((u-.46)*4.31)
  ball(-454*(1-sm(u*2.1))+32*v, -63-857*u+1804*u*u,80+14*u,3.98*u)
  for i in range(-6,7):
   for j in (-1,1):
    k=i/6
    Q('fffae1',3,153*k,36,125*k+j*62,111,94*k-45*dy,177+dy*65)
  D('M-159 35 Q-51 81 156 35 Q64 106 -157 51Z','ed4d29',N,5)
  Q('ffb445',7,-151,36,-22,94,149,38)
  burstfx((u-.55)*1.09,1,94,.916,Y)
 if u>.71:
  with T(640,359,sm((u-.71)*3.448)):
   E(0,0,226,226,rad(0,0,229,'fffec5','ffad2f','be372a'),WH,4)
   Q('771c3f',8,-220,0,5,96,219,0);Q('771c3f',8,-41,-218,106,-16,-4,226)
def wall(t):
 # The rim echoes in the circle painted around Aaron's portrait.
 u=(t-66.79167)/1.71
 R(0,0,1280,720,rad(722,301,766,'805582','4e2c56','101338'))
 with T(640,367,1.08-.23*sm(u),-.027*u):
  for i in range(-5,5):
   for j in range(-7,7):
    x=j*131+66*(i%2)
    R(x,i*96,128,93,['361434','240d2a','3b1935','25153b'][(i*3+j)%4],r=3)
    L('6e4373',1.4,x,i*96+94,x+129,i*96+94)
  burst(0,-26,1,'f7266469',38)
  E(0,-24,219,219,'863d75','eab34b',7)
  with clip(-214,-238,428,428,213):
   human(1,0,-32,1.021,-.145,.134,.064,.88,.03,.71,.113,.0,.0,.64,1,mute=True)
   R(-219,-236,444,466,'2d134551')
  R(-335,93,677,121,N)
  txt(0,169,'AARON DAVIS',64,paper,583,'Oswald',-.068,align=.5)
  txt(0,204,'F O R E V E R   I N   O U R   H E A R T S',16,WH,437,slant=0,align=.5)
  for j in range(22):
   x=(-1)**j*(221+96*abs(sin(783*j)))+3*j;v=248+j*3.7;h=52+38*sin(j*81)
   R(x,v-h,24,h,V(v-h,v,'fbd080','922637','421738'),N,2,3)
   E(x+11,v-h,12,3,Y)
   E(x+12,v-h-8,4,13+3*sin(t*26+j),WH)
   glow(x+13,v-h-8,49,'ff652a',.74)
 rain(1.9+.8*u,.87)
 glow(1112-222*u,106,461,'0d79e2',.66)
 R(0,0,1280,720,al(Y,.67*(1-sm(u*5))))
def strip(t):
 if t<60.8333:bounce(t)
 elif t<64.95834:
  # New daytime court uses the same tap timing as the rescue.
  hoops(t)
 elif t<65.75:release(t)
 elif t<66.792:splash(t)
 else:wall(t)
 film_edge(t,.13+.09*sin(8*t))
 if 60.125<t<62.83:label(t-60.125,'BROOKLYN   /   YEARS EARLIER',True)
 if t>68.25:R(0,0,1280,720,al('fedcb1',sm((t-68.25)*4)))
def back(t):
 u=(t-68.5)/2
 cabin(t,-133+43*u,0,3+2*u)
 human(0,398+32*u,365+34*sm(u),1.28+.19*u,-.22-.37*sm(u*2-1),.34-.39*sm(u*1.6-.49),-.035,blink(t,69.43),.057,.01,.05,.83,.13*sm(u*2),.19,flip=-1)
 p=sm(2.13*u)
 photo(625+207*p,361+356*p,.808-.44*p,-.06+.28*p)
 halation(t,.26)
 label(t-68.59,'NOW   /   THE LAST TRAIN')
 if u>.148:letter(738,178,'But you died.',322,(t-68.83)*3,WH,-1)
 if u<.16:R(0,0,1280,720,al('ffe5a7',1-sm(u/.16)))
def recollection(t):
 if t<57.75:teasing(t)
 elif t<60.125:photograph(t)
 elif t<68.5:strip(t)
 else:back(t)
