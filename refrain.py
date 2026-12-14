from worlds import *
def breakline(u,t):
 # Long lens on the coupling between the first car and the rest of the train
 city(t,83*u,.18); focus(5)
 with T(625+40*sin(pi*u),385,1.03+.21*sm(u),-.29+u*.18):
  L('a78bf4',18,-564,-76,-89,-76,214,29,781,29)
  gap=9+83*sm((u-.2)*1.89)
  h=226*sm((u-.19)*1.4)
  for k in (-1,1):
   with T(-gap if k<0 else gap,-46 if k<0 else -46+h,k,(-.085 if k<0 else .33)*sm(u),1):
    R(77,-415,940,589,V(-363,171,'245679','3f729e','6ba3bc','162247'),N,7,18)
    R(55,-398,52,554,H(53,114,N,'73568d','114875',N),N,4,6)
    for i in range(7):
     R(54,-372+78*i,35,17,N,'525684',2,3)
    R(119,-382,237,422,'253853',N,7,13)
    R(144,-343,187,259,V(-350,-62,'ff6e40','ffe484','ff7941'),N,9,17)
    with clip(146,-340,183,254,14):
     dx=55*sin(k+sm(u)*4)
     E(232+dx,-208,46,55,B)
     R(148+dx,-162,185,191,B,r=63)
     L(B,34,181+dx,-108,186,-213,175,-295)
     P('fff8c837',90,-50,284,-367,327,-366,190,-46)
    for i in range(9):R(88,55+11*i,915,4,'110d39')
    R(383,-67,661,53,RED);R(385,-11,615,11,WH)
    R(55,162,655,63,N,'3d4688',3)
    R(-16,171,165,49,H(-21,221,'111032','446ca1',N),N,8,7)
    E(6,192,16,16,N,'72bdec',3)
    for i in range(4):
     Q('0b0d24',9,75,199,-22+10*i,268+69*sm(u),-9+i*14,328+12*i)
     E(278+122*i,211,92,92,N,'536189',7)
     E(278+122*i,211,34,34,'353156','60588f',3)
  for s in (-1,1):web(-104,-201+s*43,100,-165+s*43+h,t,4,WH,110*(1-u))
  spark(-17,156,t-133.42,Y,174,1.16)
 rain(t,.68)
 if u>.27:comic(661,301,'KLAK',77,338,Y,-.28,ease((u-.28)*11))
def recoil(t):
 u=(t-135.75)/1.96;v=sm(u)
 city(t,219*u,-.13-.14*u)
 focus(4)
 rays(t,480,367,.76)
 zoom(580,358,1+.43*v, .033*sin(46*u)*u)
 pt=cast(0,morph('hold','draw',sm(u*1.54)),529+111*u,448+31*sin(u*3),1.86,-.22+.23*u,head=(.58-.42*v,.14+.24*sin(pi*u),-.14*u),hands=(2,2),lid=.55-.36*v)
 web(*pt[0],-327,-310,t,8,WH,15*cos(16*u))
 web(*pt[1],1414,722,t,9,WH,26*cos(16*u))
 if u>.68:burstfx(t-137.09,861,503,.42)
 rain(t,.38)
def unravel(t):
 u=(t-137.71)/1.79
 city(t,113*u,.27);focus(12)
 with T(655-95*u,359+87*u,1+u*.4,.42+sin(u*19)*.033):
  for i in range(18):
   v=sm((u-.026*i)*5.5)
   c=(WH,'88badf',CYN,'9d96ba','ffa488')[i%5]
   s=(i-8)*4;xx=59*cos(6.8*i)
   for k in (-1,1):
    x=xx+k*v*1184
    y=s+189*v*sin(i*11+u*7)
    Q(N,8,k*938,s,x+k*223,18*sin(i*7+33*u)+s,x,y)
    Q(c,5.8,k*938,s,x+k*223,18*sin(i*7+33*u)+s,x,y)
    if v>0:Q(c,2,x,y,x-k*47,y+29,x-k*85,y+38*sin(i*5))
  for i in range(56):
   a=i*2.39;r=90+u**2*(196+i*19)
   with T(r*cos(a),r*sin(a),1,a):P(WH,0,0,19,-1,119,4)
 burstfx(t-138.37,625,380,1)
 if .27<u<.81:comic(882,197,'RRRIP!',75,397,WH,-.14,ease((u-.27)*9))
 if u>.67:R(0,0,1280,720,al(N,sm((u-.67)*3)))
def brace(t):
 u=(t-139.5)/1.35
 R(0,0,1280,720,rad(637,361,809,'a12042','10062b',N))
 v=sm(u)
 cast(0,'hold',381-92*v,884+58*v,6.29+.89*v,-.15,head=(.64-.51*v,.23-.21*v,.08),lid=1-.9*sm(2*u)+.65*sm(2.5*u-1.57),hot=v)
 dust(t,False,.6)
 if u>.15:letter(785,158,'First beat.',249,(u-.15)*5,Y,0)
 if u>.41:letter(839,245,'Breathe.',208,(u-.41)*5,Y,0)
 R(0,0,1280,720,al(N,1-ease(u*3)))
def beat(t):
 u=t-140.85
 # Match the height of the emblem to the memory shot. The pair of rings becomes the hoop.
 tapclose(t,(141.12,141.61),True)
 R(0,0,1280,720,H(0,1001,'22062a56','ff5b1103','0a042eba'))
 if u>.14:letter(858,125,'Second beat.',301,(u-.14)*4,Y,0)
 if u>.71:
  comic(954,326,'MOVE.',105,454,Y,-.12,ease((u-.71)*8))
  for k in range(3):
   r=13+(u-.71)**2*(914+k*270)
   E(554,307,r,r,None,al(Y,.68-.2*k),6+k*5)
  glow(554,307,511*sm(u-.7)+1,Y,.67)
 if u>1.36:slash((u-1.36)*2.93,.8,WH)
def rally(t):
 u=(t-142.55)/1.8
 cloud(t,1)
 rays(t,648,369,.77)
 # simultaneous matching cuts
 for j in (0,1):
  with mask([-20,-20,701,-20,562,747,-20,747] if not j else [701,-20,1310,-20,1310,747,562,747]):
   X=194+21*u if not j else 1129-16*u
   if not j:
    cloud(t,0);rays(t,224,482,.44);burst(277,416,t,WH+'82')
   cast(j,'hold',X,644,3.54+.57*sm(u),-.01,mir=1-2*j,head=(.11+.54*sm(u*2-.21*j),.24-.29*sm(u*2.07),-.088),lid=.38+.62*sm(3*u-.3*j),hands=(2,1))
 L(N,22,701,-20,562,747);L(WH,7,701,-20,562,747)
 letter(72,102,'Gwen! The back!',342,u*7)
 letter(787,116,'On it!',192,(u-.47)*8,CYN,-1)
def weave(t):
 u=(t-144.35)/2.65
 k=1 if u<.49 else 0
 v=u/.49 if k else (u-.49)/.51
 canyon(t,1911+962*v,-.25+.29*v if k else .41-.74*v,531 if k else 866,315,1 if k else 2)
 rays(t,605,378,1.23)
 p=steps(v,(0,'swan'),(.33,'tuck'),(.6,'whip3'),(.78,'hold'),(1,'draw'))
 pt=cast(k,p,(873-256*v) if k else (312+313*v),275+83*sin(pi*v),.79+.56*v+.89*sm(v),(-1 if k else 1)*(.43-.51*v),spin=((1-v)*.87,.1,.3-.28*v),mir=1-2*k,hands=(2,1),trail=(22*(k*2-1),16))
 web(*pt[0],1671 if k else -350,-191,t,5)
 if v>.48:
  q=ease((v-.48)*4.5)
  X,yy=pt[1]
  web(X,yy,mix(X,-221 if k else 1635,q),mix(yy,576,q),t,6,WH,96*(1-q))
  if v<.92:comic(288 if k else 1008,235,'THWIP!',59,299,WH,-.19,ease((v-.48)*11))
def cradle(t):
 u=t-147
 growth=ease(u/1.26);dive=clamp((u-.78)/1.33); impact=max(0,u-2.11)
 spring=exp(-2.12*impact)*cos(7.89*impact)
 depth=dive**2*(108+118*spring)
 fall=dive**2*124+depth*.59
 y=218+fall; x=506+74*sm(u*.66)
 shift=sm((u-1.96)*.73)
 with T(640+12*sin(impact*41)*exp(-5*impact),361+24*sin(impact*36)*exp(-6*impact),1.14-.13*sm(u*.67),-.09+.09*sm(u*.45)):
  d.c.translate(-640,-360)
  city(t,69*u,-.035,.67-.6*shift)
  rift(513,376,344*(1-shift),t,.88,.13)
  track(931,303,.882,-.08,1);track(-1788,456,.832,.075)
  c=Y if impact else CYN
  # downward basket displacement, radius fixed at anchor points
  def grid(i,r):
   a=i*tau/18
   return (615+644*cos(a)*r,336+114*sin(a)*r+(1-r*r)**1.7*(102+depth*.76)-73*cos(a)*r)
  for j in range(18):
   xr,yr=grid(j,1)
   st=sm(u*2-j%3*.18)
   web(xr,yr,mix(xr,601,st),mix(yr,430+depth*.75,st),t,2.25,WH,18*sin(9*u)*(1-st))
  for s in (-1,1):
   if s==1:train(x,y,.622-.039*shift,-.42+.33*sm(u*.36),sag=(1-sm(u*.41))*92)
   for j in (range(9) if s==1 else range(9,18)):
    for k in range(1,9):
     r=(k/8)**1.43
     if r>growth:break
     a,b=grid(j,r);g,h=grid(j+1,r)
     L(WH,2.8,a,b,*grid(j,((k-1)/8)**1.43))
     Q(WH+'e5',1.84,a,b,(a+g)*.5,(b+h)*.5+11*r,g,h)
     if impact<.51 and impact>0 and k%2:L(al(Y,1-impact*2),4,a,b,g,h)
  for k in (0,1):
   tug=depth*.31
   pt=cast(k,morph('hold','draw',.22+.63*dive**2),124+1034*k+(1-k*2)*tug*.7,262+tug,.69,(-.49+.98*k)*(.59+depth*.0019),mir=1-k*2,hands=(2,2),hot=shift)
   web(*pt[0],-86+1454*k,-76,t,4.51)
   web(*pt[1],614,437+.76*depth,t,5,WH,25*spring*sin(17*u))
  if 0<impact<.84:
   burstfx(impact,589,527,1.51)
   for j in range(8):
    bolt(601,491,*grid(j*2,1),t+j,Y,4.1*(1-impact))
  shock(t,[(149.11,WH,.71),(149.56,Y,.23)])
  glow(643,265,737,Y,.52*shift)
 rain(t*.48,.56*(1-shift))
def rescue(t):
 if t<133:
  u=(t-130.5)/2.5
  city(t,120*u,.12-.08*u);rift(410,408,335,t,.76,.16);track(886,345,.81,-.14,1)
  x=731-135*u;y=296+87*u
  train(x,y,.57+.09*u,-.53+.22*sm(1.6*u),sag=66*sm(u*3-1.98))
  p=steps(u,(0,'bow'),(.31,'whip3'),(.67,'hold'),(.98,'draw'))
  pt=cast(0,p,114+164*u,287+80*sin(u*3),.68+.18*u,-.57+.4*u,hands=(2,1))
  web(*pt[0],-106,-141,t,4.3)
  if u>.27:
   a,b=pt[1];f=ease((u-.27)*5)
   web(a,b,mix(a,x,f),mix(b,y,f),t,5,WH,123*(1-f))
   if u<.67:comic(344,165,'THWIP!',61,292,WH,-.17,ease((u-.27)*8))
  if u>.48:burstfx(t-131.7,x,y,.43)
  rain(t,.4)
 elif t<134.55:breakline((t-133)/1.55,t)
 elif t<135.75:
  v=(t-134.55)/1.2;window(.72+v*.52,False,sm(v))
 elif t<137.71:
  with T():recoil(t)
 elif t<139.5:unravel(t)
 elif t<140.85:brace(t)
 elif t<142.55:beat(t)
 elif t<144.35:rally(t)
 elif t<147:weave(t)
 elif t<151.5:cradle(t)
 if t<149.99:
  sec=(.5515-.4715*clamp((t-130.5)/8.96))-.07*clamp((t-142.6)/6.73)
  clock(89,609,sec,.87)
def finale(t):
 if t<130.5:passage(t)
 elif t<151.5:rescue(t)
 else:resolution(t)

@lru_cache(1)
def compartment():return C.ImageSurface.create_from_png('bench.png')
def vacant(t):
 u=(t-165.25)/5.39
 R(0,0,1280,720,V(0,620,'fd7743','ffcf62','da2941'))
 with T(0,-233):
  beyond(t,0)
 focus(5)
 scale=1.013+sm(u)*.259
 plate=compartment()
 with T(640+21*u,331-59*u,scale,-.016+.017*u):
  d.c.translate(-640,-320)
  with T(s=1280/plate.get_width()):
   d.c.set_source_surface(plate);d.c.paint()
  from summer import photo
  with T(462,501,.234,-.122,.137):photo(0,0,1,-.115,False)
  R(-22,-60,1392,834,G(106,115,846,442,'e4335746','ffb32d0b','77055e1c','06092254'))
  for j in range(4):
   x=1393-2109*u+74*j
   P(al('ffbf80',.08+.052*cos(j)),x,760,x+471,0,x+507+29*j,0,x+36+29*j,760)
 glow(395-314*u,122,634,'ff9f4c',.57)
 dust(t*.51,False,1.16)
 if 165.87<t<168.29:letter(179,158,'Proud of you,',312,(t-165.87)*3.1,Y,0)
 if 166.67<t<168.29:letter(249,243,'little man.',243,(t-166.67)*3.46,Y,0)
 R(0,0,1280,720,al(N,sm((u-.889)*9.1)))
def resolution(t):
 if t<154:
  u=t-151.5
  window(u,True)
  letter(818,148,'You caught us.',311,(t-151.55)*4,WH,-1)
  for q in (1.07,1.508):tapfx(860,412,u-q)
  if u>2.05:glow(675,348,987,Y,.65*sm((u-2.05)*2))
 elif t<155.833:tapclose(t,(154.471,154.96),True)
 elif t<157.416: sunrise(134+(t-155.833)*1.26)
 elif t<161.25:sunrise(136+(t-157.416)*1.237)
 elif t<163.375:
  u=(t-161.25)/2.125
  skyline(t,147*u,52);focus(5)
  slip(655,394,1.42+.21*u,sm(4.7*u),.61-.43*sm(1.5*u),-.11+.18*sm(2*u),-.13,.63,.29+u*.68,.053,.74*sm(1.95*u-.52))
  halation(t,.43)
 elif t<165.25:sunrise(144.55+(t-163.375)*1.061)
 elif t<170.64:vacant(t)
 else:sunrise(146.54+(t-170.64)*1.024)
