import cairo as C,random,re,math
from math import sin,cos,pi,sqrt,exp,atan2,hypot,tau
from functools import lru_cache
from contextlib import contextmanager
K='20192a'; W='fff7db'; A='ffbd69'
t=0;size=1
def init(w,frame):
 global c,t,size
 size=w/1280;t=frame/24
 surf=C.ImageSurface(C.FORMAT_ARGB32,w,w*9//16)
 c=C.Context(surf);c.scale(size,size)
 c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
 return surf
def clamp(x):return min(1,max(0,x))
def sm(x):
 x=clamp(x);return x*x*(3-2*x)
def ease(x):return 1-(1-clamp(x))**3
def mix(a,b,v):return a+(b-a)*v
@lru_cache(None)
def col(s):
 return tuple(i/255 for i in bytes.fromhex(s+('ff' if len(s)==6 else '')))
def blend(s,t,x):return ''.join('%02x'%round(255*mix(i,j,clamp(x))) for i,j in zip(col(s),col(t)))[:6]
def al(s,a):return s[:6]+'%02x'%round(255*clamp(a))
def src(s):
 if isinstance(s,str):c.set_source_rgba(*col(s))
 else:c.set_source(s)
def grad(g,cs):
 for i,s in enumerate(cs):
  u,v=s if type(s)==tuple else (i/(len(cs)-1),s)
  g.add_color_stop_rgba(u,*col(v))
 return g
def G(x,y,u,v,*cs):return grad(C.LinearGradient(x,y,u,v),cs)
def V(a,b,*cs):return G(0,a,0,b,*cs)
def H(a,b,*cs):return G(a,0,b,0,*cs)
def rad(x,y,r,*cs):return grad(C.RadialGradient(x,y,0,x,y,r),cs)
def fin(f,k,w):
 if f:
  src(f)
  if k:c.fill_preserve()
  else:c.fill()
 if k:src(k);c.set_line_width(w);c.stroke()
def R(x,y,w,h,f,k=None,b=1,r=0):
 if not r:c.rectangle(x,y,w,h)
 else:
  c.new_sub_path()
  for i,(a,z) in enumerate([(x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r)]):c.arc(a,z,r,(i-1)*pi/2,i*pi/2)
  c.close_path()
 fin(f,k,b)
def E(x,y,w,h,f,k=None,b=1):
 if w<=0 or h<=0:return
 c.save();c.translate(x,y);c.scale(w,h);c.new_sub_path();c.arc(0,0,1,0,tau);c.restore()
 fin(f,k,b)
def L(k,b,*p):
 c.move_to(p[0],p[1])
 for i in range(2,len(p),2):c.line_to(p[i],p[i+1])
 fin(None,k,b)
def P(f,*p,k=None,b=1):
 c.move_to(p[0],p[1])
 for i in range(2,len(p),2):c.line_to(p[i],p[i+1])
 c.close_path();fin(f,k,b)
@lru_cache(6500)
def tokens(d):return [x if x.isalpha() else float(x) for x in re.findall('[MLCQZ]|-?[0-9.]+',d)]
def D(d,f=None,k=None,b=1):
 p=tokens(d) if isinstance(d,str) else d
 i=0;o='M'
 while i<len(p):
  if type(p[i])==str:o=p[i];i+=1
  if o=='M':c.move_to(*p[i:i+2]);i+=2;o='L'
  elif o=='L':c.line_to(*p[i:i+2]);i+=2
  elif o=='C':c.curve_to(*p[i:i+6]);i+=6
  elif o=='Q':
   x,y=c.get_current_point();a,z,u,v=p[i:i+4];c.curve_to((x+a*2)/3,(y+z*2)/3,(u+a*2)/3,(v+z*2)/3,u,v);i+=4
  elif o=='Z':c.close_path()
 fin(f,k,b)
def I(d,b=2,k=K):D(d,None,k,b)
def Q(k,w,x,y,a,b,u,v):D([x,y,'Q',a,b,u,v],None,k,w)
@contextmanager
def T(x=0,y=0,s=1,a=0,sy=None):
 c.save();c.translate(x,y)
 if a:c.rotate(a)
 c.scale(s,s if sy==None else sy);yield;c.restore()
@contextmanager
def clip(x,y,w,h,r=0):
 c.save();R(x,y,w,h,None,r=r);c.clip();yield;c.restore()
def glow(x,y,r,s='ffbf61',v=.65,h=1):
 if v<.003:return
 with T(x,y,1,0,h):
  E(0,0,r,r,rad(0,0,r,al(s,v),al(s,v*.39),al(s,0)))
def star(x,y,r,s=W):
 if r<.001:return
 with T(x,y,r):
  D('0 -1 Q.03 -.04 .8 0 Q.03 .04 0 1 Q-.03 .04 -.8 0 Q-.03 -.04 0 -1',s)
cache={}
def layer(key,x,y,w,h,fn,scale=1):
 global c
 key=(size,key)
 z=size*scale
 if key not in cache:
  if len(cache)>18:cache.pop(next(iter(cache)))
  old=c;surf=C.ImageSurface(C.FORMAT_ARGB32,math.ceil(z*w),math.ceil(z*h))
  c=C.Context(surf);c.scale(z,z);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
  fn();cache[key]=surf;c=old
 with T(x,y,1/z):
  c.set_source_surface(cache[key]);c.paint()
def beam(x,y,w,h,a,p):
 with T(x,y,1,a):
  P(G(0,0,0,h,al(W,p),al(W,0)),-w,0,w,0,w*3,h,-w*3,h)
@contextmanager
def mask(path):
 c.save();D(path);c.clip();yield;c.restore()
@lru_cache(None)
def font_name(font):
 if ' ' not in font:return font
 s=C.ImageSurface(C.FORMAT_ARGB32,1,1);ctx=C.Context(s);ctx.set_font_size(80)
 def ext(name):
  ctx.select_font_face(name,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD)
  return ctx.text_extents('ONE MORE SECOND').width
 base=font.split()[0]
 return base if ext(font)==ext('Arial') and ext(base)!=ext('Arial') else font
def txt(x,y,text,height,f,wd=None,font='Oswald',slant=-.12,stroke=None,b=1,align=0,bold=True):
 with T(x,y):
  c.select_font_face(font_name(font),C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if bold else C.FONT_WEIGHT_NORMAL)
  c.set_font_size(140)
  a,z,w,h,*_=c.text_extents(text)
  c.transform(C.Matrix((wd/w if wd else height/h),0,slant*height/h,height/h,0,0))
  c.move_to(-a-w*align,-z-h);c.text_path(text);fin(f,stroke,b*h/height)
def dots(x,y,w,h,k='0c073f',s=4,r=1.1):
 with clip(x,y,w,h):
  for j in range(math.ceil(h/s)):
   for i in range(math.ceil(w/s)):
    c.new_sub_path();c.arc(x+i*s+(j%2)*s/2,y+j*s,r,0,tau)
  src(k);c.fill()
def spidergrid(x,y,r,n=12,col='b52750',width=.6,space=14):
 with T(x,y):
  for i in range(n):
   with T(a=i*tau/n):
    L(col,width,0,0,r,0)
    for j in range(1,int(r/space)+1):
     u=j*space
     Q(col,width,u,0,u*.84*cos(pi/n),u*.84*sin(pi/n),u*cos(tau/n),u*sin(tau/n))
