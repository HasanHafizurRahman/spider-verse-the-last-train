from rupture import *
from grade import grade
from choreo import *
import json
mouthkeys=json.load(open('performance.json'))
roundkeys=json.load(open("shapes.json"))
def response(t,k,base):
 # Anticipate a vowel and settle the following closure over adjacent exposures
 frame=round(t*24)
 def key(f):return mouthkeys.get(f'{f}/{k}',.019)
 if f'{frame}/{k}' not in mouthkeys:return base
 val=key(frame)*.68+key(frame-1)*.17+key(frame+1)*.15
 return .79*val+.21*min(.26,base)
def human(who,x,y,z,yaw,tilt=0,roll=0,eyes=1,glance=.04,smile=0,talk=.0,sad=0,tear=0,cold=.23,hp=1,ax=None,flip=1,young=0,mute=False):
 t=d.t
 num=round(24*t)
 rounding=quiver=0
 if not mute and (151.5<=t<153.4 or t<3.3 or 35<t<114):
  if 35<t<114:
   rounding=sum(roundkeys.get(f'{num+i}/{who}',0)*w for i,w in [(-1,.21),(0,.61),(1,.18)])
   rounding*=min(1,talk*1.31+.62)
  talk=response(t,who,talk)
 # Eye darts lead the head. The torso lags a short head turn by a breath.
 def cue(a,b,r=.2):return sm((t-a)/r)*(1-sm((t-b)/r))
 laugh=cue(55.43,57.32,.33)
 brow=.064*sin(t*2.31+who)+(.64 if who else -.41)*cue(52.09,53.83)+(.86 if not who else -.37)*cue(54.08,55.7)-.31*cue(45.49,47.63)
 glance+=(-.32*cue(36.40,37.76,.08) if who else -.34*cue(45.09,46.04,.07)+.51*cue(93,94.53,.07)-.4*cue(100.18,102.58,.08))
 pitch=(.19 if who else -.13)+.48*cue(71.1,72.2)+.34*cue(93,94.79)+.36*cue(106.17,107.88)
 pause=.46*sin(1.87*t+who*2.6)+.17*sin(3.61*t+who)
 air=7*pause+4*talk+10.2*laugh*sin(t*14.4+who)
 roll+=.024*pause+.019*talk+.052*laugh*cos(11*t)
 tilt+=.057*talk+.022*pause+.06*laugh*sin(14*t)
 y+=2.4*pause+.58*air
 if 55.36<t<57.81:eyes*=1-.68*laugh
 glance+=.05*sin(1.16*t+who)
 
 if 35<t<114 and not mute:
  # Weight shifts follow the catch in the voice by several exposures.
  if who:
   soften=cue(37.2,38.79,.34)+cue(49.4,50.87,.38)
   smile+=soften*.136
   tilt-=.058*cue(37.67,38.45,.29)
   cost=cue(81.36,82.67,.31)+cue(98.29,100.26,.5)+cue(111.67,113.1,.46)
   brow+=.27*cost
   quiver=.43*cost
   smile*=1-.8*cost
   sad+=.34*cost
   eyes*=1-.84*cue(81.5,81.57,.091)-.75*cue(98.92,98.99,.11)
   pitch+=.32*cost-.48*cue(99.33,102.05,.17)
   glance+=.33*cue(98.51,99.37,.08)
   tilt+=.11*cue(98.46,99.24,.29)-.062*cue(100.42,101.87,.41)
   roll+=.071*cue(49.94,50.79,.39)
  else:
   quiver=.47*cue(44.1,45.55)+.48*cue(68.88,70.43)+.76*cue(91.29,92.24)+.82*cue(93.44,94.7)+.68*cue(97.1,98.44)+.4*cue(106.02,107.49)
   pitch+=.31*cue(43.89,44.28,.07)+.53*cue(69.32,70.06,.08)
   eyes*=1-.49*cue(69.74,69.82,.11)-.36*cue(97.64,97.76,.11)
   glance+=.41*cue(91.31,91.96,.085)-.45*cue(94.44,94.98,.069)+.38*cue(96.21,96.51,.081)
   brow+=quiver*.26
   breathcatch=cue(44.25,44.97,.27)+cue(91.45,91.83,.25)+cue(93.8,94.35,.19)+cue(106.12,106.84,.4)
   air-=11*breathcatch;tilt-=.043*breathcatch
   talk+=.056*breathcatch
   smile+=.2*cue(93.35,94.02,.25)
   if 94.25<=t<98.5:tear=.24+.24*sm((t-94.25)/1.61)+.53*sm((t-96.32)/.63)
 if ax==None:ax=.61*yaw
 return actor(3,x,y,z,0,head=(yaw+.026*sin(t*2.31),tilt+.018*sin(t*3.81),roll+.012*sin(t*2.44)),mir=flip,fl=1640,root=(0,2.4*sin(t*3),0),params=(who,eyes,glance,smile,talk,sad,tear,cold,hp,ax,0,brow,air,14*roll+3*talk,smile*(.22+.54*brow),pitch,young,rounding,quiver))
