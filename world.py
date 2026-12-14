from heroes import *
def sky(seed):
 r=random.Random(seed)
 R(0,0,2304,1140,V(30,870,'221458','562c94','cb528a','ff8560','ffce63','fffba9'))
 for i in range(128):
  x=r.randrange(2304);y=r.randrange(440);E(x,y,r.uniform(.4,1.5),1.5,'ffcdcf88')
  if i%10==0:star(x,y,r.randrange(2,9))
 for j in range(62):
  x=r.randrange(-500,2304);y=r.randrange(155,820);w=r.randrange(83,660);h=w*r.uniform(.028,.18)
  with T(x,y,1,r.uniform(-.21,.09)):
   co=r.choice(['ffe9a435','ff798e53','67326d38','4119712b'])
   P(co,0,0,w*.25,-h*.54,w*.33,-h*.5,w*.36,-h*.67,w*.46,-h*.63,w*.56,-h,w*.85,-h*.51,w,0,w*.36,-h*.18,w*.43,-h*.08)
   P('ffe79e59',w*.31,-h*.09,w,.5,w*1.12,h*.1)
   for i in range(4):
    u=r.uniform(.36,.96)*w
    L('ffdfb340',r.randrange(1,5),u,h*.18,u+r.randrange(6,91),h*.18)
 glow(1432,614,470,'ffaf47',.78);E(1432,614,129,129,'ffef9b')
 for i in range(6):R(1280,627+12*i,288,1+i,'ffba69')
def tank(x,y,s,f,rim):
 with T(x,y,s):
  for j in range(-2,3):L(f,3,10*j,y*0+4,11*j,-39)
  for j in (-1,1):L(f,2,j*22,2,-j*22,-26)
  R(-27,-70,54,47,f);R(20,-69,6,46,rim)
  P(f,-33,-69,0,-85,32,-69);L(rim,1.7,0,-85,32,-69)
  for j in range(4):L(f,2,-29,-62+j*11,28,-62+j*11)
  L(f,2,-33,-53,-33,0);L(f,2,-27,-53,-27,0)
  for j in range(8):L(f,1,-33,-1-j*7,-27,-1-j*7)
def row(n):
 r=random.Random(n+183)
 x=-43
 dark=['b75b7b','753773','351952','191139'][n]; mid=['ff947b','d34578','803679','482363'][n];high=['ffcc83','ff9262','ff6a56','e14b5e'][n]
 while x<2304:
  w=r.randrange(34,106)*(1+n*.36)
  y=round(644+r.uniform(-194,130)-w*.29+52*n)
  m=w*.27
  if x<1300 and n==0 and r.random()<.16:
   for i in range(8):
    R(x+i*w*.052,y-i*22,w-i*.104*w,55,dark);R(x+w*(1-i*.052)-6,y-i*22,6,37,high)
   L(dark,4,x+w*.5,y-125,x+w*.5,y-250)
  R(x,y,w,1200-y,V(y,y+390,mid,dark))
  R(x,y,w-m,1190-y,V(y,y+360,blend(dark,mid,.15),dark))
  R(x+w-3,y,3,1100-y,high)
  if r.random()<.36:tank(x+w*.3,y,.23+n*.18,dark,high)
  R(x+w*.41,y-11,w*.32,18,dark)
  L(high,2,x-1,y,x+w+1,y)
  for i in range(r.randint(1,5)):
   u=x+r.random()*w*.74;h=r.uniform(10,79)
   L(dark,1.6,u,y,u,y-h);L(dark,2,u-6,y-h*.65,u+10,y-h*.65)
   if h>63:E(u,y-h,2,2,RED)
  rows=r.randint(4,11);wx=w/rows;ht=wx*r.uniform(.94,2.1)
  for j in range(int((1096-y)/ht)):
   if j%4==0:
    R(x-2,y+j*ht+4,w+6,3,dark)
    R(x+w-m,y+j*ht+4,m,1,high)
   for i in range(rows):
    co=r.choice([high,'ffe090','ffd792']) if r.random()>.83-n*.02 else (mid if i<rows*.7 else dark)
    R(x+wx*(i+.28),y+ht*j+8,wx*.45,ht*.55,co+('b8' if co!=mid else '6a'))
    if n>1 and i%2:R(x+wx*(i+.29),y+ht*j+8,wx*.42,ht*.07,dark)
  x+=w+r.uniform(0,27)
def bridge():
 for i in range(2):
  with T(i*1160,0):
   co='371638';lh='ad4262'
   for j in range(2):
    for m in (-1,1):
     L(co,16,145+m*35,910,145+m*34,560);L(lh,3,153+m*35,878,153+m*34,559)
    for h in (575,684,748):
     R(105,h,80,18,co);R(105,h,80,2,lh)
   for j in range(3):
    Q(co,2,141+j*11,562,727,914+j*6,1302+j*11,561)
   for j in range(58):
    z=j/58;x=150+j*20
    L(co,1.1,x,562+704*z*(1-z),x,790)
   for j in range(12):L('381539',.5,136+j*6,559,99+j*9,801)
   R(0,789,1200,15,co)
   for j in range(66):R(j*18,785,6,4,Y if j%2 else RED)
def skyline(t,pan=0,pitch=0,roll=0):
 with T(640,360,1,roll):
  layer('sky',-1130-pan*.07,-569+pitch,2304,1140,lambda:sky(35),.85)
  for i in range(4):
   if i==2:layer('bridge',-967-pan*.32,-551+pitch,2304,1140,bridge)
   layer(('roof',i),-966-pan*(.12+i*i*.093),-535+pitch+8*i,2304,1140,lambda:row(i),.88 if i<2 else 1)
  glow(304-pan*.12,45+pitch,468,'ff803a',.51)
  for j in range(17):
   x=(t*38+144*cos(j*48)+j*49+260)%1800-900;y=sin(j*29)*61+22*cos(t*1.7+j)+pitch-123-abs(9-j)*6
   with T(x,y,.55+.4*sin(j)**2,.22*sin(j)):
    h=sin(t*11+j*4)*6
    Q('371447',2,-10,h,0,-3,0,2);Q('371447',2,0,2,1,-2,11,h)
  for i in range(3):Q(N,2.7,-905,-520+i*32,-270,-53+i*73,934,-442+i*43)
  for i in range(70):
   x=(sin(i*986)*600+t*(9+16*sin(i*4)))%1430-700;y=358-((127*i+t*(20+12*cos(i*7)))%755)
   with T(x,y,1,sin(t+i*41)):R(0,0,6 if i%4==0 else 2,2,'ffe7a9c7')
def ledge(t):
 R(-100,576,1480,180,V(575,720,'ff7d51','561749',N),N,4)
 for i in range(-3,12):
  x=i*150+53
  P('231238',x,577,x+5,577,x*1.45-302,746,x*1.45-314,740)
  for j in range(7):R(x+15+sin(i+j)*11,592+17*j,92+j*4,3,'140b2d61')
 R(-120,614,1540,120,V(614,722,'321747',N),N,3)
 R(-110,614,1500,4,'ff4482')
 for j in range(150):
  x=(j*163.17)%1280
  R(x,629+32*(j%4),76+j%3*15,29,'610d3334',N+'5e',2)
def streak(vx,vy,t,amount=1,k=WH,seed=3):
 r=random.Random(seed)
 with T(vx,vy):
  for i in range(132):
   a=r.random()*tau;l=(r.random()+t*r.uniform(.43,.99))%1;z=l*892+102
   with T(a=a):
    h=r.uniform(.3,3.6)*amount
    P(al(k,amount*r.uniform(.14,.81)),z,0,z+z*.48,h,z+z*.68,0)
def burst(x,y,t,co=Y,n=38,scale=1):
 r=random.Random(241)
 with T(x,y,scale,t*.16):
  for i in range(n):
   with T(a=i*tau/n+r.random()*.079):
    z=r.random()*150+62;h=r.uniform(1,22)
    P(co,z,0,1150,-h,1170,h*2)
def spark(x,y,t,co=WH,count=60,force=1):
 if t<0 or t>1.4:return
 r=random.Random(625);u=1-(1-t*.7)**2
 with T(x,y,force):
  for i in range(count):
   a=r.random()*tau;l=r.uniform(83,826);s=r.uniform(1,9)*(1-t*.7)
   with T(u*l*cos(a),u*l*sin(a)+210*t*t,1,a+3*t):
    P([co,co,MAG,CYN,Y][i%5],-s*2,-s,s*3,s*.7,-s,s*1.35)
def rift(x,y,r,t,stretch=1,tilt=0,core=True):
 if r<2:return
 with T(x,y,r/227,tilt,stretch*r/227):
  glow(0,0,380,'ff2056',.91 if core else .22)
  if core:E(0,0,226,226,rad(0,0,225,'090320','160439','721162','ce135c'))
  for j in range(18):
   z=236-13*j if core else 234-j%4*9
   with T(a=t*(1-.24*j)+j*.27):
    co=[Y,'fe224d',CYN,MAG,'ff6b2a',WH][j%6]
    sides=6 if j<7 else 8
    for i in range(sides):
     if i==j%5:continue
     with T(a=tau*i/sides):
      dx=cos(tau/sides);dy=sin(tau/sides)
      w=8 if j<4 else 1.7
      L(al(co,1 if j<4 else .64-j*.023),w,z,0,z*dx,z*dy)
      if i==1:P(co,z,0,z+7,2,z*dx,z*dy)
  r0=random.Random(89)
  for i in range(172):
   a=r0.random()*tau;z=(120 if core else 216)+r0.random()*(174 if core else 66)
   w=r0.uniform(2,38)
   with T(cos(a+t*.49)*z,sin(a+t*.49)*z,1,t+i):
    R(0,0,w,1.4+i%5,[Y,CYN,RED,WH,'7227ed'][i%5]+'9c')
def web(x,y,a,b,t=0,w=3,col=WH,bow=0):
 u=a-x;v=b-y;l=hypot(u,v)
 if l<1:return
 with T(x,y,1,atan2(v,u)):
  for j in (1,-1,0):
   Q([col,CYN,N+'77'][j],w if not j else w*.32,0,j*w*.4,l*.48,bow+j*w*1.4,l,j*w*.9)
  for i in range(int(l/31)):
   z=i*31+10;q=z/l
   Q(WH+'a6',.73*w,z,bow*2*q*(1-q),z+13,bow*2*q*(1-q)+sin(i*2+t*5)*5,z+22,bow*2*q*(1-q))
def canyon(t,cam,rot=0,vx=640,vy=325,theme=0):
 # fly the camera along Z between facades. All edges and windows are projected independently.
 top,lit,mid,dk,accent,haze=[('3e125e','feb041','ab215c','130e3a','ff194f','ffb05d'),('401581','95ffff','853ab9','110c3e','f43492','ff80de'),('013366','ffdf4c','c41f44','0c1543','33e1cd','ff8d32')][theme]
 R(0,0,1280,720,rad(vx,vy,762,lit,haze,mid,top))
 with T(vx,vy,1,rot):
  for i in range(13):
   with T(a=i*tau/13):
    P(lit+'36',0,0,1250,-55,1130,159)
  for m in range(10):
   with T(a=m*.62832):
    x=58+34*cos(m*8)
    R(x,-63,49+15*sin(m),120,mid+'88')
    for j in range(18):R(x+5+j%3*9,-53+j//3*15,4,8,lit+'ac')
  for n in range(int(cam/397)+10,int(cam/397)-2,-1):
   for side in (-1,1):
    u=random.Random(n*59+side*94+981)
    z=n*397-cam
    d0=u.randrange(187,324);depth=u.randrange(278,391)
    if z+depth<85:continue
    x=side*d0+62*sin(.003*cam);y=u.randrange(-940,130)
    if y>0:y=-y
    fg=blend(dk,haze,.76*clamp(z/4100));shade=blend(top,haze,.77*clamp(z/4200))
    color=blend(mid,lit,u.random()*.46);fl=blend(accent,haze,.48*clamp(z/3200))
    f=664/max(83,z);g=664/(z+depth)
    x1=x*f;x2=x*g
    if abs(x2)>1220:continue
    y1=y*f;y2=y*g
    P(shade,x1,y1,x2,y2,x2,1970*g,x1,1970*f,k=fg,b=1.5)
    R(x1 if side>0 else x1-980*f,y1,980*f,2060*f,fg)
    L(fl,2.7,x1,1500,x1,y1,x2,y2)
    L(lit,1.1,x1+side*780,y1,x1,y1)
    for i in range(11):
     x3=x1+side*f*(i*39+10)
     if abs(x3)>1150:break
     R(x3,y1+19*f,side*29*f,2015*f,shade+'97')
     if i%2:L(lit+'77',1.1,x3,y1,x3,1400)
    for i in range(10):
     za=z+i*depth/10
     if za<69:continue
     f1=664/za;g1=664/(za+depth*.073)
     a=x*f1;b=x*g1
     if abs(b)>1200:continue
     L(fl if i==1 else fg,1.7*f1,a,y*f1,a,1350)
     count=min(46,int((1550-y)/45))
     for j in range(count):
      ya=y+45*j+8
      if ya*g1>1146:break
      if ya*g1<-1260:continue
      v=sin(n*673+side*57+i*118+j*2771)*17%1;c=lit if v<.12 else fl if v<.23 else color if v<.33 else fg
      P(c,a,f1*ya,b,g1*ya,b,g1*(ya+29),a,f1*(ya+29))
    for j in range(0,45,4):
     ya=y+j*45
     L(fg,2.2*f,x1,f*ya,x2,g*ya)
     if j%3==0:L(fl,.86*f,x1,f*(ya+3),x2,g*(ya+3))
    if (n*side)%3==1 and z>140:
     with T(x1-side*16*f,y1+62*f,.7*f):
      R(-38,0,76,272,N,fl,5)
      for j,a in enumerate(['NYC','ART','POP','718','INK','ZAP'][n%6]):
       txt(0,79+83*j,a,63,lit,51,'Oswald',0,align=.5)
  glow(0,0,265,lit,.49)
 streak(vx,vy,t,.47,lit)
