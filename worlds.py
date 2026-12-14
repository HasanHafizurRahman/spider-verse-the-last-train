from beats import *
# Five worlds share a continuous angular path, even as the drawing medium changes.
def chalk(x,y,X,Y,c,w=4,seed=0):
 r=random.Random(int(seed*267+13))
 for k in range(3):
  v=[]
  for j in range(13):
   v.extend((mix(x,X,j/12)+r.uniform(-2,2),mix(y,Y,j/12)+r.uniform(-2,2)))
  L(c+'9e',w*(1-.28*k),*v)
def crayon():
 R(0,0,1960,1030,'ffecbf')
 for i in range(26):L('6dabaf63',2,0,10+i*41,1960,12+41*i)
 L('ff432b87',3,410,0,413,1044)
 r=random.Random(149)
 def pen(a,b,x,y,c,w=5):chalk(a,b,x,y,c,w,r.randint(1,999))
 sun='f49214';ink='47397d';red='d2223b';chalkblue='18858f'
 for j in range(14):
  a=tau*j/14
  pen(1650+84*cos(a),285+84*sin(a),1650+129*cos(a),285+129*sin(a),sun,6)
 for i in range(20):
  E(1650+r.uniform(-3,3),285+r.uniform(-2,3),72-3.5*i,70-3.5*i,None,'f6a10ab9',6)
 for i in range(23):
  x=i*94; y=r.randint(417,659)
  if 400<x<1594: y+=196
  c=r.choice([ink,'5032cc',chalkblue,'dc4375'])
  pen(x,y,x,915,c);pen(x,y,x+89,y,c);pen(x+89,y,x+89,915,c)
  for k in range(5):
   for h in range(2):
    X=x+14+h*35;Y=y+19+k*39;pen(X,Y,X+10,Y+14,c,8)
 for i in range(4):pen(82,753+i*4,1819,753+i*4,'578438')
 def stick(x,y,s,big):
  with T(x,y,s):
   E(0,0,66,76,'bc583e',ink,5)
   if big:
    D('M-65 9 Q-2 106 64 11 Q53 95 -6 83 Q-61 83 -65 9',N)
    E(-72,0,16,37,N);E(72,0,16,37,N);Q(N,7,-71,-11,-2,-188,72,-12)
   else:
    for j in range(23):E(-61+j*5,-55+12*sin(j*33),21,24,N)
   E(-27,-3,6,8,N);E(26,-5,6,8,N);Q(WH,5,-27,21,2,46,29,18)
   pen(0,81,0,256,ink,9)
   for j in range(15):pen(-38+5*j,91,-61+8*j,211,'793a97' if big else sun,9)
   for s1 in (-1,1):
    pen(s1*32,220,s1*51,313,ink,10);pen(s1*51,313,s1*83,318,red,15)
    pen(s1*35,104,s1*139,161 if s1==-1 else 40,ink,9)
 stick(1419,395,1.12,True)
 stick(564,520,.73,False)
 E(719,467,51,51,'ed772c',N,5)
 Q(N,4,670,480,712,438,754,437)
 pen(706,414,737,510,ink)
 txt(770,248,'ME + UNCLE AARON',71,ink,547,'Caveat',.03,align=.5)
 I('M482 264 Q721 250 1062 262',4,red)
 for i in range(3100):
  x=r.randrange(1960);y=r.randrange(1030)
  L('fffaf174',r.uniform(.5,2.2),x,y,x+7,y-4)
def graffiti():
 R(0,0,2460,1620,V(256,1410,'281046','810652','260845'))
 for i in range(30):
  for j in range(19):R(j*142-65*(i%2),55*i,140,52,['572c7655','1d144e88','78285767'][(i+j)%3],N+'60',2,4)
 r=random.Random(931)
 for j in range(104):
  col=r.choice([CYN,'1387f9','7a3aff',Y,MAG,RED,'5709ee'])
  x=r.randrange(2400);y=r.randrange(200,1330);z=r.randrange(25,187)
  E(x,y,z,z,col+'a9')
  for k in range(7):
   X=x+r.gauss(0,z*.73);Y0=y+r.gauss(0,z*.7);q=r.uniform(2,10)
   E(X,Y0,q,q,col+'b1')
  L(col+'a2',r.uniform(2,6),x,y,x+2,y+r.uniform(132,369))
 for i in range(7):
  x=r.randrange(330,2180);y=r.randrange(411,1221)
  with T(x,y,r.uniform(.63,1.56),r.uniform(-2.4,.3)):
   I('M-350 0 Q-3 -106 190 0 L51 -92 M190 0 L77 52',18,N)
   I('M-345 -5 Q-7 -120 229 2 L35 -119 M225 0 L91 31',9,Y)
 for x,y,c,text,width in [(110,685,'ceff42','ONE',742),(948,1065,'ff3a70','SECOND',1318)]:
  with T(x,y,1,-.134):
   for j in range(4):txt(-j*18,j*21,text,309,[N,'231036',CYN,c][j],width,'Barlow Condensed',-.37,[N,WH,N,N][j],(62,42,19,6)[j])
   txt(-53,61,text,309,c,width,'Barlow Condensed',-.37)
   for i in range(25):
    X=r.randrange(0,width)
    L(c,r.uniform(3,12),X,37,X,r.uniform(51,116))
 for j in range(130):
  x=r.randint(48,2320);y=r.randint(130,1390)
  E(x,y,5,5,WH)
def fracture(t,amt):
 # refract duplicate projections *within* separate pieces of glass
 src=d.c.get_target();src.flush()
 tmp=C.ImageSurface(C.FORMAT_ARGB32,src.get_width(),src.get_height())
 cp=C.Context(tmp);cp.set_source_surface(src);cp.paint()
 r=random.Random(264)
 cx=625+63*sin(3*t);cy=346+34*cos(4*t)
 for i in range(19):
  a=i*tau/19+.14*sin(t*3);b=a+tau/19
  q=r.uniform(116,232)*(1+.53*amt)
  v=[cx+q*cos(a),cy+q*sin(a),cx+1001*cos(a),cy+1001*sin(a),cx+1010*cos(b),cy+1010*sin(b)]
  with mask(v):
   with T(cx,cy,1+.28*sin(3*t+i)*amt,.23*cos(i*8+t*2)*amt):
    d.c.translate(-cx+r.uniform(-150,150)*amt,-cy+r.uniform(-70,70)*amt)
    d.c.scale(1/d.size,1/d.size);d.c.set_source_surface(tmp);d.c.paint()
   P([CYN,MAG,WH,'513afa'][i%4]+'37',*v)
  L(CYN+'ab',3,*v);L(WH,1,*v)
def passage(t):
 u=(t-120.5)/10;t0=t-120.5
 phase=min(4,int(t0*.5))
 f=t0*.5-phase
 x=630-239*sin(u*tau*1.29)+67*cos(17*u);y=329+71*cos(u*12)
 rot=-.24+sin(u*8.77)*.66+tau*sm((u-.47)*2.77)
 if phase==0:
  canyon(t,550+f*2116,-.57+.81*f,647,365,0)
  rain(t*.86,1.4,1.48)
  rays(t,641,367,.72)
 elif phase==1:
  R(0,0,1280,720,'460b5a')
  with T(640,358,.86+.19*abs(2*f-1),.14-.19*f):
   layer('paint',-624-1027*f,-623-238*sm(f),2460,1620,graffiti,.93)
  speed(t,599,272,.74)
 elif phase==2:
  with T(640,361,1.31-.64*sin(f*pi),.089-.21*f):
   layer('paper',-953-89*f,-532+59*sin(4*f),1960,1030,crayon,1.23)
  for j in range(15):
   a=tau*j/15
   chalk(x+142*cos(a),y+142*sin(a),x+222*cos(a),y+222*sin(a),'fb362f',4,j)
 elif phase==3:
  canyon(t,1380+f*2117,-1.67-f*2,655,355,1)
  splinters(t*.8,667,309,.92,.92)
 else:
  skyline(t,127+212*f,-25-83*f,.18-.39*f)
  R(0,0,1280,720,V(26,689,'3304431c','10003418','1c1549a5'))
  track(928-84*f,604-106*f,.81,-.29,1)
  train(1143-286*sm(f),438-98*f,.272+.43*f,-.58)
  rays(t,647,324,.79)
 move=steps(u,(0,'nose'),(.112,'glide'),(.187,'reach'),(.27,'whip3'),(.36,'pend'),(.445,'kick'),(.52,'letgo'),(.581,'glide'),(.646,'tuck'),(.709,'nose'),(.76,'kick'),(.834,'swan'),(.942,'bow'),(1,'hold'))
 z=.87+.38*sin(u*12)**2+.35*cos(25*u)+.72*sin(5*u*pi)**6+.42*sm((u-.927)*14)
 if phase==2:z*=1-.49*sin(pi*f);x-=137*sin(pi*f)
 if phase==4:x-=125*sm(f*2)
 pt=cast(0,move,x,y,z,rot,spin=(.53*sin(8*u),.29-.39*u,.18*sin(u*10)),hands=(0,1),hot=.72 if phase in (2,4) else .21,trail=(14*cos(9*u),18*sin(12*u)))
 if .263<u<.463:
  v=sm((u-.263)*42);xx,yy=pt[1];web(xx,yy,mix(xx,1603-u*1641,v),mix(yy,-461,v),t,5,WH,117*(1-v))
 if phase==0:press(1,.96)
 if phase==1:
  for j in range(32):
   X=j*759%1308;Y0=744-(j*35+1111*f)%830
   L([Y,N,WH,CYN][j%4],1+j%5,X,Y0,X+33,Y0-79)
 if phase==2:press(1,.22)
 if phase==3:fracture(f,sin(f*pi));bits(t);glints(t,626,324)
 if phase==4:rain(t*.38,.5);glow(862,214,396,'ff7329',.34)
 if phase!=2:clock(93,607,1-.039*(t-119),.844)
 if phase in (0,1,2) and f>.875:slash((f-.875)*8,.85,(WH,Y,CYN)[phase])
 if phase in (1,2,3) and f<.12:shock(f,[(0,(MAG,'ffcc8c',CYN)[phase-1],.55)])
