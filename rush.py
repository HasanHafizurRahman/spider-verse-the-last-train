"""A pursuit in rain. Steel, tension and web lines converge on the train."""
from night import *
def chase(t):
 u=(t-3.25)/1.5
 roll=-.12+.27*u**1.7
 towers(t,153*u,roll,-36)
 focus(1.7)
 c=642-99*sin(3.15*u);h=369-92*u+4*sin(t*56)
 with T(c,h,1,roll):
  # leading lines and foreground sleepers, moving backwards with the camera
  def rail(x,w,col,y=222):
   P(col,x*.09,y*.09,(x+w)*.09,y*.09,(x+w)*3,y*3,x*3,y*3)
  rail(-310,620,V(47,559,'151447','391d58','120c2b'))
  for j in reversed(range(29)):
   z=3.06/(.82+j*.34+(t*5.47)%.34)
   with T(0,214*z,z):
    R(-297,-10,594,19,'35284e',N,4)
    R(-277,-8,543,4,'716397')
    for side in (-1,1):
     for x in (110,55,190):
      E(x*side,0,6,4,N);E(x*side,-1,4,1.7,'d8c8ff')
  for side,co in [(-1,'38befb'),(1,'ff2460')]:
   for x,w,l in [(84,27,N+'b7'),(79,18,'6697d0'),(80,6,WH),(93,3,co),(231,35,N),(233,9,co),(288,10,'291734'),(163,4,'925884')]:
    rail(x*side,w*side,l)
   for y in (-224,-248,-110,90,130,169):
    rail(317*side,7*side,N,y)
    rail(315*side,2*side,co,y)
  for j in reversed(range(6)):
   z=2.3/(.39+j*.78+(t*2.63)%.78)
   with T(0,0,z):
    for side,co in [(-1,CYN),(1,MAG)]:
     with T(0,0,side,0,1):
      R(292,-391,27,644,H(292,322,'512e65',N,'452452'),N,4)
      L(co,3,297,220,297,-324,170,-437)
      for i in range(13):E(310,-303+41*i,3,3,'88608c',N,1)
      L(N,21,307,-193,189,-320,-4,-320)
      R(259,-159,42,94,N,'876582',2,12)
      for i in range(3):E(280,-137+i*27,11,11,RED if i==0 else '310f32')
      E(280,-137,6,6,'ffe5ce')
      glow(280,-137,102,RED,.85)
      L(WH,3,264,-156,293,-156)
  z=.48+.54*u+.59*u**4
  x=24-44*u;y=4+11*u+3*cos(106*t)
  train(x,y,z,.021*cos(t*11),extent=.064,lights=False)
  for side in (-1,1):
   X=x+side*98*z;Y1=y+81*z
   P(G(X,Y1,X+side*450,Y1+220,'c3ffff83','7acafe00'),X-12,Y1-17,X+12,Y1+9,X+side*134,613,X+side*850,422)
   flare(X,Y1,.55+.61*z,t,CYN)
   glow(X,Y1,88*z,'fffedc',.86)
   glow(X*1.18,z*241,152*z,'1acafa',.55,.26)
   for j in range(3):spark(X,201*z,(t+j*.11)%.33,Y,12,.5)
 streak(c,h,t,.78,CYN)
 rainfield(t,.45,1.28,.85)
 if t<4.55:ticket(64,580,'BROOKLYN   /   11:59 PM',357,t-3.25)
 if u>.81:glow(561,224,948,'ff3676',.7*sm((u-.81)*5))
def derail(t):
 u=(t-4.75)/1.70833
 a=sm(u);v=sm((u-.08)*1.17)
 towers(t,161-266*u,-.34+.44*v,42-68*v)
 with T(638,364,1.16-.29*a,-.12+.2*a):
  d.c.translate(-640,-360)
  rift(370,509,106+372*ease(u*1.86),t,.91,-.4)
  if u<.5:bolt(-90,-113,601,482,t,'ff4381',4)
  x=607+173*a;y=461-74*a
  track(x,y,1.1,-.047,1)
  track(x-2376-586*v,y+88+471*v,1,-.034-.05*v)
  # launched sleepers and rotating I beams
  r=random.Random(159)
  for j in range(36):
   s=r.uniform(.18,1.14);xx=x-71+r.uniform(-567,391)*u;yy=411+r.uniform(-744,12)*u+677*u*u
   with T(xx,yy,s,2.8*u*sin(j*13)-.02):
    w=r.uniform(12,123)
    R(-w*.5,-8,w,19,'4c386a',N,3)
    R(-w*.5,-8,w,4,'e18ea1')
    L(N,2,-w*.44,6,w*.47,6)
    E(0,1,3,3,N)
  for j in range(5):
   Q([RED,WH,N,CYN,N][j],3+j,582-496*a,481+173*v+7*j,531-148*v,585+223*v+9*j,1005,419+4*j)
  train(874-540*u,310-16*u+181*v,.76+.27*v,-.045-.524*v,extent=1,sag=-10*u)
  spark(611,456,t-4.8,Y,137,1.05)
  spark(755,421,t-5.26,WH,106,.65)
  for j in range(9):
   with T(-124+170*j-449*u,935+sin(j*31-1)*122-615*u+144*u*u,.46+.42*cos(j),.2+j+3*u):
    R(-102,-48,215,86,N,'bf215b',4)
    L('2273c6',9,-93,-38,111,-38)
    for g in range(-2,3):E(g*35,11,6,6,'4a2c55')
 rainfield(t,.37,1.47,.72)
 if 4.81<t<5.71:comic(321,231,'KRRRAK',76,454,Y,-.19,ease((t-4.81)*10))
 if u<.024:press(1,.83)
 if u>.86:slash((u-.86)*4.45,.98,RED)
def promise(t):
 u=(t-6.45833)/2.125
 v=sm(u);z=.53+1.35*v+1.17*sm(u*2.65-.27)+.97*sm((u-.84)*6.8)
 canyon(t,1590*u,-.77+v*1.25,682,331,1)
 focus(1.3+v*3.6)
 flight(t,.28-.55*v)
 x=178+697*u+198*sin(4*u)+340*sm(5*u-4)
 y=19+520*sin(pi*u*.77)+57*sm(u*2)
 p=steps(u,(0,'up'),(.34,'pend'),(.57,'kick'),(.82,'draw'),(1,'letgo'))
 pts=cast(0,p,x,y,z,-.97+1.49*v,spin=(sin(u*5)*.39,0,0),head=(.68-.61*sm(3*u)+.49*sm(4*u-3),.03-.23*u,-.12+.16*u),lid=.92-.46*sm((u-.35)*5)+.31*sm((u-.74)*6),hands=(1,2),trail=(-17,10),fl=740)
 if u<.7:web(*pts[1],647+221*u,-886,t,6,WH,-32*sin(pi*u))
 else:web(*pts[1],1510,460-1183*(1-u),t,7,WH,114*sin(u*16))
 rainfield(t,.81,1.36,.51,271)
 glow(108,71,662,'ff195d',.47);glow(1139,466,542,'236bff',.39)
 if 7.04<=t<8.169:letter(866,163,'I got you.',266,(t-7.04)*4,Y,-1,-.115,35)
def strand(t):
 u=(t-8.58333)/2.9167
 v=sm(1.6*u)
 towers(t,277*u,.14-.38*u,59-92*u)
 rift(237,571,367,t,.66,.23)
 track(904+119*u,504-54*u,.78,-.3,1)
 # the camera rushes along the web to a failing strand
 zoom=1+1.74*sm((t-9.385)*1.41)-1.63*sm((t-10.472)*1.52)
 X=635;Y1=329
 with T(X,Y1-189*sm((t-9.68)*2.14)*(1-sm((t-10.43)*1.63)),zoom,.124-.17*v):
  d.c.translate(-X,-Y1)
  x=491-214*u;y=356+165*u*u
  train(x,y,.744+.11*u,-.34-.22*u,extent=.71,sag=-91*v)
  a=steps(u,(0,'swan'),(.15,'whip3'),(.34,'hold'),(.56,'draw'),(.68,'tuck'),(1,'letgo'))
  pts=cast(1,a,984+127*u-53*sin(u*5),162+21*u-128*sm((u-.6)*3),.86+.32*v,-.28-.57*v,mir=-1,head=(.75,.11,.15),hands=(0,1),trail=(13,-4))
  ax,ay=pts[1];bx=x+16;by=y+25
  X=640;Y1=mix(by,ay,(X-bx)/(ax-bx)) if ax>bx else 340
  h=(t-10.25)
  if h<0:
   e=ease((t-8.64)*6)
   for j in [-1,1,0]:
    web(ax,ay,mix(ax,bx,e),mix(ay,by,e),t,3.65 if j==0 else 1.4,CYN if j else WH,j*(7+4*sin(84*t))-53*(1-e))
   if h>-.5:
    for j in range(5):
     Q(WH,1.6,X,Y1,X+19*sin(j),Y1+(16+j*4)*cos(j*17),X+44*cos(j),Y1+19*sin(j*9+t*9))
    flare(X,Y1,.13+.18*cos(t*21)**2,t,Y)
  elif h<.96:
   v=sm(h*2.55)
   for i,(xx,yy) in enumerate([(ax,ay),(bx,by)]):
    web(xx,yy,mix(X,xx,v),mix(Y1,yy,v),t,4.8,WH,(1-i*2)*204*sin(pi*v))
   burstfx(h,X,Y1,.96);spark(X,Y1,h,WH,76,.51)
  if h>0:spark(bx,by,h,WH,72,.74)
 rainfield(t,.42,.98,.46)
 if 10.26<t<11.17:comic(618,343,'SNAP!',105,392,WH,-.17,ease((t-10.26)*11))
 if 10.25<=t<10.31:press(2,.87)
 if t>11.27:slash((t-11.27)*3.2,1,CYN)
def warning(t):
 u=(t-11.5)/2.625;v=sm(u)
 towers(t,196-397*u,-.37+.22*u,66*u)
 focus(5.5);flight(t,-.39+.28*v)
 zz=2.35+1.4*ease(u*2.8)+.92*sm((u-.71)*3.57)
 p=morph('swan','hold',sm(u*2.7))
 cast(1,p,442+28*v,338+69*zz,zz,.16-.32*v,head=(.68-.9*ease(u*1.94)+.36*sm(4*u-3),-.04+.13*cos(8*u),.13),lid=.23+.77*ease(u*4)-.44*sm((u-.78)*6),hands=(2,1))
 rainfield(t,.88,1.44,.43,201)
 glow(102,314,518,'144eed',.39);glow(1172,136,569,'ff087f',.35)
 letter(749,158,'MILES!',214,(t-11.62)*3)
 letter(791,264,'ONE SECOND',333,(t-12.11)*3)
 letter(838,363,'TO IMPACT!',302,(t-12.9)*3,Y)
def runshot(t):
 if t<4.75:chase(t)
 elif t<6.45833:derail(t)
 elif t<8.58333:promise(t)
 elif t<11.5:strand(t)
 else:warning(t)
