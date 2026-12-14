from dive import *
from stage import lib,address
import cairo
# Cinematography for the Brooklyn prologue.
def windows(seed):
 r=random.Random(354+seed)
 n=seed
 x=0
 colors=['83e7ff','ff804d','ffc834','ff8492','ff3168','556aff','9afaf3']
 while x<2336:
  w=r.uniform(40,128)*(1+n*.288)
  z=r.uniform(21,226) if n==1 else r.uniform(214,508) if n==2 else r.uniform(401,662)
  if x<237 or x>1781:z-=141
  a=r.choice([N,'141439','300839','210c40','290935'])
  b=r.choice(['44335e','671156','063961','0b4e80','2d246d'])
  lit=r.choice(colors)
  R(x,z,w,1190-z,V(z,1050,b,a,N),N,3)
  R(x,z,w*.71,1190-z,G(x,z,x+w,855,a,b,a))
  L(lit,1.9,x+w-1,1104,x+w-1,z,x,z)
  R(x+4,z-12,.62*w,12,a)
  for j in range(r.randint(1,5)):
   X=x+r.uniform(.02,.78)*w
   ht=r.uniform(9,106)
   L(a,1.8,X,z,X,z-ht);L(a,1,X-7,z-ht+9,X+9,z-ht+9)
   if ht>70:
    E(X,z-ht,2.25,2.25,'ffe1d7')
    glow(X,z-ht,21,RED,.96)
  if r.random()<.28:tank(x+w*.34,z-2,.56+n*.19,a,lit)
  ww=w/r.randint(5,13);dy=ww*.94+5.4
  for j in range(int(min(40,(1064-z)/dy))):
   if j%4==0:R(x,z+j*dy+3,w,2,N+'af')
   c=r.choice([lit,'ffdc8a','ff2877','7c75b6','5067c9'])
   for k in range(int(w/ww)):
    m=r.random()
    co=c if m<.23 else lit if m<.32 else N
    X=x+ww*(k+.12);y=z+dy*j+8
    R(X,y,ww*.66,dy*.62,co+('89' if k*ww<w*.68 else 'd8'))
    if m<.19:
     L(WH+'b4',.8,X,y+2,X+ww*.56,y+2)
     L(a,.92,X+ww*.36,y,X+ww*.36,y+dy*.62)
   if j%7==3:L(lit+'72',1,x,y+dy*.72,x+w-1,y+dy*.72)
  if n==3 and w>144:
   with T(x+w-29,z+62):
    R(0,-6,40,198,a,lit,2,5)
    for j,c in enumerate('METRO'):txt(19,33+36*j,c,27,lit,20,slant=0,align=.5)
    glow(26,93,109,lit,.23)
  x+=w+r.uniform(2,22)
def towers(t,pan=0,angle=0,pitch=0,bright=1):
 R(0,0,1280,720,G(108,0,1008,574,'07193b','09477b','571979','f82363'))
 with T(640,360,1,angle):
  for l in range(1,4):
   layer(('Midnight',l),-1124-pan*(.107*l*l),-534+pitch-7*l,2372,1194,lambda:windows(l),.92)
   if l<3:R(-1256,-884,2410,1753,H(-571,628,'100c567e','073d7348','a30e455a'))
  for k in range(8):
   x=(270*k-pan*.43)%1849-904
   y=116+144*sin(k*29)+pitch
   col=[CYN,RED,'3936ff',MAG][k%4]
   glow(x,y,115+79*sin(97*k),col,.38)
   L(col+'b3',1.4,x,y+15,x,y-107)
  glow(-358,-61,512,'1d66ff',.41*bright);glow(420,-83,573,'ff1378',.47*bright)
def rainfield(t,tilt=.25,mult=1,amount=.72,count=433):
 for i in range(count):
  z=.27+.91*(i*146.73%1)**2
  h=(12+32*z)*mult*z
  y=(i*313.13+t*(627+920*z*z))%997-114
  x=(i*791.772-y*tilt-t*z*147)%1513-99
  P(al('a5ecff' if i%3 else 'ffcbe8',amount*z*(.46+.32*sin(i*244))),x,y,x-h*tilt-1.37*z,y+h,x-h*tilt+.35*z,y+h*1.04)
  if i%31==0 and z>.66:glow(x-h*tilt,y+h,9*z,CYN,.27)
def wash(t,brightness=1):
 # water running down a pane with sodium and blue-light caustics
 r=random.Random(729)
 for j in range(167):
  v=r.random()
  x=r.uniform(-24,1318)+1.41*sin(j+t*4)
  y=(r.random()*851+t*(19+117*v**5))%851-64
  radius=.87+v*v*5.51
  with T(x,y,radius,.17):
   if v>.77:Q('eeefff45',.21,.36,-1.5,-.08,-3,.22,-6*r.random()-1)
   E(0,0,.72,1.25,'100c2e45','6ab2e487',.13)
   E(-.26,-.52,.186,.254,al(WH,.95*brightness))
   Q('c7f9ffd2',.137,.21,1,.69,.79,.62,-.28)
def flight(t,roll=.0):
 for j in range(32):
  h=sin(j*983)*392
  l=591*(.64+.37*cos(j*91))
  x=(1129*j-t*(1140+l*2))%2683-1062
  with T(x,h+339,1,roll):
   co=(WH,Y,CYN,RED,'6c43ff')[j%5]
   P(co+'5a',0,0,l*.71,2+j%3,l,1)
   if j%4==0:glow(l,0,144,co,.35,.02)
def lens(t):
 original=d.c
 p=C.ImageSurface(C.FORMAT_ARGB32,1224,888)
 c=d.c=C.Context(p);c.set_line_join(C.LINE_JOIN_ROUND)
 c.scale(1224/1280,888/720)
 R(0,0,1280,720,V(0,701,'0d0b3c','412665','f24661','0a1335'))
 rift(591,366,354,t,.81,.111)
 track(-242,428,.82,-.11)
 train(586+62*t,378, .87+.32*t,-.22,extent=.79)
 streak(625,374,t,.38,CYN)
 for q in [496,666]:flare(q,464,1.36,t,CYN)
 d.c=original
 lib.bindtex(10,address(p),1224,888)
 return p
def close(t):
 u=t/1.29167
 # Dolly off Miles' lens into the moving city
 towers(t,95*t,.13-.22*u);focus(4.6)
 flight(t,-.29)
 z=5.79+13.43*(1-sm(1.1*u+.06))
 a=.11-.24*sm(u)
 p=lens(t)
 v=sm(1.16*u)
 head=(-.524+.827*v, .112-.177*v,.018+.09*v)
 cast(0,'hold',641-24*z+95*v,369+66.8*z,z,a,head=head,lid=.99-.67*sm((u-.53)*3.6)+.46*sm((u-.842)*6),root=(0,-67,23),hands=(2,2),fl=961)
 lib.bindtex(10,None,0,0)
 # Passing reflections and a moving pin of cold light
 glow(128,306,524,'2452f1',.24);glow(1243,81,614,'ff0f5a',.27)
 rainfield(t,.52,1.16,.43,211)
 if u>.74:flare(275+867*(u-.74)*3.55,345,.17+1.06*sin((u-.74)*11.8),t,CYN)
def kid(t,second=False):
 u=(t-14.125)/2.125 if second else (t-31/24)/(3.25-31/24)
 with T(572 if not second else 645,365,1.12+.47*sm(u) if not second else 1.4-.31*sm(u),(.058-.082*u)*(-1 if second else 1)):
  d.c.translate(-643,-377)
  window(.76+u*1.125 if second else u*.87,False,.27*sm(u) if second else 0)
  with clip(168,84,940,543,89):
   # reflections on the far end of the carriage window
   d.c.push_group()
   flight(t,-.29)
   cast(0,'swan',291+71*u,404-96*u,.777+.333*u,.25-.6*u,spin=(.14,-.041,.09),head=(.57,.002,.14),hands=(0,1))
   web(318+72*u,278-97*u,486,-100,t,4)
   d.c.pop_group_to_source();d.c.paint_with_alpha(.23 if not second else .1)
   glow(400-u*371,271,369,CYN,.22)
   wash(t,.81)
 rainfield(t,.25,1,.4,111)
 if not second:
  letter(826,143,'Can you',213,(t-1.422)*4,WH,-1)
  letter(864,227,'catch us?',242,(t-1.963)*5,WH,-1)
 else:
  clock(105,601,1+.26*(1-u),1.12)
  if u>.8:glow(616,431,791,'ee0b6c',.52*sm(5*u-4))
def hook(t):
 if t<31/24:close(t)
 elif t<3.25:kid(t)
 elif t>=14.125:kid(t,True)
 else:
  from rush import runshot
  runshot(t)
