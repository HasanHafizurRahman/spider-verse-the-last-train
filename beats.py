from dive import *
def teasing(t):
 u=t-54
 cabin(t,-119+u*34,0,3.8)
 if u<1.88:
  human(1,1069-41*u,344,1.56,-1.16,.1+.09*u,-.06,.96,.12,.48-.25*sm(2*u),cold=.07)
  focus(5)
  a=saying(t,54.17,[.33,.23,.16,.27,.36,.23])
  human(0,352+44*u,420,1.36+.095*u,-.74+.31*sm((u-.39)*1.92),-.051-.132*sm(2.4*u)+.19*sm(u*2-2),-.11+.19*sin(u*3.04),blink(u,.51,1.59),.05,.29+.61*sm(2*u),a,.13,0,.11,flip=-1)
  halation(t,.23)
  letter(618,134,'Nah.',137,(u-.125)*4)
  letter(613,227,'You got shorter.',363,(u-.61)*3.7)
 else:
  v=(u-1.88)/2.12;wave=sin(14*u)
  human(1,809+53*sin(pi*v),350+19*wave,1.29+.12*v,-.82+.46*sm(v*3),.064-.32*sin(pi*v),.1-.12*sin(pi*v),.88*blink(v,.28,.6),.08,.93,.19+.45*abs(wave),.04,0,.079)
  human(0,288+49*v,417+17*cos(u*12),1.12,-.76+.44*sm(v*3),.072+.082*sin(13*u),-.019+.17*sin(pi*v),.86*blink(v,.36),.02,.96,.16+.36*abs(cos(13*u)),.023,0,.106,flip=-1)
  halation(t,.41)
  glow(531,198,1269,Y,.49*sm(2*v))
  if u>3.79:R(0,0,1280,720,al(WH,sm((u-3.79)/.22)))
def twine(t,v=0):
 from summer import court
 court(t,86*v)
def ball(x,y,r,a=0):
 with T(x,y,r/100,a):
  E(0,0,99,99,rad(54,-66,164,'ffda58','fd7622','be2935','490f34'),N,3)
  with clip(-99,-99,198,198,99):
   for j in [-1,1]:
    Q(N,4,50*j,-104,-9*j,8,72*j,93)
    Q('ffb636b4',1.3,53*j,-104,-5*j,8,75*j,93)
   Q(N,4,-4,-105,-35,10,2,105)
   Q(N,4,-107,29,-12,8,104,21)
   dots(-93,16,182,99,'2f0d3443',4,.96)
  Q('ffec91',2,32,-92,70,-77,87,-42)
def hoops(t):
 u=t-60.75
 if u<2.67:
  twine(t,u*.37)
  v=sm(u*.73)
  human(0,445+62*v,364-26*v,1.032+.11*v,-.56,.24-.43*v,.086-.147*v,blink(u,.63,1.71)*(.89-.85*sm(u*2.28-2.29)+.91*sm(u*2.31-4.12)),.03,.49*v,.131-.098*v,.81-.69*v,0,.12,flip=-1,young=1)
  with T(445+62*v,364-26*v,1+v*.108):
   D('M-361 438 L-248 220 -91 124 Q3 238 80 123 L222 169 281 444Z',H(-239,168,'a8223d','fb8320','ffce3a'),N,7)
   Q(WH,8,-88,134,8,266,88,129)
   Q('8f193f',5,-96,141,8,278,93,134)
   L(WH,8,-134,146,-118,284,-202,358)
   txt(-25,290,'23',74,'8e2430',104,align=.5)
  ball(208+21*v,643-50*v,152,.29+.3*v)
  s=exp(-((u-1.09)/.105)**2)+exp(-((u-1.61)/.105)**2)
  reaching(1348-553*sm(u*1.49)-45*s,567-19*v,3.94,1.77,.72+.23*s,.68,-.08)
  tapfx(579,554,u-1.09);tapfx(579,554,u-1.61)
  halation(t,.21)
  letter(731,157,'First beat.',249,(u-.14)*3.21,Y,-1)
  letter(765,251,'Breathe.',213,(u-1.09)*4,Y,-1)
  if u<.3:R(0,0,1280,720,al(WH,1-ease(u*3.34)))
 elif u<4.67:
  v=(u-2.67)/2
  twine(t,-v)
  human(1,791+74*v,344+13*sin(pi*v),1.19+.27*v,-.48-.13*sm(v*2),.09+.063*sin(v*pi),.17-.21*sm(v*1.6),blink(v,.21),.03,.55+.41*v,saying(u,2.76,[.23,.24,.47,.11,.57]),.08,0,.12)
  halation(t,.31)
  letter(288,175,'Second beat.',282,(u-2.71)*4,Y,1)
  if u>3.76:comic(472,372,'MOVE.',89,351,Y,-.115,ease((u-3.76)*8))
  if u>4.33:ball(136+176*(u-4.33),893-1554*(u-4.33),206,8*u)
 else:
  v=(u-4.67)/1.83
  skyline(t,-85+170*v,86,-.15);focus(3)
  drop=sm((v-.52)*6)
  with T(730-56*v,386-44*v,1.03+.127*v,-.134+.068*v):
   R(-262,-327,539,369,'ffeea72f','471632',14,9)
   R(-247,-313,509,340,None,'ffe8ab',3)
   R(-116,-152,231,147,None,WH,11)
   R(-25,-5,47,102,N)
   E(0,27,145,26,None,'782142',11)
   for i in range(13):
    x=(i-6)/6
    Q('d2b9b0',3,143*x,12,118*x,104,(86+24*drop)*x-24*drop,180+63*drop)
   def shoot():ball(-488*(1-sm(v*1.71)), -114-978*v+2190*v*v,84+v*17,9*v)
   if v>=.454:shoot()
   for i in range(-6,7):
    for j in (-1,1):
     x=143*i/6
     Q('fffcd3',3,x,29,94*i/6+j*57,145,96*i/6-16*drop,183+49*drop+6*cos(i))
   D('M-147 25 Q-134 68 143 28 Q144 49 -147 25','c21c34','661732',6)
   Q('ff6740',8,-144,25,-19,71,143,28)
   if v<.454:shoot()
   burstfx(v-.556,0,89,1.21)
  glow(1072,227,551,Y,.64)
  if v>.83:R(0,0,1280,720,al(N,sm((v-.83)/.17)))
def sequence(t):
 if t<16.25:
  from night import hook
  hook(t)
 elif t<31:travel(t)
 elif t<54:
  from second import arrive
  arrive(t)
 elif t<70.5:
  from summer import recollection
  recollection(t)
 elif t<114:
  from together import boarding
  boarding(t)
 elif t<120.5:returning(t-10)
 else:
  from refrain import finale
  finale(t)
