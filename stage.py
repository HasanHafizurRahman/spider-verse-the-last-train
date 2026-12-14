from ink import *
import ink as d
import ctypes as ct
lib=ct.CDLL('./prism.so')
ptr=ct.c_void_p
lib.bindtex.argtypes=[ct.c_int,ptr,ct.c_int,ct.c_int];lib.bindtex.restype=None
lib.prism.argtypes=[ptr,ct.c_int,ct.c_int,ptr,ptr];lib.prism.restype=None
tex=[]
def address(s):
 s.flush()
 return ct.addressof(ct.c_ubyte.from_buffer(s.get_data()))
def maps():
 from heroes import logo
 save=d.c
 for k in range(6):
  s=C.ImageSurface(C.FORMAT_ARGB32,1536,768);tex.append(s)
  d.c=C.Context(s)
  if k<6:
   g=k%3==1;p=k%3==2;h=k%3==0
   d.c.translate(768,384);d.c.scale(1536/(300 if k<3 else 410),768/(150 if k<3 else 244))
   R(-300,-150,600,300,('090e21' if h else 'ffecf5' if g and k<3 else '11102c' if g else 'f50826'))
   if k<3:
    if h:
     with T(0,-1):
      spidergrid(0,0,229,14,'341636',.43,19)
      for a in (-1,1):
       with T(s=a,sy=1):
        I('M69 -66 Q48 4 67 70',.45,'541636')
    if p:
     spidergrid(0,0,230,12,'710833',.56,18)
     D('M0 -11 L-26 -19 -64 -53 -67 -13 -41 -19 0 -8 43 -19 71 -11 60 -48 27 -24Z','0c2049')
     D('M0 -9 L-57 -26 -45 -36 0 -17 43 -37 65 -26Z','ffeab3')
     P('fd2151',0,-13,-17,-27,0,-47,17,-28);P('ffedbc',0,-16,-3,-24,0,-29,3,-24)
   else:
    if g:
     D('M-221 -169 L224 -165 218 -56 Q139 -6 73 -60 Q12 -18 0 18 Q-20 -26 -68 -55 Q-138 -21 -221 -52Z','fff7ff')
     for a in (1,-1):
      with T(s=a,sy=1):
       D('M66 -61 L104 -37 71 22 44 -42Z','ed1265');I('M68 -58 L72 19 M50 -46 Q78 -27 100 -40',1,'45ffff')
    else:
     spidergrid(0,-32,271,16,'551330' if h else 'b51229',.65,24)
     with T(0,-75,1,0,.87):logo(.99,k-3)
     for sign in (1,-1):
      with T(s=sign,sy=1):
       if h:
        D('M37 -165 L98 -76 116 -49 86 63 73 29 69 74 58 -35 19 -94 0 -123Z','f30b33')
        I('M56 -62 Q83 -31 74 27',1.4,'ff5965')
        D('M136 -34 Q174 -79 209 -82 L210 13 167 -22 151 -7Z','f20c38')
  lib.bindtex(k,address(s),s.get_width(),s.get_height())
 d.c=save
def actor(k,x,y,z=1,a=0,spin=(0,0,0),head=(0,0,0),lid=1,hot=0,fl=805,mir=1,root=(0,-76,18),params=(),trail=None):
 if not tex:maps()
 c=d.c;mat=c.get_matrix();n=hypot(mat.xx,mat.yx)
 if n<.0001 or z<.0001:return [(x,y)]*4
 x0,y0=mat.transform_point(x,y);sign=1 if mat.xx*mat.yy-mat.xy*mat.yx>0 else -1
 w=round(d.size*1280);h=round(d.size*720);s=C.ImageSurface(C.FORMAT_ARGB32,w,h)
 buf=(ct.c_float*100)(k,d.t,x0,y0,z*n,atan2(-mat.xy,mat.yy)+a*sign,mir*sign,fl,hot,d.t*1.59+2,lid,*spin,*head,*root,*params)
 pts=(ct.c_float*12)()
 lib.prism(address(s),w,h,buf,pts)
 s.mark_dirty()
 c.save();c.identity_matrix()
 if trail:
  dx,dy=trail
  for j,co in ((1.55,'ed006233'),(.68,'0bf3ff55')):
   src(co);c.mask_surface(s,dx*j*d.size,dy*j*d.size)
 c.set_source_surface(s);c.paint();c.restore()
 mat.invert()
 return [mat.transform_point(*pts[j:j+2]) for j in range(0,8,2)]
lib.rack.argtypes=[ptr,ct.c_int,ct.c_int,ct.c_int];lib.rack.restype=None
def focus(r):
 s=d.c.get_target()
 if r<.5:return
 lib.rack(address(s),s.get_width(),s.get_height(),round(r*d.size))
 s.mark_dirty()

lib.palmshot.argtypes=[ptr,ct.c_int,ct.c_int,ptr];lib.palmshot.restype=None
def macro(x,y,z,a,bias):
 w=round(d.size*1280);h=round(d.size*720);s=C.ImageSurface(C.FORMAT_ARGB32,w,h)
 lib.palmshot(address(s),w,h,(ct.c_float*6)(d.t,x*d.size,y*d.size,z*d.size,a,bias));s.mark_dirty()
 d.c.save();d.c.identity_matrix();d.c.set_source_surface(s);d.c.paint();d.c.restore()

def reaching(x,y,z,a,curl=.12,heat=.7,yaw=-.03,behind=0):
 lib.reach.argtypes=[ptr,ct.c_int,ct.c_int,ptr];lib.reach.restype=None
 w=round(d.size*1280);h=round(d.size*720);s=C.ImageSurface(C.FORMAT_ARGB32,w,h)
 lib.reach(address(s),w,h,(ct.c_float*9)(d.t,x*d.size,y*d.size,z*d.size,a,curl,heat,yaw,behind));s.mark_dirty()
 d.c.save();d.c.identity_matrix();d.c.set_source_surface(s);d.c.paint();d.c.restore()

