from reunion import *
def rays(t,x,y,b=1,pal=(CYN,MAG,'886bff',WH),seed=310):
 # Particles and shutter trails. Each streak lives in the space around the lens.
 randomset=random.Random(seed)
 for j in range(114):
  a=randomset.random()*tau
  z=(t*(.29+randomset.random()*.61)+randomset.random())%1
  r=121+z*z*1139;ln=z**1.6*randomset.uniform(39,481)*b
  thick=(.4+z*z*randomset.uniform(1,5.6))*b
  color=al(pal[j%4],randomset.uniform(.34,.96)*sm(z*2))
  with T(x,y,1,a+.032*z):
   P(color,r,0,r+ln*.37,thick,r+ln,-thick,r+ln*.44,-.26*thick)
def glints(t,x,y,strength=1):
 for j in range(4):
  a=(j*1.77+t*.2)
  z=.44+.23*sin(t*4+j*1.36);co=(CYN,'f73fba',MAG,'496bff')[j]
  glow(x+471*cos(a),y+405*sin(a),421,co,.27*strength*z)
def speed(t,x,y,r=1,pol=1):
 with T(x,y,r,0,pol):
  for j in range(14):
   y=63*cos(j*4172+t*13)
   D([0,y,'Q',-252,y+68,-710,-216+y,'Q',-292,y+72+6*sin(j*8),0,y],(CYN,WH,MAG,'3062ff')[j%4]+'8e')
process=ct.CDLL('./screen.so').press
process.argtypes=[ct.c_void_p,ct.c_int,ct.c_int,ct.c_int,ct.c_float]
process.restype=None
def press(mode=1,a=.98):
 s=d.c.get_target();process(address(s),s.get_width(),s.get_height(),mode,a);s.mark_dirty()
def net(x,y,s,spread=1,t=0):
 with T(x,y,s,.032*sin(t*4)):
  co='fffafc'
  for j in range(13):
   with T(a=j*tau/13):
    end=(837+166*cos(j*19))*spread
    web(0,0,end,8*cos(j*11),t,3.4,co,28*cos(t*4+j))
    for k in range(1,9):
     r=(k**1.63)*20
     if r>end:break
     a=tau/13;dz=11*sin(j*1.4+t*3)
     Q(co+'d4',1.81+abs(cos(j)),r,dz,r*.73,r*.18,r*cos(a),r*sin(a)+dz)
def catch(t):
 if t<120.75:
  u=(t-118)/2.75
  city(t,u*104,.12-u*.3)
  rift(641,383,321,t,.77,.24)
  train(657-65*u,372+34*u,.56,-.49)
  for k in range(2):
   x=199+889*k+(1-k*2)*126*u;y=285+138*u
   p=steps(u,(0,'glide'),(.52,'whip3'),(.81,'hold'),(1,'draw'))
   pt=cast(k,p,x,y,.64+.25*u,.36-.79*k,mir=1-k*2,hands=(2,1),trail=(22*(2*k-1),12))
   if u>.54:
    tx=661-31*k;ty=416
    f=ease((u-.54)*5)
    X,Y0=pt[1];web(X,Y0,mix(X,tx,f),mix(Y0,ty,f),t,4,WH,62*(1-f))
  if u>.69:burstfx(t-119.9,641,420,.41,WH)
  bits(t*.85,1.23)
  if t>119.14:comic(667,168,'THWIP!',64,317,WH,-.11,ease((t-119.14)*12))
 elif t<122.5:
  u=(t-120.75)/1.75
  canyon(t,5800+960*u,-.37+u*.7,687,374,2)
  rays(t,609,362,1)
  pt=cast(0,steps(u,(0,'draw'),(.36,'hold'),(1,'reach')),568+132*u,358+64*u,1.37+1.16*sm(u),-.25+.37*u,head=(.45-.55*u,.068,.12),hands=(1,1),lid=.25,trail=(-15,-3))
  for j in [0,1]:
   tx=(-104,1386)[j];ty=(-25,750)[j]
   web(*pt[j],tx,ty,t,7,WH,18*cos(t*6))
  shock(t,[(121.39,Y,.71)])
 elif t<125.75:
  u=(t-122.5)/3.25
  city(t,138*sm(u),-.14+.22*u);rift(424,413,359,t,.88,.13)
  track(834,332,.79,-.15,1);track(-1752,438,.82,.07)
  train(642-128*u,263+186*u,.72+.05*u,-.54+.25*u)
  net(569,558,1,ease(1.74*u),t)
  for k in range(2):
   x=118 if k==0 else 1112
   pt=cast(k,morph('hold','draw',sm(2*u)),x,297+67*u,.69,-.45+.92*k,mir=1-2*k,hands=(2,1))
   web(*pt[1],555,546,t,5,WH,30*cos(t*6+k))
   web(*pt[0],-100+k*1480,71,t,3.4)
  if u>.52:spark(622,519,t-124.23,Y,93,.8)
  rain(t*.48,.64)
 elif t<128.5:
  u=(t-125.75)/2.75
  cloud(t,0)
  burst(708,326,t,WH+'84',52)
  rays(t,698,367)
  pt=cast(0,steps(u,(0,'hold'),(.6,'draw'),(1,'hold')),725-106*u,462-85*u,2.1+1*u,.42-.32*u,head=(.32-u*.53,.39-.58*u,.13),lid=.39-.22*sm(2*u)+.83*sm(3*u-2),hands=(2,2))
  for j in [0,1]:
   web(*pt[j],(-240,1518)[j],(-200,721)[j],t,12)
   bolt(*pt[j],(-310,1709)[j],(-180,741)[j],t,CYN,2.5+u*4)
  if u>.46:
   for j in range(3):
    bolt(578,641,89+561*j,-93,t+j,Y,5*(u-.46))
  if t>128.16:press(1,.94)
 elif t<131.5:
  u=(t-128.5)/3;v=sm(u*1.51)
  city(t,u*114,.12-.16*u,.98-u*.92)
  rift(391,384,429*(1-v),t,.9,-.22)
  track(789,313,.821,-.03,1);track(-1712,501,.83,.044)
  Y1=419-66*v+59*sin(v*2.92*pi)*(1-v)
  train(531, Y1,.729,-.47+.35*v)
  with T(556,Y1+168,1-.16*u,.1-v*.24,.387+.41*(1-v)):
   net(0,0,1.19,1,t)
  for j in range(11):
   a=j*2.399;X=556+1110*cos(a);h=359+776*sin(a)
   web(565+124*cos(a),Y1+154+44*sin(a),X,h,t,2.19,WH,18*sin(t*6+j))
   if u<.53:bolt(553,Y1+155,X,h,t+j,Y,6.2*(1-u*1.89))
  if u<.77:collision(531,361,u*1.46,156)
  burstfx(t-128.5,549,448,1.65)
  glow(547,339,608,Y,.14+.44*v)
  shock(t,[(128.5,WH,.98),(129.76,Y,.46)])
  if u>.56:
   ticket(761,150,'TRAIN SECURED',329,t-130.18)
 else:
  u=t-131.5;window(u,True)
  for q in (1.07,1.54):tapfx(875,383,u-q)
  if u>2.03:glow(675,348,987,Y,sm((u-2.03)*2))
 if t<130.08:clock(88,610,mix(.64,.01,clamp((t-118)/10.61)),.874)
def returning(t):
 if t<106.5:
  u=(t-104)/2.5
  chasm(t*.51,626,388,.06*t,.38,.56,True)
  slip(632,354+44*u,1.88-.62*u,1-sm((u-.28)*1.51),-.33+.42*u,-.18+.41*u,-.16,.76,.83,.26+u*.49)
  glints(t,637,301)
  rays(t*.32,640,381,.59)
  R(0,0,1280,720,al(WH,1-ease(u*6)))
 elif t<110.58:
  u=(t-106.5)/4.08
  chasm(t,636,282,-u*2.41,.55+.42*u,1.1)
  rift(611,291,196*(1-u),t,.84,.51)
  train(570,307-95*u,.382*(1-u*.96),-.08-.84*u,True)
  p=steps(u,(0,'stand'),(.19,'bow'),(.4,'glide'),(.68,'whip3'),(.89,'tuck'),(1,'nose'))
  z=1.78-1.31*ease(u*1.51)+.56*sm((u-.62)*3)
  cast(0,p,647+129*sin(6.2*u),366+85*sin(u*4),z,.06+u*u*tau,spin=(sin(u*6.24)*1.83,sin(u*5)*.27,.02),hot=.75*(1-u),hands=(0,0),trail=(22*sin(u*8),27*cos(u*6)))
  rays(t*.74,632,291)
  if t<109:clock(101,164,1,.94)
 elif t<115.5:
  u=(t-110.58)/4.92;v=sm(u)
  canyon(t,155+u*8771,-2.84+v*8.82,631+103*sin(u*7),357-115*cos(6*u),int(u*3)%3)
  rays(t*1.42,642,346,1.81)
  p=steps(u,(0,'nose'),(.21,'glide'),(.39,'reach'),(.51,'whip3'),(.64,'pend'),(.8,'kick'),(1,'bow'))
  x=643-215*sin(u*6);y=322+74*cos(u*12)
  pt=cast(0,p,x,y,.95+.37*sin(u*9.42)+.63*sm(u*4-3),-.32+.73*sin(8*u),spin=(.29*sin(7*u),.16-.32*u,0),hands=(0,1),trail=(28*cos(u*7),23*sin(u*8)))
  if .41<u<.79:web(*pt[1],1519,121-630*u,t,4)
  if u<.33:press(1)
  elif u<.66:press(2)
  if min(abs(u-i) for i in [.329,.66])<.026:glitch(t,.53)
  if t<112:comic(942,532,'ONE',104,357,WH,-.12,ease((t-110.57)*5))
  elif t<113.57:comic(310,217,'SECOND',82,460,Y,-.12,ease((t-112)*7))
  else:comic(313,473,'LEFT.',107,343,Y,-.12,ease((t-113.58)*8))
 elif t<118:
  u=(t-115.5)/2.5
  chasm(t,644,349,.33*t,.9,1,True)
  for j in range(2):
   x=(201+226*u) if not j else (1051-197*u)
   pt=cast(j,steps(u,(0,'glide'),(.56,'reach'),(1,'bow')),x,293+59*u,.53+u*.81,.14-.28*j,mir=1-j*2,hot=.56,hands=(5,5))
  if t<117.67:letter(529,134,'Together.',242,(t-115.87)*3.24,Y,0)
  rays(t,651,356,.7)
  if t>117.41:slash((t-117.41)*1.75,1,WH)
 elif t<134:catch(t)
 else:sunrise(t)
 if 109<=t<118:clock(89,613,1-(t-109)*.04,.875)

def run(x,y,t):
 f=10+t*8.4
 actor(3,x,y+13*cos(2*f),.388,.151,head=(1.14-.75*sm(t*.6),.096+.046*cos(f),.076),params=(1,blink(t,1.375),.02,.96,.065,.05,0,.056,1,1.21+.31*cos(f),f),fl=2110)
def sunrise(t):
 if t<136:
  u=(t-134)*.5
  skyline(t,-217+362*u,-90+138*u,-.17+.26*u)
  glow(786,268,573,'ffba62',.58)
  pt=cast(0,steps(u,(0,'up'),(.49,'pend'),(.85,'kick'),(1,'letgo')),149+887*u,89+301*sin(u*pi),.48+.74*u,-.94+1.68*u,hot=.91,hands=(0,2),trail=(-23,8))
  if u<.88:web(*pt[1],611,-416,t,4)
  dust(t,False,.74)
  R(0,0,1280,720,al('fff5a9',1-ease(3*u)))
 elif t<140.75:
  u=(t-136)/4.75
  with T(640,359,1,-.065):
   d.c.translate(-642,-345)
   skyline(t,388*u-170,145)
   R(-70,0,1438,730,H(-140,1381,'25307371','f57a6231','ffcc5a96'))
   for j in [0,1]:
    for k in range(3):L('83154446',4,-100,613+j*38+k*7,1520,613+j*38+k*7)
   flash=sm(u*4.6)*(1-sm(4.8*u-3.15))
   d.c.push_group()
   run(349+159*u,215,4.75*u)
   d.c.pop_group_to_source();d.c.paint_with_alpha(flash*.955)
   if u>.65:glow(429,353,446,Y,.92*sm(5*u-3.3))
   for j in range(6):
    x=(j*345-417*t)%2070-371
    P('fff7d622',x-82,715,x+216,0,x+334,0,x+64,715)
    L('ffdfbdab',4,x+88,715,x+351,0)
    R(x,0,27,740,H(x,x+27,'663351','100e33','411e45',Y))
    for i in range(2):E(x+8,92+i*532,3,4,N,WH,1)
   R(-57,56,1547,17,N);R(-57,614,1547,19,N);L(Y,4,-75,613,1479,613)
   glow(378,317,391,Y,.19)
   pt=cast(0,steps(u,(0,'pend'),(.47,'kick'),(.69,'pend'),(1,'swan')),795+141*u,303+68*sin(u*4.54),.805+.3*u,-.35+u*.57,head=(-.18-.74*sm(4*u),.08,-.15),hands=(0,2),hot=.71)
   web(*pt[1],993+431*cos(u*4),-271,t,3.8)
  dust(t,False,.83)
 elif t<142.5:
  u=(t-140.75)/1.75;skyline(t,145*u,59);focus(5.3)
  slip(592+76*u,406,1.58,sm(4*u),.64,-.106,-.13,.54,.29,.04,.56*sm(2*u))
  halation(t,.3)
 elif t<144.55:
  tapclose(t,(142.99,143.47),True)
 elif t<146.54:
  u=(t-144.55)/2
  skyline(t,-106+181*u,67-121*u,-.1+.21*u)
  if u<.371:slip(632,418,1.38,1-sm(3.4*u),-.21,.06,-.11,.31,.21,.084)
  else:
   v=sm((u-.37)/.63)
   x=632+275*v;y=674-442*ease((u-.37)/.63)
   pt=cast(0,steps(v,(0,'stand'),(.37,'pre'),(.66,'up'),(1,'kick')),x,y,3.2-2.6*ease(v),-.17*v,hot=.76,hands=(0,1))
   if v>.5:web(*pt[1],1452,-294,t,4.3)
  dust(t,False,.87)
  shock(t,[(145.31,Y,.51)])
  if u>.77:slash((u-.77)/.23,.97,Y)
 else:
  u=(t-146.54)/3.46
  city(t,u*81,.03)
  R(0,0,1280,720,G(33,125,1199,567,'1d0c2ead','0a0623d9','45082296'))
  burst(637,311,t*.15,'e3344e44',36)
  for j in range(6):
   with T(661,369,1,.4*j+t*.09):E(0,0,356+19*j,359+26*j,None,[CYN,RED,Y][j%3]+'4a',2)
  dust(t)
  title(646,314,.928+.063*sm(u),u*4)
  R(0,0,1280,720,al(N,sm((u-.84)*6.25)))

