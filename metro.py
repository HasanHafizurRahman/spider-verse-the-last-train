from talent import *
from cast import title
def face(ghost):
 # stainless steel, subway rollsign, sill, brake coupler
 ink='100d29';co=Y if ghost else CYN
 with T(221,249):
  R(-180,-221,360,422,V(-229,213,'fff6d2','875561' if ghost else '5686b1','d4aa7a' if ghost else '9184b4','372043',ink),ink,6,58)
  R(-176,-199,352,338,V(-215,166,'6d345d' if ghost else '253968',ink,'110921','261233'),ink,3,45)
  R(-166,-194,332,306,None,co+'8b',1.6,39)
  R(-63,-147,126,308,H(-61,61,'683053','985261','d68575','54234a') if ghost else H(-64,66,'24416a','5993ba','99aacf','313660'),N,5,20)
  for side in [-1,1]:
   with T(0,0,side,0,1):
    R(74,-122,79,141,'22152c','ab678b',2,13)
    R(78,-118,71,132,V(-118,15,'ff9826','ffe991','ff7952') if ghost else V(-118,15,'243162','19c5df','602371'),N,2,10)
    D('M80 -89 L146 -115 147 -94 80 -70 M80 -64 L146 -88 146 -85 80 -61','ffe1ba42')
    if not ghost:
     E(117,-32,17,19,B);R(91,-17,53,32,B,r=13)
    for i in range(4):R(80,31+6*i,65,2,'78719b')
    for i in range(2):
     x=98+35*i;E(x,81,19,19,'0e0725','a3a3b8',3)
     E(x,81,14,14,'fffabc' if not i else RED)
     glow(x,81,[93,48][i],co if i==0 else RED,.72)
     E(x,81,9,8,WH)
    for i in range(5):R(64,127+9*i,93,5,'838295',N,1)
    R(71,183,69,20,N,r=3)
    L(N,4,67,78,71,121,111,148,167,151)
    L(WH,1,67,74,73,119,111,146,167,149)
  R(-50,-134,100,166,V(-118,45,'6a1126','ff8728','ffea9b') if ghost else V(-136,37,'0e1434','437398','392456'),N,5,17)
  P('ffe9e332',-47,-65,46,-102,45,-68,-47,-31)
  R(-48,51,96,86,None,B,3,5)
  R(-36,67,27,4,WH)
  for u in range(3):L('dac3ab',2,-49,97+11*u,46,97+11*u)
  R(-78,155,156,20,'180f2e','6c4961',3,5)
  R(-41,176,82,45,B,N,2,6);R(-31,193,62,28,N)
  R(76,-169,74,28,N,'9789b2',1,3)
  txt(113,-150,'0621' if ghost else '1610',14,WH,58,slant=0,align=.5)
  E(-106,-158,24,24,'ffb116' if ghost else RED,WH,1.3)
  txt(-106,-145,'A' if ghost else '3',27,WH,23,slant=0,align=.5)
  R(-69,-183,138,30,'060522',r=3)
  txt(0,-161,'LAST TRAIN' if ghost else 'BROOKLYN',16,Y if ghost else 'ff6235',119,'Barlow Condensed',0,align=.5)
  for i in range(6):R(-68,-181+i*5,136,.8,N+'99')
def train(x,y,z,a=0,ghost=False,extent=1,lights=True,sag=0):
 co=Y if ghost else CYN
 mid='bf5c50' if ghost else '426293';shadow='491630' if ghost else '19133d'
 with T(x,y,z,a):
  # foreshortened cars along a receding rail line
  def pt(s,v):return (156+1188*extent*s/(1+s),(-54*s+v)/(1+s)+(sag*(.46+.54*sm((s-1.78)*.86)) if s>=1.78 else 0))
  def strip(s,u,h,b,c,l=None,w=1):P(c,*pt(s,h),*pt(u,h),*pt(u,b),*pt(s,b),k=l,b=w)
  for j in range(6):
   s=j*1.78;f=1/(1+s);u=s+1.74
   strip(s,u,-215,196,V(-224*f,190*f,mid,shadow,mid,shadow),N,4*f)
   for l,b,c in [(-216,-201,co),(-197,-189,mid),(-181,-153,N),(-144,21,shadow),(33,54,RED),(55,59,'ffe6c3'),(147,196,N)]:
    strip(s,u,l,b,c)
   for l in range(7):strip(s,u,68+l*10,72+l*10,'d890805f' if ghost else 'a6e9ff45')
   for i in range(14):
    q=s+.122*i+.02;w=.103
    if i%4 in (0,1):
     strip(q-.005,q+w+.008,-157,132,mid,N,2*f)
     strip(q+.019,q+w-.019,-124,-3,'ffbc57' if ghost else 'fb884b',N,3*f)
    else:
     strip(q,q+w,-111,10,'ffe382' if ghost else 'ffcb7a',N,4*f)
     X,H1=pt(q+.05,-42)
     dx=sin(i*91+j+min(d.t,17)*3.7)*(6+17*(d.t>4.14 and d.t<16))
     E(X+dx/(1+q),H1,19/(1+q),22/(1+q),shadow)
     L(shadow,11/(1+q),X,H1+28/(1+q),X+dx/(1+q),H1)
     if j<2:
      L(shadow,6*f,X,H1+27*f,X-24*f,H1+3*f,X-23*f,H1-38*f)
      L(WH+'5a',3*f,X-24*f,H1+37*f,X+16*f,H1-60*f)
     strip(q+.014,q+.086,-21,9,shadow)
    strip(q+.006,q+.086,-109,-100,WH+'c2')
    if i%4==0:
     strip(q,q+.16,154,199,'0d0922')
     for k in [q+.02,q+.14]:
      X,Y1=pt(k,194);E(X,Y1,21/(1+k),27/(1+k),N,mid,2*f)
   for l in range(3):strip(s+.1+l*.47,s+.5+l*.47,-228,-215,shadow,N,f)
  for q in (.05,.41,.91,1.3,1.84,2.43,3.61):
   with T(*pt(q,-191),1/(1+q)):
    R(0,0,30,6,'ffdd84' if ghost else RED,N,1)
    L(WH,1,0,8,29,8)
    for h in range(4):E(8+5*h,28,1.7,1.7,WH)
  layer(('face',ghost),-221,-249,446,498,lambda:face(ghost),1.47)
  if lights:
   for q in [-98,98]:
    glow(q,81,238,co,.38,.27)
    P(G(q,81,q-450,372,al(co,.35),al(co,0)),q,70,q+15,96,q-590,517,q-721,224)
    flare(q,81,.36,d.t,WH)
def track(x,y,z,a,cut=0):
 with T(x,y,z,a):
  for j in range(24):
   u=j*103
   R(u,14,105,119,N)
   L('372359',11,u,14,u+88,123,u+114,19)
   R(u+1,-12,94,23,'171634','525782',2)
   R(u+22,-15,32,27,'694571')
   if j%4==0:
    R(u,122,65,894,'1e1431',N,4);R(u,126,7,901,MAG+'82')
    L(N,18,u,339,u+153,139)
  for v in [13,96,124]:
   R(0,v,2352,14,'241c4e',N,2);L('b2466c',3,0,v,2352,v)
  if cut:
   for i in range(12):L([MAG,N,B,'66519a'][i%4],3+i%4,-(i*79)%97-102,19*i%133+sin(i)*63,36,i*19%114)
   for i in range(3):Q(N,4,-18*i,10*i,7-i*34,240,-173,361+i*37)
def rain(t,s=1,l=1):
 for j in range(205):
  x=(.87*j*473+57*cos(j*318)-t*(218+121*cos(j)))%1440-60;y=(.49*j*1577+176*sin(j*93)+t*(985+559*cos(j)))%965-140
  z=(.34+.28*sin(j*517)+.54*cos(j*5)**2)*s
  L(al(WH,.38*z),.87*z+.33,x,y,x-9*z*l,y+45*z*l)
def bits(t,k=1):
 for j in range(74):
  x=(j*529.875+18*cos(j)-t*(38+j%19))%1440-74;y=(j*358.135+41*sin(j)+t*(116+67*sin(j)))%868-85
  z=(.3+.7*sin(923*j)**8)*k
  with T(x,y,z,j*754+t*.37):
   if j%3:
    P([CYN,MAG,'8f52f8'][j%3]+'40',-15,2,6,-16,12,17,k=WH+'ac',b=1)
    P('ffffff99',-14,2,6,-16,-6,1)
   else:
    E(0,0,6,7,'06334eaa',CYN,1);E(-2,2,2,2,WH)
def city(t,v=0,ang=-.05,red=.28):
 R(0,0,1280,720,V(0,720,'130921','591951','ec265d','f8834b'))
 with T(641,356,1,ang):
  for j in range(4):
   layer(('roof',j),-1020-v*(.14+j*.177),-750+j*43,2304,1140,lambda:row(j),.97)
 R(0,0,1280,720,G(300,0,840,720,'0a1e643d','0a186654','1807296a'))
 glow(198,355,601,'0099fa',.51)
 glow(1015,221,691,'fc125e',red)
def panel(x,y,s,col=WH):
 with T(x,y,s):
  for j in (2,1,0):
   P([col,MAG,N][j],6*j,-1+4*j,304+6*j,-2+4*j,292+6*j,48+4*j,-9+j*6,48+4*j,k=N,b=2)
def clock(x,y,u,z=1,p=1):
 with T(x,y,z,-.055):
  panel(-17,-35,1.02,N)
  txt(72,5,'IMPACT IN',22,WH,137,'Barlow Condensed',-.07,align=.5)
  txt(210,7,('%04.2f'%max(0,u))+' S',31,Y if u>=1 else RED,118,slant=0,align=.5)
def shock(t,events):
 for t0,color,k in events:
  if 0<=t-t0<.38:R(0,0,1280,720,al(color,k*exp(-14*(t-t0))))
def tapfx(x,y,t,col=Y):
 if 0<=t<.48:
  with T(x,y,1,-.17):
   for j in range(2):E(0,0,(22+122*t)*(j+1),(18+116*t)*(j+1),None,al(col,1-2.1*t),3-j)
   for i in range(6):
    with T(a=i*1.17):P(al(WH,1-2.31*t),21,0,49+88*t,-4,29,5)
def ticket(x,y,s,w,u):
 if u<0:return
 with T(x,y,.99,-.038):
  with clip(-25,-15,ease(u*4)*(w+58),100):
   P(N,1,2,w+17,8,w-2,64,-18,58)
   P(Y,-6,-4,w+7,0,w-7,53,-16,51,k=N,b=2.6)
   txt(w*.48,40,s,30,N,w-34,'Barlow Condensed',-.08,align=.5)

def window(t,happy=False,slide=0):
 # inside a moving train, with reflections across glass
 R(0,0,1280,720,V(40,723,'13153b','ffbd78' if happy else '2879aa','441551'))
 for i in range(12):
  x=i*120+slide*(56+34*sin(i))
  R(x,86,24,571,H(x,x+24,N,'fdba7f',N))
  if i%2:
   E(x,319,75,84,N);R(x-107,381,214,333,N,r=87)
 R(0,87,1280,15,WH)
 glow(601,175,542,Y,.6)
 with T(603+slide*39,398+slide*34,.96+.035*sin(t),-.11*slide):
  z=sm(t/.8)
  human(0,0,0,1.18,-.07-.12*z,-.08-.07*z,.09*sm(t*.62),blink(t,1.44),.012,.77*z if happy else .03,.12 if happy else .24,.05 if happy else .91,cold=.52)
  D('M-175 -96 Q-174 -267 0 -274 Q164 -268 171 -96Z',G(-124,-155,115,-180,'b3262b','ffaf16','fff085'),N,4)
  for j in range(-6,7):Q('a8303b8c',4,j*9,-262,j*27,-215,j*28,-103)
  D('M-181 -115 Q-10 -154 174 -121 L176 -52 Q19 -85 -181 -42Z',H(-150,161,'b92c2c','ffb818','ffe769'),N,5)
  E(80,-95,24,23,RED,WH,2);txt(80,-80,'B',31,WH,23,slant=0,align=.5)
  D('M-402 449 L-344 292 Q-204 218 -161 170 L-73 193 Q-8 231 93 183 L171 173 Q292 279 355 285 L449 484Z',H(-267,285,'83183c','f76e13','ffce33'),N,7)
  D('M-177 158 Q-132 116 -58 129 Q5 161 65 126 Q114 126 169 163 L139 232 8 265 -128 235Z','e25324',N,5)
  Q('ffca5b',5,-157,161,4,276,154,163)
  Q('902443',3,-151,189,12,294,147,181)
  for i in [-1,1]:
   L('673056',3,86*i,214,89*i,305)
   L(WH,5,87*i,281,88*i,304)
  L('ffbe40',5,6,261,8,418)
  # small hand held against glass
  dy=(-54*sm(t)+35*(1-z))+ (9*sin(t*19) if happy else 0)
  knock=sum(exp(-((t-q)/.087)**2) for q in (1.07,1.54)) if happy else 0
  with T(268-15*knock,108+dy+slide*105-28*knock,1+.08*knock,-.08+.19*slide):
   R(-51,61,111,213,'e34d17',N,4,23)
   D('M-33 73 Q-48 29 -89 6 Q-97 -11 -81 -17 L-44 -1 -74 -68 Q-71 -85 -56 -77 L-23 -22 -37 -100 Q-33 -116 -18 -106 L3 -31 9 -113 Q18 -127 29 -110 L27 -29 49 -91 Q63 -100 69 -82 L51 25 35 73Z',G(-43,-83,62,62,'ffb979','bd5740','69243b'),N,4)
   Q('763147',3,-28,5,0,-18,35,3)
   Q('ffba86',2,-32,13,6,6,-6,51)
 R(0,0,1280,720,V(57,622,'69417e6a','098fde23','16419e73' if not happy else 'dd375541'))
 for j in range(3):
  x=((t*88+271*j)%1662)-530
  P('fff4ef22' if j!=1 else 'fff4ef0f',x,690,x+354,0,x+421,0,x+83,690)
  L('fff8ff52',3,x+98,690,x+446,0)
 for i in [-1,1]:
  with T(640,360,i,0,1):
   D('M-11 -309 L390 -309 Q495 -309 495 -204 L495 172 Q495 292 411 292 L-11 292 -11 426 655 426 655 -387 -11 -387Z',H(455,640,B,'886088','193564'),N,6)
   I('M0 -301 L394 -301 Q482 -301 482 -199 L482 173 Q482 279 393 279 L0 279',5,'4bd5f4')
 if not happy:
  rain(t*.09,.7,.57)
  for j in range(127):
   x=188+j*467%886
   y=128+(774*sin(j*541)+t*(7+21*cos(j)**6))%468
   r=1+2.8*cos(j*89)**6
   E(x,y,r,1.57*r,'051a475a','bdf9ff72',.63)
   if r>2:
    L('cbfafa35',1,x,y,x+1,y-3*r-22)
    E(x-.43*r,y-.61*r,.38*r,.41*r,WH+'d4')
def gate(x,y,z,aperture,t):
 with T(x,y,z):
  for side in (-1,1):
   with T(234*aperture*side,0,side,0,1):
    R(0,-421,1033,872,G(95,-384,170,280,'442346','bc5260','f79552','51234b',N),N,7)
    R(5,-384,224,768,None,N,5,19)
    R(27,-270,178,332,'2e1932',N,9,39)
    R(38,-260,156,311,V(-260,64,'c44d50','ffbf56','fffaad'),'894954',4,33)
    P('fff4ba5e',42,-221,193,-122,193,-85,42,-183)
    L('fff6d5',5,10,-377,10,366)
    for i in range(12):R(243,96+12*i,823,6,'fea8627f',N,1)
    for i in range(2):
     X=268+i*258;R(X,-283,235,340,B,N,8,39)
     R(X+12,-263,211,309,V(-263,46,'ff9346','fff285','b4423d'),N,1,32)
     L('6e2134',4,X+11,-124,X+221,-124)
    R(285,-364,187,54,N,'f68659',3,7)
    txt(378,-327,'LAST TRAIN',24,Y,157,slant=0,align=.5)
    R(238,-371,11,765,N);R(244,-379,4,779,'fe9a3e')
  R(-1109,372,2218,88,N);R(-1109,370,2218,10,Y)
  glow(0,-98,552,Y,.25)
def abyssline(t,rt,snap=0):
 city(rt,105*sin(t*.32),.14)
 rift(316,383,274+18*cos(t),rt,.77,-.25)
 track(743,343,.93,-.05,1)
 with T(40,520,1,.19):track(-1773,0,.8,0)
 train(477+17*cos(.37*t),367+9*sin(t*.5),.78,-.49-.036*cos(t))
 bits(rt*.51,.83)
def storm(t):
 for i in range(5):
  with T(418,373,1,i*1.37+.039*t):
   bolt(175,0,996,-46,t+.011*i,RED if i%2 else MAG,3.1)
def travel(t):
 if t<2.5:
  u=t/2.5
  city(t,60*u,-.14);focus(5)
  # time reflected inside a single drop
  x=625-89*u;y=291+162*u**3;r=133+96*u+1040*sm(3*u-2)
  rain(t*.44)
  with T(x,y,r/223,.14-.33*u):
   E(0,0,222,222,rad(38,-57,319,'2c68bb','030b24','8c3264'),CYN,3)
   with clip(-221,-221,442,442,221):
    rift(-28,54,174,t*.3)
    train(-55,24,.46+u*.22,-.435,extent=.69)
    E(0,0,221,221,rad(-13,0,232,'160edf00','33265400','0986a66c','d4ffffb7'))
   D('M-199 -32 Q-160 -184 -31 -193 Q-161 -155 -199 -32','ffffffbe')
   E(-113,-127,18,11,WH);star(-99,-140,31)
   Q(WH,4,97,189,172,142,188,62)
  if t<1.91:ticket(70,576,'BROOKLYN   /   11:59 PM',357,t-.21)
  shock(t,[(2.38,WH,.74)])
 elif t<6.5:
  u=(t-2.5)/4;v=sm((t-4.16)/2.31)
  city(t,102*u,.07+.075*u)
  rift(343,405,371*ease((t-2.72)/2),t,.86,.2)
  if t>3.19:storm(t)
  track(596+137*v,439-56*v,.93,-.045,1)
  track(-1600-120*v,481+v*92,.804,.014+v*.04)
  train(992-u*534,320-54*u+v*91,.54+.22*u,-.046-.427*v)
  spark(706,400,t-4.09,Y,108)
  spark(581,425,t-4.63,WH,88)
  rain(t)
  if t>4.08 and t<4.96:comic(358,243,'KRRRAK',82,510,Y,-.19,ease((t-4.08)*10))
  shock(t,[(4.1,Y,.58)])
 elif t<8.58:
  u=(t-6.5)/2.08
  canyon(t,1568*u,-.56+u*.82,700,329,1)
  v=sm(u)
  pts=cast(0,steps(u,(0,'up'),(.37,'pend'),(.67,'kick'),(1,'letgo')),240+712*u,120+266*sin(pi*u),.46+1.13*u,-1.1+1.95*v,spin=(sin(u*5)*.36,0,0),hands=(0,2),trail=(-26,9))
  if u<.76:web(*pts[1],718,-616,t,5)
  streak(620,264,t,.89)
 elif t<11.5:
  u=(t-8.58)/2.92
  city(t,-73*u,.113)
  track(968,493+.0,.65,-.148,1)
  train(588-158*u,330+65*u,.75,-.34-.14*u)
  pts=cast(1,morph('swan','hold',sm(u*3)),940+64*u,150+36*u,.63+.11*u,-.45,mir=-1,hands=(0,1))
  v=clamp((t-10.24)*3)
  if not v:web(*pts[1],588-158*u,359+65*u,t,4.8,WH,22*sin(8*u))
  elif v<1:
   for i,(xx,yy) in enumerate([pts[1],(588-158*u,359+65*u)]):
    web(xx,yy,mix(655,xx,v),mix(314,yy,v),t,4.8,WH,(1-i*2)*164*sin(pi*v))
   burstfx(t-10.24,658,308,.7)
  if 10.25<t<11.13:comic(667,302,'SNAP!',59,246,WH,-.2,ease((t-10.25)*9))
  if v: spark(661,316,t-10.24,WH,95,.69)
  rain(t)
  shock(t,[(10.25,RED,.38)])
 elif t<14.25:
  u=(t-11.5)/2.75
  city(t,u*172,-.24);focus(5)
  burst(408,322,t,CYN+'5b',27)
  cast(1,'hold',419,586,3.04+.65*u,-.094,head=(.79-.9*ease(u*1.8),-.02+.16*cos(7*u),.14),lid=.25+.75*ease(u*4),hands=(2,1))
  rain(t,.7)
  letter(739,172,'MILES!',205,t-11.68)
  letter(791,282,'ONE SECOND',314,(t-12.1)*3)
  letter(847,373,'TO IMPACT!',294,(t-12.54)*3,Y)
 elif t<16.25:
  u=t-14.25;window(u)
  if u>.9:clock(142,555,1.24-u*.12,1.02)
 elif t<19:
  v=sm((t-16.25)/1.16);u=(t-16.25)/2.75
  chasm(t*.17,698,330,.16*t)
  cast(0,steps(v,(0,'reach'),(.71,'nose'),(1,'bow')),617,447-132*u,2.44-.98*v+.32*u,-.38+u*.62,spin=(.41-.59*v,-.26+.35*v,0),lid=1-.66*sm(3*u-1),hands=(5,1))
  if t<17.25:glitch(t,.6*(1-v))
  else:bits(t*.13,1.6)
  clock(974-42*u,607,1,1.04)
  shock(t,[(17.16,WH,.93)])
 elif t<22:
  u=t-19
  with T(640,361,1.076+u*.058,.092-u*.088):
   d.c.translate(-637,-360);abyssline(19+u*.079,.66+u*.016)
   cast(1,'swan',926,229,.37,-.35,hands=(0,1))
   cast(0,'bow',889,481,.53,.24,spin=(.4,0,.2),head=(-1,.09,-.25))
  clock(75,156,1)
  if 19.41<t<21.75:letter(425,151,'Time stopped?',309,(t-19.41)*3.5,WH,1)
  if t>20.3:glow(1301,366,852,Y,sm((t-20.3)*.7))
 elif t<25.75:
  u=(t-22)/3.75
  chasm(t*.22,833,365,.05*t,.37,.75,True)
  rift(920,318,377+128*u,t,.8,.2,False)
  # light tracks materializing
  for j in range(6):
   x=1667-518*j
   L(al(Y,.37+.54*abs(cos(2*t+j))),4+j*.45,919,361,x,822)
  train(901-573*u,322+87*u,.11+1.21*u*u,.08-u*.19,True)
  dust(t)
  if t>25.17:flare(111+712*(t-25.17),391,2.34*(t-25.17),t,Y)
  shock(t,[(22,WH,.7)])
 elif t<28.25:
  u=(t-25.75)/2.5;city(t,u*34,.14);focus(8)
  glow(1127,227,831,'ff9a35',.93)
  cast(0,'stand',482,648,3.95+.61*u,.13,head=(-.71+1.37*sm(u*1.66),.22-.28*sm(u*2),-.068),lid=.31+.69*sm(u*2),hot=sm(u*1.5))
  bits(1+u*.3,1.22)
  for j in (26.21,26.64):
   if j<t<j+.43:
    tapfx(951,298,t-j)
    comic(999,239,'TAP',47,152,Y,-.18,ease((t-j)*14),3)
 elif t<31:
  u=(t-28.25)/2.75
  R(0,0,1280,720,V(40,606,'a13f48','ffe999','ffbb32'))
  gate(523+181*u,351,1.04-.14*u,sm(u*2.3),t)
  glow(664,333,354,Y,.74*sm(u*2.1))
  dust(t)
  cast(0,steps(u,(0,'low'),(.33,'pre'),(.66,'up'),(1,'glide')),1097-477*u,459-211*sin(2*u),1.13-.76*u,.33-u*.6,spin=(3.14+.4*cos(3*u),.1,.02),hot=.94)
  R(0,0,1280,720,al('fff8d7',sm((u-.85)/.15)))
 else:
  corridor(t-31)

def chrome(x,w=17,light='ffd89a'):
 R(x-w/2,-116,w,964,H(x-w/2,x+w/2,N,'905172',light,'da8949','56274e',N),N,.8)
 R(x+w*.23,-100,w*.1,949,'ffffbc83')
def corridor(u):
 x=669-91*sm(u*.2);y=303+27*sin(u*.59)
 with T(x,y,1,-.121+.183*sm(u*.21)):
  R(-1200,-830,2400,1550,rad(0,0,935,'ffc371','ac4144','331430','0e0b26'))
  P(V(0,543,'e65548','8c2d47','341738',N),0,0,-858,650,858,650)
  for j in range(13):
   r=(j-6)*93
   L('f2855344',2,0,0,r,660)
  for s in (-1,1):
   with T(0,0,s,0,1):
    for i in range(2):
     k=(.41+i*.36)
     P('fff9c1',0,0,k*700,-777,k*743,-777)
     L('ffac628f',22,0,0,k*720,-777)
    for i in range(12,-1,-1):
     q=i-float(u*.82%2);z=560/max(.18,q+.51);w=560/max(.18,q+1.51)
     P(N,w,-w*.7,z,-z*.7,z,z*.45,w,w*.45)
     P(G(w,-w*.49,z,z*.3,'fb4657','ffae54','fff4a6','e35341'),w,-.63*w,z,-.63*z,z,.21*z,w,.21*w)
     for b in range(4):
      g=mix(w,z,.15+b*.24)
      L('78255474',g*.019,g,g*.2,g,-g*(.2+b*.079))
     P('421536c7',w,-w*.26,z,-z*.26,z,-.22*z,w,-w*.22)
     P('6f2345',w,w*.21,z,z*.21,z,.52*z,w,.52*w)
     P('ec633d',w,.49*w,z,.49*z,z*.72,.55*z,w*.72,.55*w,k=N,b=z*.005)
     P(V(.48*w,.64*z,'ec7349','80253d','2a1032'),z*.72,.56*z,w*.72,.56*w,w*.72,.753*w,z*.72,.753*z,k=N,b=2)
     P('ff974626',w*.69,.73*w,z*.69,.73*z,-.2*z,.91*z,-w*.2,.91*w)
     if i%2==0:
      R(z*.69,-z*.91,z*.026,z*1.67,H(z*.69,z*.716,N,'fffabc',N))
      R(z*.97,-z*.71,z*.047,z*1.27,'331232')
      L('2b112f',z*.012,.556*z,-.911*z,.571*z,-.524*z)
      E(.571*z,-.492*z,z*.039,z*.058,None,'220b2d',.013*z)
    L(Y,2,26,32,940,1171)
    L('ffe487',4,0,0,1292,-920)
  R(-67,-66,134,126,'561d33',N,3)
  R(-31,-59,62,109,Y,N,3,7);R(-28,-46,56,63,'fffcca',r=5)
  glow(0,0,313,'fff5a5',.68)
  human(1,243+44*u,159-24*u,.61+.104*u,-.68,.16,-.04,1,.01,.05,.0,.02,0,.13,0)
  if u<4.4:
   cast(0,'stand',-420-88*u-490*sm((u-2.2)/1.3),104+abs(22*sin(u*5)),2-.23*u,spin=(2.68+.11*sin(u*2),.04,.0),head=(-.38,.06,-.16),hot=1)
  for j in range(2):
   k=(u*1.48+1.37*j)%2.74
   if k<1.32:chrome(750/(1.65-k),37/(1.65-k))
 dust(u,.0,.95)
 for at in [3.38,3.83]:tapfx(986+u*47,423,u-at)
 if u<1:R(0,0,1280,720,al('fff8d7',1-ease(u)))
def beyond(t,r):
 R(-124,0,1550,720,V(60,641,'481555','ce3464','ff8a54','ffe98e','ff9a55'))
 for j in range(2):
  for k in range(25):
   x=(k*67-t*(25+53*j))%1675-226
   y=414+71*j+79*sin(65*k+11.81*j)
   R(x,y,75+22*sin(k),611-y,'931e6026' if not j else '81255256')
   for l in range(3):R(x+12+l*15,y+14,9,33,'ffd4727c')
   if k%6==1:tank(x+32,y,.34,'9a305063','ffdf9488')
 E(537-102*cos(.27*t),381,122,122,'fff6b0')
 glow(564,371,388,'ffdb76',.81)
 if r>0:
  R(0,0,1280,720,al('48115b',r*.67))
  rift(492-175*sin(t*.51),341,r*426,.6*t,1,.2)
  for j in range(3):bolt(480,389,640+j*281,12,t+j,MAG,r*2.9)
 for j in range(4):
  x=(t*176+j*503)%1976-261;R(x,-51,24,792,'30123349');R(x+8,-68,6,816,'ffba6882')
def cabin(t,off=0,r=0,blur=3):
 beyond(t,r)
 with T(off,0):
  for x in [-767,42,851,1660]:
   R(x-19,43,61,563,'331434',N,7,9)
   R(x-11,43,32,481,V(46,422,'b3423b','ffad64','9c3844'))
   chrome(x,18)
   R(x+42,47,748,470,None,'190d29',16,32)
   R(x+49,54,734,457,None,'f79f68',4,26)
   R(x+36,191,764,15,'1b1132',N,3)
   L('dcc0a8',3,x+45,206,x+778,206)
   for j in range(4):
    X=x+91+j*193
    with T(X,58,1,.11*sin(t*1.42+j)):
     R(-8,-25,16,68,N);E(0,61,24,27,None,N,11);E(0,60,24,27,None,'b35d58',2)
  for x in range(-322,2094,809):
   R(x,88,204,25,'402132',N,2,4)
   for i in range(8):
    L('fda461',2,x+12+i*21,99,x+33+i*21,99)
    E(x+11+i*21,99,3.6,3.6,WH if i!=5 else RED)
   for i in range(9):E(x+i*80,503,2,2,'e6b28c')
   for i in range(3):
    X=x+133*i
    P('ffd59723',X,499,X+146,100,X+212,100,X+61,499)
    L('ffefcc42',2,X+69,501,X+225,100)
  R(-590,-15,2740,98,V(0,73,N,'9c3850','20112d'),N,5)
  R(-590,510,2740,242,V(515,716,'7e2749','f96535','ae2742','351030'),N,12)
  for i in range(-3,8):
   X=i*245
   R(X,537,237,166,H(X,X+229,'7e1b3b','ed6433','e84c30','a52939'),N,5,33)
   Q('ffb85f',5,X+17,575,X+66,535,X+212,558)
  L('ffae74',4,-499,523,1942,523)
 R(0,0,1280,720,V(0,683,'2a093961','ffe2a600','9c143638'))
 focus(blur)
def halation(t,p=.38):
 # short bars of sunlight cast by passing girders
 v=sm(sin(.37+t*3.53)*.61+.39)
 glow(638+307*sin(t*.24),357,723,Y,p*v*.83)
 for j in range(3):
  x=(t*329+92*j)%2388-931
  P(al('ffb964',v*p*[.63,.25,.42][j]),x,689,x+366,26,x+409+j*27,26,x+57+j*21,689)
 dust(t,False,.75)

