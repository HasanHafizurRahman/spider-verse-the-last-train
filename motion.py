from world import *
def comic(x,y,word,h,wd,color=Y,a=-.09,scale=1,stroke=6):
 if scale<=.001:return
 with T(x,y,scale,a):
  for j,co in [(3,N),(2,MAG),(1,CYN),(0,N)]:
   txt(j*h*.041,h*.5+j*h*.054,word,h,co,wd,'Oswald',-.24,co,stroke,align=.5)
  txt(0,h*.5,word,h,color,wd,'Oswald',-.24,N,.7,align=.5)
def box(x,y,w,words,u,col=Y,font='Barlow Condensed',a=-.045):
 if u<.004:return
 with T(x,y,1,a):
  with clip(-6,-9,(w+24)*ease(u),86):
   R(6,7,w,60,N)
   R(0,0,w,60,col,N,3.5)
   L(WH,1.5,2,2,w-3,2)
   txt(w/2,44,words,28,N,w-42,font,-.09,align=.5)
def burstfx(t,x,y,s=1,co=Y):
 if t<0 or t>.76:return
 with T(x,y,(.3+ease(t/.36))*s,t*1.2):
  for i in range(24):
   with T(a=tau*i/24+.12*sin(i*9)):
    d0=(45+180*t)*(1+sin(i*11)*.37)
    P(al(co,1-t/.76),d0,0,d0+49,-16+t*20,d0+103,1)
  E(0,0,235*t,235*t,None,al(WH,1-t/.6),8*(1-t))
def zoom(x,y,z,a=0):
 d.c.translate(x,y);d.c.rotate(a);d.c.scale(z,z);d.c.translate(-x,-y)
def cloud(t,ct=0):
 co,bc,ac=[('ee1248','31082e','ff9916'),('ff77b2','5a1594','51f6fa'),('ffb619','de1f36','ffef8b')][ct]
 R(0,0,1280,720,G(128,126,1200,670,bc,co,ac))
 burst(640,366,t,ac+'8d',50)
 for i in range(16):
  with T(640,360,1,i*.398+t*.27):
   P(bc+'4d',104,0,1252,-165,1296,55)
 streak(640,360,t,1,WH)
def waves(x,y,t,n=100,amount=1,col=Y):
 if amount<=0:return
 with T(x,y):
  for i in range(n):
   z=3+amount*(.14+.86*sin(i*.24-t*6)**2)*(10+36*abs(sin(i*14)))*(sin(pi*i/n)**.55)
   R(6*i,-z,3,2*z,col)
def glitch(t,intensity=1):
 r=random.Random(int(t*18)*8941)
 for i in range(60):
  x=r.randrange(-165,1280);y=r.randrange(0,720)
  R(x,y,r.randrange(14,235),r.randrange(1,25)*intensity,r.choice([CYN,Y,PUR,MAG,RED,WH,N])+r.choice(['9b','6a','d0']))
def collision(x,y,t,n=100):
 r=random.Random(427)
 for j in range(n):
  a=r.random()*tau;v=r.uniform(36,764);z=t*v;w=r.uniform(.5,8)
  with T(x+z*cos(a),y+z*sin(a)+t*t*24,1,a+t):
   P(r.choice([N,RED,Y,WH,CYN]),-w,0,3*w,-w,w,w)
def screenwipe(t,col):
 z=sm(t)
 P(col,-620+2420*z,-5,-160+2420*z,-5,-635+2420*z,725,-1070+2420*z,725)
 for i in range(5):L(N,6+i*5,-160+2420*z+21*i,0,-635+2420*z+21*i,720)
