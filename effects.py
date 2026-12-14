"""48 kHz binaural-style pans and object Foley for the 174-second picture."""
from scipy.io import wavfile
import numpy as np
from scipy import signal,ndimage
S=48000
rng=np.random.default_rng(211)
def tm(d):return np.arange(round(d*S))/S
def rm(x):return np.sqrt(np.mean(x*x)+1e-12)
def ramp(x):
 u=np.clip(x,0,1);return u*u*(3-2*u)
def cut(x,lo,hi):return signal.sosfilt(signal.butter(2,[lo,hi],btype='bandpass',fs=S,output='sos'),x)
def air(t,a,b):
 x=cut(rng.standard_normal(len(t)),a,b)
 return x/rm(x)
def phase(f):return np.cumsum(f*2*np.pi/S)
def sine(f):return np.sin(phase(f))
def ring(t,hz,decay):return np.sin(2*np.pi*hz*t)*np.exp(-t/decay)
def curve(x,keys):return np.interp(x,*np.array(keys).T)
snd=np.zeros((174*S,2));offset=0
def mix(a,x,g,p=0):
 j=round((a+offset)*S);n=min(len(x),len(snd)-j)
 if n<=0:return
 if np.isscalar(p):p0=p
 elif type(p)==tuple:p0=np.linspace(*p,n)
 else:p0=p[:n]
 for i in range(2):snd[j:j+n,i]+=g*x[:n]*np.sqrt(1+(i*2-1)*p0)
def latch(a,level=1):
 for delay,factor in [(0,.71),(.037,1),(.066,.49),(.112,.19)]:
  t=tm(.24);x=(.24*ring(t,423,.028)+.46*ring(t,114,.041)+.24*ring(t,833,.014)+.18*ring(t,2275,.02)+air(t,2600,10720)*np.exp(-t*170)*.42+air(t,420,1370)*np.exp(-t*64)*.43)
  mix(a+delay,x,.244*factor*level,np.sin(delay*134)*.19)
def wind(a,d,g=.014):
 t=tm(d)
 for j in range(2):
  x=air(t,90,399)+.28*air(t,216,1203)+.085*air(t,1550,6600)
  x*=.52+.25*np.sin(3*t+1.47*j)+.21*np.sin(t*6-.5*j)
  mix(a,x*ramp(t/.54)*ramp((d-t)/.68),g,2*j-1)
def city(a,d):
 wind(a,d,.015)
 t=tm(d)
 for j in range(2):
  x=air(t,41,201)+.37*air(t,215,693)
  mix(a,x*ramp(t/.24)*ramp((d-t)/.46),.0091,j*2-1)
 for pos in np.arange(.63,d-1.7,2.06):
  t=tm(2.1);freq=99+66*rng.random()-25*np.tanh((t-.95)*2)
  x=(sine(freq)+.44*sine(freq*1.96)+.31*sine(freq*3.05)+1.22*air(t,130,602)+.41*air(t,832,2510))*np.sin(np.pi*t/2.1)**3
  mix(a+pos,x,.0075,(-.87,.83))
 for pos in [1.31,1.61,4.56,4.69,4.85,7.23,10.34,11.03]:
  if pos+.3>d:continue
  t=tm(.18);freq=rng.uniform(1850,2810)*(1+.13*np.sin(22*t))
  x=(sine(freq)+.41*sine(freq*1.98))*np.sin(t*np.pi/.18)**2
  mix(a+pos,x,.0055,.54)
def passby(a,d=.8,g=.04,pan=(-.75,.71),rise=.72):
 t=tm(d);u=t/d
 env=np.where(u<rise,ramp(u/rise)**1.57,ramp((1-u)/(1-rise))**1.25)
 h=air(t,150,620)+.5*air(t,500,2150)+.16*air(t,2240,8000)
 v=h*env+air(t,54,176)*env**2*1.49
 mix(a,v,g,pan)
def thud(a,g=1):
 t=tm(1.4)
 f=41+96*np.exp(-29*t)+7*np.exp(-3*t)
 x=.96*sine(f)*np.exp(-5.4*t)+.32*air(t,58,189)*np.exp(-t*8)+.63*air(t,430,4752)*np.exp(-t*58)
 mix(a,x*ramp(t/.003),.21*g)
def web(a,g=1,p=1):
 t=tm(.42);freq=500+2480*np.exp(-21*t)+256*np.sin(t*48)*np.exp(-t*5)
 x=(.77*sine(freq)+.44*sine(freq*1.45)+1.45*air(t,2480,9250)+.72*air(t,780,1930))*np.exp(-t*16)
 mix(a,x*ramp(t/.003),g*.066,(-.45*p,.86*p))
 t=tm(.34)
 z=(.7*sine(290+410*np.exp(-19*t))+.55*air(t,415,2077))*np.exp(-9*t)
 mix(a+.051,z,g*.092,.64*p)
 passby(a-.081,.4,g*.035,(-.45*p,.9*p),.47)
def portal(a,d,g=1):
 t=tm(d);env=ramp(t/.38)*ramp((d-t)/.45);v=np.sin(t*36+np.sin(9*t)*6)
 x=(air(t,54,152)+.54*air(t,523,1930)+.21*air(t,2260,7000))*(.71+.24*v)
 x+=.32*sine(79+42*np.sin(t*2.3)+np.sin(51*t)*17)+.24*sine(212+154*t/d+21*v)
 mix(a,x*env,.027*g,.68*np.sin(7*t))
 for i in range(int(5*d)):
  tm0=a+rng.uniform(.1,d-.12);t=tm(rng.uniform(.018,.106))
  x=np.repeat(rng.standard_normal(len(t)//9+1),9)[:len(t)]
  mix(tm0,x*np.hanning(len(t)),g*rng.uniform(.006,.028),rng.uniform(-.78,.78))
def tension(a,d):
 t=tm(d)
 for j in [-1,1]:
  f=156+214*(t/d)**1.4+21*np.sin(t*79)+j*19
  x=(sine(f)+sine(2.98*f)*.49+.78*air(t,1000,3750))*(.28+.17*np.sin(t*97+np.sin(t*15))) * (t/d)**1.47*ramp((d-t)/.04)
  mix(a,x,.065,j*.7)
def rails(a,d):
 t=tm(d)
 env=np.sin(np.pi*t/d)**1.4
 f=272-69*np.tanh((t-1.28)*2)
 v=air(t,89,164)*.84+air(t,315,1510)*.35+.32*sine(f)+.19*sine(3.1*f+.88*np.sin(t*61))+.138*air(t,1604,8600)
 mix(a,env*v,.039,(-.64,.81))
 for j in range(8):
  for k in [0,.095]:
   t=tm(.21)
   x=air(t,322,2310)*np.exp(-41*t)+ring(t,120,.072)+.51*ring(t,97,.04)+.25*ring(t,1334,.064)
   mix(a+.28*j+k,x,.044*np.sin(np.pi*(j+1)/9),-.53+j*.14)
def heart(a,g):
 for j,dt in enumerate([0,.19]):
  t=tm(.39)
  x=(air(t,43,132)*.34+sine(47+48*np.exp(-22*t)))*np.exp(-t*12)*ramp(t/.018)
  mix(a+dt,x,.136*g*(1-j*.41))
def rustle(a,d,g=.035):
 t=tm(d)
 v=(air(t,465,1890)*.57+air(t,1845,3687)*.41+air(t,3450,8327)*.15)
 mix(a,v*np.sin(np.pi*t/d)**1.65*(.65+.25*np.sin(56*t+np.sin(t*10)*4)),g,.22)
def inhale(a,d,g):
 t=tm(d);env=np.sin(t*np.pi/d)**1.23
 x=air(t,350,1210)+.67*air(t,1232,2070)+.28*air(t,2250,6440)
 mix(a,x*env*(.75+.14*np.cos(t*38))*(.42+.42*t/d),g,.03)
def glass(a,d):
 r=np.random.default_rng(539)
 for i in range(43):
  t=tm(.33)
  hz=r.uniform(1200,6300)
  x=ring(t,hz,.047)+.6*ring(t,1.43*hz,.021)+.33*air(t,2400,9600)*np.exp(-106*t)
  mix(a+r.random()*d,x,.011,r.uniform(-.91,.91))
def knock(a,scale=1,wood=False,angle=.26):
 # short hand transient, resonant window pane, two wall returns
 t=tm(.51)
 for i in [0,1]:
  f=.98+i*.073
  if wood:
   x=.91*ring(t,142*f,.059)+.44*ring(t,270*f,.042)+.35*ring(t,530*f,.022)+air(t,96,1730)*np.exp(-61*t)*.49
  else:x=.95*ring(t,391*f,.04)+.47*ring(t,898*f,.025)+.37*ring(t,1770*f,.046)+.69*ring(t,211*f,.054)+air(t,950,4500)*np.exp(-91*t)*.4
  q=x*ramp(t/.0012)*(.9-.17*i)
  for dly,g in [(0,.209),(.104,.039),(.217,.023),(.354,.009)]:
   pos=a+(.49 if wood else .4375)*i+dly
   mix(pos,q,scale*g,angle if dly==0 else -angle)
  if wood:rustle(a+i*.49-.105,.21,.037)
def shower(a,d):
 t=tm(d)
 for j in (-1,1):
  x=.59*air(t,1290,8300)+.21*air(t,4490,12191)+.51*air(t,240,1590)
  mix(a,x*ramp(t/.42)*ramp((d-t)/.32)*(.85+.22*np.sin(t*1.44)),.012,j*.89)
 for j in range(int(d*13)):
  t=tm(.105);p=rng.uniform(700,2400)
  x=(sine(p*(1+.72*ramp(t/.062)))+.51*air(t,1600,5810))*np.exp(-t*91)
  mix(a+rng.uniform(0,d),x,.013,rng.uniform(-.86,.86))
def hum(a,d):
 # bogies, running joints and compartment wall
 for j in [-1,1]:
  t=tm(d)
  g=.007+.0016*np.sin(t*2.735)+.001*np.sin(t*.792+j*2.3)
  v=air(t,54,150)+.76*air(t,102,248)+.39*air(t,264,865)+.212*air(t,697,3450)+.4*sine(79+.56*np.sin(t*4.2)+j*1.23)
  mix(a,v*g*ramp(t/.51)*ramp((d-t)/.68),1,j*.88)
  for z in np.arange(.3,d-.43,1.03):
   t=tm(.38)
   q=air(t,366,1441)*.32+air(t,105,163)*.76+ring(t,115,.06)*.72
   mix(a+z+.085*j,q*np.exp(-18*t),rng.uniform(.011,.024),j*.58)
def slide(a,d):
 latch(a,.62);t=tm(d)
 x=air(t,593,1520)*.31+.46*air(t,930,3750)+.33*air(t,110,480)
 mix(a,np.sin(t*np.pi/d)**1.1*x,.043,(-.42,.48))
 thud(a+d-.093,.47);latch(a+d-.11,.71)
def braking(a,d,g):
 t=tm(d)
 f=409+241*ramp(t/d)+24*np.sin(t*23.6+1.7*np.cos(t*23.9))
 shriek=sine(2.03*f)+.32*sine(4.18*f)+.2*sine(5.04*f)+.54*air(t,1560,4170)
 mix(a,(air(t,125,480)+shriek*(.36+.31*np.sin(.45*t)))*np.sin(np.pi*t/d)**2,g,(-.45,.56))
def sound():
 global offset
 shower(0,16.84);wind(0,17,.019)
 t=tm(1.4)
 mix(.051,(sine(522+404*ramp(t/.053))+.4*ring(t,1822,.094))*np.exp(-t*8),.064,.18)
 # Optical pullback, a thin layer of rain behind the glass, then a freight of steel.
 rails(0,1.45);heart(.084,.88);passby(.24,1.21,.047,(.71,-.67))
 knock(1.336,.53,False,.28);heart(2.38,.64)
 passby(2.845,.78,.055);thud(3.25,.91);rails(3.04,2.33)
 for j in range(5):passby(3.13+.296*j,.27,.019+.005*j,(-.88,.89) if j%2 else (.67,-.74))
 portal(4.25,2.43,.81);braking(3.4,2.92,.034)
 glass(4.75,.86);thud(4.75,1.32);latch(4.83,.91);thud(5.265,.89)
 passby(5.55,1.1,.054,(.71,-.71))
 web(6.53,.78);passby(6.85,1.86,.054,(-.88,.91));passby(8.21,.69,.045)
 web(8.72,.99,-1);tension(9.07,1.19);web(10.24,1.05);glass(10.31,.19)
 thud(10.277,.92);passby(11.17,.54,.051)
 wind(11.5,3.1,.036)
 rails(13.75,2.75);heart(14.78,1);heart(15.42,1.18);heart(16.02,1.26)
 portal(16.21,.995,1.6);glass(16.58,.49);thud(17.17,.82)
 wind(18.32,6.91,.009);heart(18.53,.74);heart(20.53,.81)
 passby(20.18,2.49,.029);portal(21.26,4.49,.71)
 rails(22.31,3.64);braking(23.12,2.8,.027);passby(24.41,1.52,.041,(.7,-.62))
 knock(26.19,1.23);inhale(26.83,.67,.024)
 slide(28.49,1.03);rustle(29.42,.46);passby(29.63,1.72,.046)
 hum(30.2,26.8)
 for p in [31.27,32.11,32.94,33.81]:thud(p,.21);rustle(p,.31,.011)
 passby(32.67,.48,.026);heart(33.05,.61);rustle(35.81,.48,.019);inhale(37.61,.74,.009)
 heart(39.29,.82);heart(40.46,.91);inhale(41.07,.6,.022)
 glass(41.94,1.3);passby(41.64,1.72,.029)
 heart(44.51,.71);inhale(45.02,.545,.025)
 knock(47.66,.69,False,.41);rustle(49.21,.99);latch(50.08,.36);inhale(51.66,.42,.019)

 rustle(54.16,.32,.014);hum(56.89,3.6);rustle(55.61,.65,.023)
 passby(57.5,.48,.019);rustle(57.74,.51,.027)
 latch(59.91,.37);passby(59.7,.62,.038)
 # The hiss of a little projector comes forward as the carriage drops out.
 t=tm(8.65)
 a=air(t,743,4917)*(.41+.17*np.sin(2*np.pi*18*t)+.22*np.sin(2*np.pi*36*t))
 mix(59.88,a*ramp(t/.29)*ramp((8.63-t)/.44),.013,.38)
 for j in range(134):
  t=tm(.039)
  mix(60.02+j/16,ring(t,309,.006)+.57*air(t,770,5220)*np.exp(-t*118),.0044,.45)
 for pos in [60.16,60.44,64.98]:
  t=tm(.33)
  mix(pos,.83*ring(t,117,.061)+.52*ring(t,233,.049)+.41*air(t,270,2009)*np.exp(-46*t),.112,-.43)
 # Rubber against asphalt, shifting towards the hoop.
 t=tm(.227)
 mix(64.81,(air(t,740,1493)*.48+sine(731+455*np.sin(t*12.11)+22*np.sin(t*117)))*np.sin(t*np.pi/.227)**2,.025,(-.41,.17))
 city(60.13,6.64);knock(61.84,.84,True,.21);inhale(62.27,.78,.029)
 rustle(64.7,.724);passby(65.18,.71,.031,(-.69,.31))
 # basketball swish and a bounce on the asphalt
 rustle(66.28,.32,.06);latch(66.32,.31)
 for a in [66.802,67.194]:
  t=tm(.257)
  mix(a,(ring(t,134,.055)+.33*ring(t,328,.067)+.45*air(t,167,1960)*np.exp(-t*43)),.097,.47)
 offset=10
 shower(56.83,1.93);thud(56.79,.86);hum(58.39,12.01);rustle(58.31,.6,.027)
 heart(58.36,.87);inhale(58.53,.28,.02)
 rustle(63.92,.43,.032);thud(64.42,.14)
 inhale(61.89,.387,.015);rustle(64.86,1.65,.033);thud(66.93,.31)
 heart(67.64,.66);heart(68.84,.64);inhale(68.25,.529,.021)
 portal(70.05,3.91,.55);glass(70.37,.63);thud(70.32,.61);inhale(71.28,.31,.014)
 hum(71.27,9.85);passby(72.38,1.83,.017);rustle(73.25,.91)
 portal(74.8,5.8,.58);passby(75.48,.95,.048)
 wind(76,4.35,.033);heart(78.91,1.12);heart(79.66,1.01)
 hum(80.17,13.07);inhale(81.1,.61,.028);inhale(84.37,.45,.017)
 inhale(83.854,.52,.023);rustle(87.59,.77,.011);inhale(88.74,.61,.019)
 rustle(92.84,.91,.025)
 knock(94.03,1.18,True,-.12);heart(94.03,.56);heart(94.52,.42)
 hum(95.21,8.26);inhale(97.02,.54,.017);slide(99.04,1.16)
 portal(99.18,2.17,.71);wind(99.51,4.37,.028);slide(102.43,1.42);glass(103.82,.86)
 thud(103.97,1.12);portal(104.07,6.35,1.21);wind(104.85,13.51,.032)
 rustle(105.02,1.35);passby(105.13,1.71,.043)

 offset=0
 for j,p in enumerate([116.23,117.85,119,120.06,121.57,122.14,124.12,126.16,127.18,128.18,129.7,130.38]):
  passby(p,.73,.052,(-.91,.72) if j%2==0 else (.73,-.81))
 for p in [120.5,122.49,124.5,126.5,128.51]:thud(p,.78)
 shower(120.42,2.02);web(123.13,.89,-1)
 for a in [122.56,122.95,123.56]:rustle(a,.32,.03)
 rustle(124.52,.71,.034);city(124.54,2.02)
 glass(126.48,1.28);portal(126.61,1.91,.86)
 wind(128.19,10.74,.027);rails(129.53,3.47)
 web(131.18);thud(131.7,.68);tension(131.79,1.65);latch(133.35,1.2)
 glass(133.48,.58);thud(133.43,1.21)
 braking(133.42,2.11,.035);rustle(134.91,.76,.033);heart(134.66,1.13);heart(135.39,.98)
 thud(135.75,.78);tension(135.75,1.74)
 for i in range(4):
  rustle(136.42+.156*i,.172,.046);latch(136.428+.156*i,.24)
 web(137.16,.62);web(137.75,.86,-1);web(138.17,.84);thud(138.38,1.18);glass(138.36,.31)
 heart(139.49,.85);inhale(140.14,.757,.039)
 knock(141.125,1.12,True,-.19);heart(141.13,.49)
 passby(142.08,.68,.045);wind(142.42,6.81,.028)
 thud(142.54,.73);rustle(143.41,.37)
 passby(144.26,.963,.043);web(144.98,1,-1);passby(145.5,.69,.055,(-.87,.72))
 web(146.294,1);thud(146.91,.74)
 for i in range(6):web(147.06+.139*i,.46,(-1)**i)
 tension(147.87,1.23);braking(147.22,1.92,.031);portal(147.89,1.22,1.13)
 thud(149.105,1.48);glass(149.14,.53);thud(149.63,1.06);thud(150.09,.55)
 passby(149.32,1.76,.045);heart(151.56,.73)
 knock(152.57,1.06,False,.37);inhale(153.25,.436,.014)
 knock(154.47,.95,True,-.31);heart(154.47,.44)
 city(155.68,9.52);wind(155.74,9.62,.019);web(155.84,.72);passby(155.98,1.68,.034)
 for i in range(7):
  rustle(157.9+i*.302,.18,.012);thud(157.961+i*.302,.118)
 glass(160.79,.31);inhale(161.84,.61,.022)
 rustle(163.38,.49);web(164.5,.84);passby(164.59,.91,.045)
 hum(165.18,5.29);wind(165.67,4.68,.005);thud(170.64,.92);wind(170.54,3.46,.014)
 for j in range(2):
  t=tm(1.04);ir=air(t,270,6500)*ramp((t-.037)/.033)*np.exp(-t*6.3)
  ir*=.196/np.linalg.norm(ir)
  for dt,vol in [(.071,.091),(.138,.108),(.278,.073)]:ir[round((dt-.01*j)*S)]+=vol
  snd[:,j]+=signal.fftconvolve(snd[:,j],ir)[:len(snd)]

 t=tm(174)
 snd[:]*=curve(t,[(0,.23),(.15,1),(17.14,1),(17.46,.026),(18.06,.02),(18.59,1),(36,.9),(39,.86),(42,1),(44.9,.67),(67.21,.71),(67.31,1),(70.41,.7),(71.3,1),(90,1),(91,.77),(93,.95),(101,.92),(104,1),(138.51,1),(138.88,.09),(139.4,.92),(149.15,1),(149.4,.52),(149.61,.89),(152.21,1),(154,.63),(154.47,1),(167.82,1),(168.33,.09),(170.41,.042),(170.62,1),(173.85,0)])[:,None]
 wavfile.write('effects.wav',S,snd.astype('f'))
def under_dialogue(size,reads):
 # Lead by five frames so that even soft opening consonants have space.
 key=np.zeros(size,'f')
 for a,b,*_ in reads:
  i=max(0,int((a-.233)*S));j=min(size,int((b+.365)*S))
  x=np.arange(i,j)/S
  k=ramp((x-a+.232)/.188)*ramp((b+.365-x)/.319)
  np.maximum(key[i:j],k,out=key[i:j])
 return key[:,None]
def finish():
 import json
 reads=json.load(open('cues.json'))
 s,v=wavfile.read('vocal.wav');v=signal.resample_poly(v,2,1,axis=0)
 fx=wavfile.read('effects.wav')[1]
 sp=wavfile.read('dialogue.wav')[1]
 def lev(a):return np.sqrt(np.maximum(0,ndimage.uniform_filter1d((a*a).mean(axis=1),int(S*.135))))
 env=lev(v)
 f=fx*(1-.32*ramp(env/.084))[:,None]
 key=under_dialogue(len(sp),reads)
 bed=v*1.14*(1-.778*key)+f*.946*(1-.595*key)
 sp*=1.048
 for a,b,name,words in reads:
  sl=slice(round(a*S),round(b*S))
  print(f'{a:7.2f} {name:6} {words:30} {20*np.log10(rm(sp[sl])/rm(bed[sl])):5.1f} dB over background')
 x=sp+bed
 x=signal.sosfilt(signal.butter(2,38,btype='highpass',fs=S,output='sos'),x,axis=0)
 x=.841*np.tanh(x*1.84)
 wavfile.write('master.wav',S,x.astype('f'))
 print('Stereo RMS, peak, correlation',rm(x),np.max(np.abs(x)),np.corrcoef(x.T)[0,1])
if __name__=='__main__':
 from castvoice import speak
 speak();sound();finish()
