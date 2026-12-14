from camera import *
def flare(x,y,r,t=0,col=WH):
 glow(x,y,619*r,col,.49,.058);glow(x,y,212*r,col,.45,.27);glow(x,y,65*r,col,.82)
 star(x,y,28*r,'fffdea')
 for j in range(5):
  f=.26+j*.31
  x1=x+(640-x)*f;y1=y+(360-y)*f
  E(x1,y1,r*(7+j*4),r*(7+j*4),[CYN,Y,MAG,'fffbe7',Y][j]+'21')
def slash(t,w=1,c=CYN):
 if w<=0:return
 u=sm(t)
 with T(-616+2478*u,271,1,-.89):
  for i in range(33):
   x=(i*172.83)%540;y=531*cos(48*i)
   l=89+248*abs(sin(i*818.8))
   P([c,N,RED,WH,MAG][i%5],x-l,y,x+164,y-13*w,x+433,y-9*w,x+163,y+9*w)
def bolt(x,y,X,Y,t,c=CYN,b=3):
 r=random.Random(3812+int(t*16))
 with T(x,y,1,atan2(Y-y,X-x)):
  l=hypot(y-Y,x-X);pts=[0,0]
  for j in range(1,16):
   w=l*j/16;v=r.uniform(-.059,.059)*l*sin(j*pi/16)
   pts+=[w,v]
   if j%4==3:L(c,1.5,w,v,w-22,v+17,w+47,v+43)
  pts+=[l,0]
  L(c+'5e',b*4,*pts);L(c,b*1.8,*pts);L(WH,b*.5,*pts)
def splinters(t,x,y,z=1,depth=1,warm=False):
 # project broken pieces of a mirrored city through the depth of a tear
 r=random.Random(19486)
 with T(x,y,z,-t*.127):
  for i in range(102):
   a=r.uniform(0,tau)
   h=r.uniform(16,95);w=r.uniform(.21,.78)*h
   dist=1.2-((t*r.uniform(.23,.54)+r.random())%1)*depth
   f=.73/max(.09,dist);rad0=r.uniform(86,440)*f
   if rad0>1320:continue
   with T(rad0*cos(a),rad0*sin(a),f,a+.42*sin(i*72+t*2)):
    co=([RED,Y,WH,MAG,'ab5a69'] if warm else ['2c1eb5','0091ee','ff336a','7f51fa','6628b3'])[i%5]
    q=[-h,-5,h*.55,-w,h,w*.38,h*.33,w*.55,-h,0]
    P(G(-h,0,h,0,co+'24',co+'d9',N+'c9'),*q,k=co+'a0',b=.69)
    P([WH,CYN,MAG,Y][i%4]+'ad',-h,-5,h*.55,-w,h*.56,-w*.87,-h,0)
    if i%3:
     with mask(q):
      for j in range(8):
       for l in range(3):R((j*.2-.58)*h,(l*.43-.62)*w,.124*h,.23*w,'efe5ff48' if (j+l+i)%4 else N+'83')
      L(N+'94',2,-h,-w*.25,h,-w*.25)
    L(co+'a7',1.4,-h,w-6,h*1.7,w-9)
def chasm(t,x,y,twist=0,speed=.94,amount=1,warm=False):
 pal=['ff7a14','b90c4c','55165a','170832','0a0722'] if warm else ['296ff2','6520b4','240d70','110e3d','06051a']
 R(0,0,1280,720,rad(x,y,820,*pal))
 with T(x,y,1,twist):
  for j in range(74):
   with T(a=j*tau/74+.032*sin(j*1.7)+t*.075):
    z=75+470*(.5+.49*sin(j*4.9))
    co=[N,'ff3368','251363','77e4ff'][j%4]
    P(co+'53',z,0,1280,-(81+56*sin(j)),1060,18)
    P(co+'83',z+93,3,z+554,11,z+629,8)
  for j in reversed(range(7)):
   z=(j+1-(speed*t)%1)*115
   with T(a=.48*cos(z*.004+t*.65)):
    pts=[v for l in range(7) for v in (cos(l*pi/3)*z,sin(l*pi/3)*z)]
    L([CYN,WH,'8f3ffe',RED][j%4]+'46',1+z*.003,*pts)
  glow(0,0,207,'ffec7c' if warm else '04c8ff',.81,.56)
  for j in range(83):
   with T(a=j*2.41+sin(j)*.22):
    u=74+((t*speed*.85+j**2*.57)%1)**2*944
    L([CYN,RED,WH,'7d22ff'][j%4]+'a0',1.3,u,7,u+(u*.35),7)
 splinters(t*speed,x,y,1,amount,warm)
