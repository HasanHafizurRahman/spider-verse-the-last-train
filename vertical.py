import sys,subprocess,os
from concurrent.futures import ProcessPoolExecutor
from refrain import *
from boards import cuts
import second,summer,together
summer.label=lambda *a,**b:None
import metro,reunion,beats,worlds,dive,refrain,night,rush
for mod in [summer,together,second,metro,reunion,beats,worlds,dive,refrain,night,rush]:
 for k in ('clock','ticket','comic','letter','title'):setattr(mod,k,lambda *a,**b:None)
def fetch(t,w):
 s=init(w,round(t*24))
 sequence(d.t)
 return s
def part(i):
 t=i/24
 j=max(k for k,cut in enumerate(cuts) if t>=cut[0])
 start,ts,x,b,caption=cuts[j]
 v=t-start;last=cuts[j+1][0];u=v/(last-start)
 def pan(x):return mix(x[0],x[1],sm(u)) if isinstance(x,tuple) else x
 s=C.ImageSurface(C.FORMAT_ARGB32,1080,1920)
 def use():
  d.size=1.5;d.c=C.Context(s);d.c.scale(1.5,1.5);d.c.set_line_join(C.LINE_JOIN_ROUND)
 use()
 R(0,0,720,1280,N)
 def shot(when,px,low,hi,cy=360,scale=1):
  # draw physical lens onto a vertical strip and offset for the angled gutter
  h=hi-low;w0=1440 if h<900 else 1920
  im=fetch(when,w0)
  use()
  q=max(720/1277,h/707)*scale
  xx=max(360/q+1,min(1279-360/q-1,pan(px)))
  cy=max(h*.5/q+1,min(719-h*.5/q,cy))
  with clip(-1,low-1,722,h+2):
   with T(360-xx*q,(hi+low)*.5-cy*q,q*1280/w0):
    d.c.set_source_surface(im);d.c.get_source().set_filter(C.FILTER_BILINEAR);d.c.paint()
 if b:
  s0=636+35*sin(pi*u) if start!=48.75 else 723
  shot(ts+v,x,0,s0+47,scale=1.036)
  m=d.c
  m.save()
  # render lower panel on another surface
  base=s;s=C.ImageSurface(C.FORMAT_ARGB32,1080,1920)
  if start==8.375:source=36.43+v
  elif start==11.75:source=60.125+v*.371
  elif start==13.625:source=58.05+v*.63
  elif start==17.375:source=66.89+v*.907
  elif start==18.875:source=74.08+v*.827
  elif start==23:source=134.55+v
  elif start==26:source=165.29+v*.766
  elif start==29:source=95.3+v*.947
  elif start==48.75:source=134.55+v*.9
  else:source=b[0]+v
  shot(source,b[1],s0-47,1280,scale=1.05)
  bot=s;s=base;m.restore();use()
  with mask([0,s0+36,721,s0-36,721,1281,-1,1281]):
   with T(s=1/1.5):
    d.c.set_source_surface(bot);d.c.paint()
  L(N,20,-5,s0+36,727,s0-36);L(WH,4,-5,s0+38,727,s0-34)
  if start==8.375:clock(167,81,1.,1.02)
  if start in [2,4,23,40.5,41.75,43,48.75]:
   value={2:1.42-u*.39,4:1.,23:1.,40.5:.48-.14*u,41.75:.21-.12*u,43:.08,48.75:.04-.02*u}[start]
   clock(199,1179 if start!=48.75 else 759,value,1.18)
  
 else:
  if caption=='THE LAST TRAIN':
   city(t,81*u,.08);R(0,0,720,1280,V(0,1265,N+'02',N,N));burst(359,606,t*.25,RED+'66',30)
   dust(t);title(347,591,.59+.056*sm(u),.35+v*2)
  elif start in (490/24,32,37.5,46,49.875,56.5):
   # Bleed top and bottom into hand-lettered panels, preserve the full composition.
   R(0,0,720,1280,V(0,1280,N,'951747' if start!=37.5 else 'de512d',N))
   burst(332,610,t*.045,Y+'4e',31)
   ht={490/24:712,32:485,37.5:553,46:452,49.875:429,56.5:651}[start]
   a=644-ht/2
   shot(ts+v,x,a,a+ht)
   for h in (a,a+ht):
    L(N,24,-10,h,730,h);L(Y if start!=46 else CYN,4,-10,h+2,730,h+2)
   if start==490/24:glow(321,1145,378,'fa5659',.48)
   if start==32:
    for n,tm in enumerate((.66,1.15)):
     if v>tm:comic(200+n*290,256+n*779,'TAP',110,273,Y,-.11,ease((v-tm)*7),5)
   if start==49.875:
    clock(148,297,.01,1.48)
    comic(338,1007,'WHUMP!',76,486,Y,-.076,ease((v-.43)*7))
   if start==37.5:
    comic(341,218,'ONE',114,302,Y,-.09,1,5)
    comic(353,1037,'SECOND',109,569,WH,-.09,1,5)
   dust(v)
  else:
   shot(ts+v,x,0,1280)
   if start==0 and v>.36:ticket(98,1042,'BROOKLYN   /   11:59 PM',517,v-.1)
   
   if start==6:ticket(102,1031,'THE LAST TRAIN',426,v-.37)
 if caption and caption!='THE LAST TRAIN':
  for l,c in enumerate(caption.split('/')):
   c=c.strip();wid=max(251,min(556,len(c)*33+39))
   cy=540+106*l if b else 968+107*l
   if start in [4,18.5,21,43,44.375]:cy=536+109*l
   if start in (14.5,18.5,21,26,29):cy=570+95*l
   if start in [8.375,11.75,13.625,15.625,17.375,18.875]:cy=552+95*l if '/' in caption else 620
   if start==490/24:cy=199
   if start==526/24:cy=1085
   if start==71/24:cy=631
   if start==10.5:cy=929
   if start==24.375:cy=203
   if start in (46,56.5):cy=(184 if start==46 else 149) if not l else 1023
   if start==4:
    comic(363+44*(l-.5),cy+25,c,62,451 if l else 512,Y if l else WH,-.086,ease((v-l*.26)*5),4)
   else:
    color=Y if start in [8.375,11.75,13.625,15.625,18.875,526/24,29,43,44.375,56.5] else CYN if start==23 or start==46 and l else WH
    with T(349-(-.5+l)*-62,cy,1.12):
     letter(-wid/2,0,c,wid,(v-l*.425+.06)*5.6,color,0,-.06,36)
 if start==58.75:R(0,0,720,1280,al(N,sm((u-.83)*6)))
 grade(s,i,.49,.98,.89)
 return s
def make(j):
 p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pixel_format','bgra','-video_size','1080x1920','-framerate','24','-i','pipe:0','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-filter_threads','1','-threads','1',f'segments/v{j:02}.mp4'],stdin=subprocess.PIPE)
 for i in range(j*48,j*48+48):
  surf=part(i);p.stdin.write(surf.get_data())
 p.stdin.close();assert p.wait()==0;print(j,flush=True)
if __name__=='__main__':
 if sys.argv[1]=='test':
  for j,q in enumerate(cuts[:-1]):
   i=round((.32*q[0]+.68*cuts[j+1][0])*24);s=part(i)
   small=C.ImageSurface(C.FORMAT_RGB24,198,352);c=C.Context(small);c.scale(198/1080,198/1080);c.set_source_surface(s);c.paint();small.write_to_png('still/reel%02d.png'%j)
 else:
  ids=list(map(int,sys.argv[1:])) if sys.argv[1]!='all' else range(30)
  with ProcessPoolExecutor(max_workers=int(os.environ.get('WORKERS',6))) as pool:list(pool.map(make,ids))
