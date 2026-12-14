from summer import *
from second import outer_view
def saved(t):
 # on the vinyl, a palm settles beside the photo
 u=(t-74.0)/1.42
 with T(631,369,1+.11*sm(u),-.06-.09*u):
  d.c.translate(-640,-360)
  cabin(t,-261,0,2.19)
  R(-280,12,1917,732,V(21,615,'290d2d','e04f38','942436','ff6932','300b32'),N,9)
  R(-180,20,1640,354,V(28,370,'f9b258','c92834','ff8032','601435'),N,5,34)
  P('ffe0a637',-100,304,-251,25,851,28,413,360)
  for j in range(4):
   x=j*507-234
   R(x,30,490,312,G(x,221,x+386,236,'9c2d36','ef6532','ffaa5a','d22a35','692032'),N,5,63)
   Q('ffd978',7,x+29,87,x+51,39,x+417,55)
  R(-134,354,1548,41,H(-130,1235,'1c0e25','c29480',N,'ff995d','601226'),N,6)
  for j in range(4):
   with T(0,0):
    x=-162+j*534
    P(V(392,721,'883039','fd8535','cc392e','55112a'),x,387,x+514,387,x+621,840,x-116,846,k=N,b=4)
  R(-151,347,1646,463,V(359,712,'390c36ae','cc292500','37082b71'))
  with T(438,478,.435,-.142,.304):
   photo(0,0,1,-.12,False)
  for j in range(4):
   x=-47+j*110-140*u
   P('ffe3a22c',x+128,824,x+715,-167,x+788,-161,x+166,817)
 v=sm((u-.06)*2.45)
 reaching(1290-417*v,219+125*v+76*exp(-((u-.51)*8)**2),3.42,1.19+.012*sin(t*3),.34+.41*sm(u*2),.86,.22)
 glow(443,121,464,'ffb346',.48);dust(t)
def lean(t):
 u=(t-75.42)/4.91
 z=sm(2.47*u)
 v=sm((u-.38)*1.89)
 q=1+.103*sm(u*1.7)+.157*v
 # The nearer shoulder drifts a little after they settle.
 x=163+389*z+10*v; y=222+192*z+10*sin(t*3.23)*z
 X=849+19*u-22*sm(u*2);Y1=333+18*z
 u1=sm((t-76.45)/1.14)
 xx=639+(x-637-189)*q
 yy=360+(y-354-14*v+147)*q
 def arm(behind):
  if t<=76.45:return
  d.c.push_group()
  if not behind:glow(xx+19,yy+28,78*q,'180c24',.38,.61)
  reaching(xx+128*(1-u1),yy+203*(1-u1)-28*sin(u1*pi),2.03*q,-.86+.17*u1,.23+.685*u1,.65,.05,behind)
  d.c.pop_group_to_source();d.c.paint_with_alpha(sm(11*u1))
 with T(639,360,q,-.029+.059*v):
  d.c.translate(-637,-354-14*v)
  cabin(t,-232+91*u,.23*sm((u-.77)*3),3)
  human(1,X,Y1,1.055,-.93+.46*z+.16*v,.119+.096*sm(u*2)-.21*v,.061+.172*z-.14*v,.98-.916*sm(3*u-.81)+.758*sm(6*u-4.11),-.1,.56+.19*z-.52*v,.025,.09+.43*v,.0,.06)
  arm(1)
  human(0,x,y,1.038,-.8+.65*z-.145*v,.123-.12*z-.109*v,-.385*z+.07*v,.96-.943*sm(4*u-.91)+.53*sm(5*u-3.74),.03,.73*z-.68*v,.03,.24+.42*v,.056+.23*z,.11,flip=-1)
 arm(0)
 halation(t,.39)
 if t>78.76:letter(73,149,'One more stop?',345,(t-78.76)*3.34,WH,1)
def answer(t):
 u=(t-81.4166)/1.463
 cabin(t,-260+51*u,.57+.26*u,6)
 human(1,769+49*sm(u),358+67*u,1.69+.39*u,-.77+.21*sm(u),.081+.115*sm(u),.11,blink(u,.225),.047,.41-.23*sm(1.11*u),.03,.54,.054+.06*u,.16+.29*u)
 halation(t,.25)
 letter(183,200,'I wish.',217,(t-81.555)*4,Y,1)
def boarding(t):
 if t<74:family(t-10)
 elif t<75.42:saved(t)
 elif t<80.332:lean(t)
 elif t<81.416:farewell(70+(t-80.332)*2.38)
 elif t<82.875:answer(t)
 elif t<90.25:family(t-10)
 elif 93.58<=t<94.25:
  # reverse on the unspoken part of the sentence
  u=(t-93.58)/.67
  cabin(t,-159,1,5.5)
  human(1,781-68*u,407,1.927,-.556-.071*u,.19-.17*u,.019,.9-.32*sm(u),-.14,.082,.028,.55,.078+.05*u,.46)
  glow(86,330,673,CYN,.22)
  halation(t,.11)
 elif 103.54<=t<105.51:
  # the same two taps at nine and now, aligned across a moving gutter
  tapclose(t-10,(94.03,94.52))
  amount=sm((t-103.54)*2.93)*(1-sm((t-104.83)*1.61))
  def memory(t):
   # match the 61.84 and 62.33 beats
   tm=61.84+t-104.03
   current=d.t;d.t=tm
   court(tm,8.3,blur=False)
   human(0,385,343,1.22,-.47,.097,-.078,.85-.84*sm(3*(tm-61.75)),.05,.32,.08,.19,.0,.06,flip=-1,young=1,mute=True)
   ball(99,593,179,.22)
   reaching(821-51*sum(exp(-((t-q)/.11)**2) for q in (104.03,104.52)),578,4.11,1.79,.75,.75,.05)
   for q in (104.03,104.52):tapfx(562,568,t-q)
   d.t=current
  if amount>.001:
   x=-211+758*amount
   path=[-5,-5,x+176,-5,x+63,244,x+97,236,x-156,730,-5,731]
   c=d.c;c.push_group();memory(t)
   g=c.pop_group()
   with mask(path):c.set_source(g);c.paint()
   for color,w in [(N,21),(Y,9),(WH,3)]:L(color,w,*path[2:-2])
   if amount>.75:
    for q in (104.03,104.52):
     if q<t<q+.39:comic(900,169,'TAP',52,184,Y,-.23,ease((t-q)*13),4)
 else:family(t-10)
