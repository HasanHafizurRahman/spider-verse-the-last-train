from motion import *
from stage import focus
def letter(x,y,words,w,u,col=WH,tail=1,angle=-.04,h=32):
 if u<=0:return
 with T(x,y,.84+ease(5*u)*.16,angle):
  # cuts of white paper, displaced by a thin accent layer
  ht=66
  with clip(-22,-10,10+(w+66)*ease(u),140):
   for xx,yy,c in [(7,7,N),(4,3,RED if col==WH else CYN),(0,0,col)]:
    with T(xx,yy):
     P(c,-5,2,w+12,-3,w-1,ht-1,w*.49+12,ht,w*.5+tail*46,ht+21 if tail else ht,w*.5-16,ht,1,ht+4,k=N,b=2.2)
   txt(w*.5,ht*.5+h*.5,words,h,N,w-36,'Barlow Condensed',-.105,align=.5)
def dust(t,pink=False,dense=.75):
 for j in range(97):
  x=(j*1197.26+t*(17+15*cos(j*786)))%1380-48;y=779-(j*56.97+19*t+17*cos(t+j))%840
  r=(1.6+1.55*sin(j*374))*(.82+.47*cos(t*1.94+j*12))
  if j%14==0:glow(x,y,7*r,MAG if pink else Y,.36*dense)
  E(x,y,r,r,al('ffbae0' if pink else WH,dense*(.63+.34*cos(2*t+5*j))))
def blink(t,*times):
 return 1-max([sm(1-abs(t-u)/.116) for u in times]+[0])
def vocalshape(t,start,durs,amps):
 u=t-start
 for duration,amp in zip(durs,amps):
  if 0<=u<duration:return (.23+.77*sm(u*9)*sm((duration-u)*6.4))*amp+sin(u*13)*.018
  u-=duration
 return .025
