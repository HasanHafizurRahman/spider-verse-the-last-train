"""One More Second. Phoneme score, glottal source and vocal tract simulation.
All times in seconds. Notes in concert pitch. No audio files are read."""
import numpy as np
from scipy import signal,ndimage
from scipy.io import wavfile
S=24000
rng=np.random.default_rng(54934)
def times(d):return np.arange(round(S*d))/S
def cut(x,a,b):return signal.sosfilt(signal.butter(2,[a,b],btype='bandpass',fs=S,output='sos'),x)
def rms(x):return np.sqrt(np.mean(x*x)+1e-10)
def noise(n,a,b):
 x=cut(rng.standard_normal(n),a,b)
 return x/rms(x)
def ramp(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
# F1-F4. The fifth turbulent pole at 4850 is shared.
phon={
 'aa':[867,1350,2835,3560], 'ao':[650,1040,2850,3570], 'ae':[844,1810,2820,3730],
 'ah':[732,1392,2800,3750], 'aw':[744,1190,2935,3700], 'ee':[317,2666,3210,3960],
 'ih':[494,2260,2966,3840], 'eh':[628,2050,2880,3730], 'er':[469,1430,1831,3450],
 'uh':[452,1120,2784,3710], 'oo':[367,830,2493,3380], 'oh':[513,944,2670,3540],
 'ax':[544,1520,2600,3550], 'l':[388,1100,2781,3765],
 'm':[290,1080,2050,3240], 'n':[316,1585,2316,3530],'ng':[320,2240,2550,3610],
 'r':[407,1335,1720,3550],'w':[320,689,2370,3560],'y':[296,2502,3270,3940],
 'd':[388,1926,2905,3770], 'g':[350,1900,2280,3750], 'b':[358,997,2380,3630],
 'th':[424,1540,2670,3490], 'v':[363,1032,2335,3410]}
# onset / sustained nucleus / glide / coda
words={'when':'w eh - n','the':'th ax - -','sun':'s ah - n','goes':'g oh uh z','down':'d aa uh n',
 'and':'- ae - n','your':'y ao er -','on':'- aa - n','own':'- oh uh n',
 'home':'h oh uh m','sing':'s ih - ng','you':'y oo - -','ill':'- aa ih l',
 'hold':'h oh uh l','through':'thr oo - -','night':'n aa ih t','noise':'n ao ih z',
 'my':'m aa ih -','voice':'v ao ih s','fol':'f aa - -','low':'l oh uh -',
 'youre':'y uh er -','nev':'n eh - v','er':'- er - -','a':'- ax - -','lone':'l oh uh n',
 'mm':'- m - -','ah':'- aa - -','oh':'- oh uh -','ooh':'- oo - -','hmm':'h m - -','ha':'h aa - -','hm':'h m - -','ho':'h oh - -'}
def synth(notes,durs,words0,shape=1.,airy=.36,ens=0,vs=1):
 durs=np.array(durs)
 ns=np.r_[0,np.cumsum(durs)]
 length=ns[-1];t=times(length);n=len(t)
 labels=words0.split();assert len(labels)==len(notes)==len(durs)
 knots=[];contour=[];air=np.zeros(n)
 def setp(x,phone,amp):
  knots.append([x,amp,*phon[phone],float(phone in ('m','n','ng'))])
 def fuzz(x,dt,a,b,amp):
  ix=max(0,round(x*S));ln=min(n-ix,round(dt*S))
  if ln>4:air[ix:ix+ln]+=amp*noise(ln,a,b)*np.sin(np.linspace(0,np.pi,ln))**1.32
 prev=notes[0]-1.9
 for i,(note,dur,key) in enumerate(zip(notes,durs,labels)):
  on,ph,gl,end=words[key].split();a,b=ns[i:i+2]
  amp=rng.uniform(.90,1.06)*(1 if dur>.35 else .88)
  att=min(.39*dur,{'-':.038,'h':.12,'s':.117,'thr':.13,'w':.094,'d':.079,'y':.083,'v':.142,'th':.052}.get(on,.069))
  tail=min(.39*dur,.171 if end!='-' else .121 if gl!='-' else .051)
  if gl!='-' and end!='-':tail=min(.46*dur,.32)
  if on in ['k','p','sp','st','fl']:
   if on in ['sp','st','fl']:fuzz(a,.072,2860,8980,.29);a+=.063
   fuzz(a,.025,1980,7060,.31)
   on='g' if on=='k' else 'b' if on in ['p','sp'] else 'l' if on=='fl' else 'd'
  if end=='d':fuzz(b-.044,.041,1190,4780,.136);end='n' if key=='sec2' else 't'
  if end=='k':fuzz(b-.073,.042,1460,5010,.28);end='t'
  if on=="tr":
   fuzz(a,.043,2460,8840,.34);on="r";att=.114
  if on=="t":
   fuzz(a,.046,2660,8750,.33);on="d"
  if key=="last":fuzz(b-.125,.084,3700,8250,.24)
  if key=="leaves":fuzz(b-.139,.096,1700,6130,.157)
  if key in ("heart","lights"):fuzz(b-.047,.045,2380,8220,.19)
  if key=="take":fuzz(b-.052,.042,2060,5420,.23)
  if on=='-':
   setp(a,ph,amp*(.51 if i else .02))
  elif on in ['s','h','f','thr']:
   lo,hi,am={'s':(3200,8600,.205),'h':(480,3590,.182),'f':(2500,7400,.195),'thr':(3100,8250,.17)}[on]
   fuzz(a-.003,att*1.19,lo,hi,am)
   setp(a,ph,.018);setp(a+att*.53,'r' if on=='thr' else ph,.032)
   if on=='thr':setp(a+att*.68,'r',.5)
  elif on in ['g','d','b']:
   setp(a-.021,on,.035);setp(a+att*.52,on,.052)
   hz=2870 if on=='d' else 1320
   fuzz(a+att*.44,.036,hz,3.22*hz,.238)
   setp(a+att*.68,on,.41)
  else:
   setp(a,on,.26);setp(a+att*.71,on,.49 if on!='v' else .18)
   if on in ('th','v'):fuzz(a,att*.99,730,4130,.221)
  setp(a+att,ph,amp*.88)
  setp(a+att+.33*(dur-att-tail),ph,amp)
  setp(b-tail,ph,amp*(.8 if dur>.6 else .94))
  if gl!='-':
   setp(b-tail*(.48 if end!='-' else .21),gl,amp*.84)
   ph=gl
  if end in ['s','z','t','v']:
   d=tail*.42 if gl!='-' else tail*.72
   fuzz(b-d,d,3830 if end in ('s','z') else 960,8870,.193 if end!='v' else .094)
   setp(b-d,ph,.34 if end!='t' else .12);setp(b-.001,ph,.027)
  elif end!='-':
   setp(b-tail*.34,end,.64)
   setp(b-.001,end,.38)
  else:setp(b-.001,ph,amp*(.25 if i==len(notes)-1 else .61))
  nt=note+rng.normal(0,.041+ens*.083)
  contour.extend([(a,prev),(a+att*.64,prev*.37+nt*.63-.12),(a+att+.03,nt+.13)])
  if dur>.49:
   contour.extend([(a+dur*.43,nt-.08),(a+dur*.65,nt+.026),(a+dur*.83,nt-.13)])
  contour.append((b-.003,nt-(.99 if i==len(notes)-1 else .46)))
  prev=nt-.18
 # overlapping glottal pulse harmonics with continuous phase, aspirated source and staggered vibrato
 knots=np.array(knots);contour=np.array(contour)
 ts=t[::22];q=np.array([np.interp(ts,knots[:,0],yy) for yy in knots[:,1:].T])
 q=ndimage.gaussian_filter1d(q,2.76,axis=1)
 track=np.interp(t,ts,q[0])**1.42
 endenv=ramp(t/.021)*ramp((length-t)/min(.16,durs[-1]*.24))
 pitch=np.interp(ts,contour[:,0],contour[:,1])
 wave=rng.random()*np.pi*2
 wave2=rng.random()*np.pi*2
 rate=rng.uniform(4.74,5.97)
 pitch+=.173*(.68+.44*np.sin(3.95*ts+wave2))*np.sin(2*np.pi*rate*ts+.78*np.sin(ts*3.2+wave2)+wave)*vs
 pitch+=.073*np.sin(ts*12.2+wave2)+.035*np.sin(ts*31.9+wave)
 pitch+=ndimage.gaussian_filter1d(rng.standard_normal(len(ts)),6)*.155+rng.normal(0,.036+ens*.055)
 pitch+=.17*np.sin(ts*7.5+wave2)+.06*np.sin(ts*18)
 freq=440.*2**((pitch-69)/12)
 f0=np.interp(t,ts,freq)
 phase=np.cumsum(f0*(1+.0016*rng.standard_normal(n))*2*np.pi/S)
 hm=np.arange(1,min(int(6880/np.min(freq)),54)+1)[:,None]
 F=hm*freq;nas=q[5];pulse=(1.26+.52*airy-.49*q[0])
 exc=(.87+.12*np.cos(hm*(1.92+.1*np.sin(ts*4.8))))*hm**(-pulse-.068)
 # Vowel-specific spectral tilt, formant peaks, nasal antiresonance and time-varying spectral phase
 res=.19+np.zeros_like(F);phs=np.zeros_like(F)
 centers=list(q[1:5])+[ts*0+4740.]
 for k,(ff,width,level) in enumerate(zip(centers,[78,102,156,217,300],[17.,13.1,5.45,2.65,.79])):
  ff=ff*shape*(1+.013*np.sin(2.17*ts+wave+.93*k)-.073*(1-q[0]))
  v=(F-ff)/(width*1.13)
  res+=level*(1-.72*nas if k else 1)/(1+v*v)**.8
  phs-=1.07*np.arctan(v)
 res*=exc*(1-nas*.8*np.exp(-((F-965)/490)**2))
 res[0]+=5.4+nas
 res/=np.sqrt((res**2).sum(axis=0))
 z=np.zeros(n)
 for j in range(len(hm)):
  z+=np.sin(phase*(j+1)+np.interp(t,ts,phs[j]))*np.interp(t,ts,res[j])
 z*=.96+.103*np.sin(12*t+wave)+.077*np.cos(5*t+wave2)+ndimage.uniform_filter1d(rng.standard_normal(n),191)*.19
 # A whispered component follows the same moving formants as the vocal folds.
 step=108
 src=rng.standard_normal(n+step*2)
 frames=np.lib.stride_tricks.sliding_window_view(src,step*2)[::step]
 win=np.hanning(step*2)
 freqs=np.fft.rfftfreq(step*2,1/S)
 spectrum=np.fft.rfft(frames*win,axis=1)
 intensity=0.
 for j,(bw,scale) in enumerate(zip([105,156,233,343],[.8,1,.61,.32])):
  ff=np.interp(np.arange(len(frames))*step/S,ts,q[1+j])*shape
  intensity=intensity+scale/(1+((freqs[None,:]-ff[:,None])/bw)**2)
 wframe=np.fft.irfft(spectrum*intensity,axis=1)
 whisper=np.zeros(len(src))
 for i0,fr in enumerate(wframe):whisper[i0*step:i0*step+2*step]+=fr
 whisper=whisper[step:step+n]
 h=noise(n,1180,7280)*(.009+.021*airy)+whisper/rms(whisper)*(.044+.12*airy)
 breath=h*(.69+.45*np.sin(phase))*(1.72-track*.87)
 return (track*(.69*z+breath*.92)+air)*endenv
mix=np.zeros((174*S,2))
def add(t,y,lev,pan=0):
 start=round(t*S);l=min(len(y),len(mix)-start)
 mix[start:start+l]+=y[:l,None]*lev*np.sqrt([1-pan,1+pan])
def line(t,syl,notes,durs,g=.25,chorus=0,lofi=False,base=1.03,airy=.64):
 x=synth(notes,durs,syl,base,airy)
 if lofi:
  sample=np.arange(len(x));warble=sample+4*np.sin(sample*.0006)+2.2*np.sin(sample*.0038)
  x=np.interp(warble,sample,x)
  x=cut(np.tanh(x*1.12),162,7550)
 add(t,x,g)
 if t>.3:add(t-.265,noise(5300,945,4470)*np.hanning(5300),g*.025,-.14)
 for j in range(chorus):
  oct=-12 if j>=2 else 0
  z=synth(np.array(notes)+oct,np.array(durs)*rng.uniform(.989,1.012),syl,[1,1.13,.92,.964][j],.49,1)
  add(t+rng.uniform(.013,.051),z,g*(.267 if not j//2 else .18),[-.51,.61,-.74,.85][j])
def choir(t,notes,durs,lev=.046,syl=None,parts=2):
 for i,seq in enumerate(notes):
  for j in range(parts):
   pan=(1 if j%2 else -1)*(.28+i*.19)
   x=synth(seq,np.array(durs)*rng.uniform(.981,1.015),syl or ' '.join(['ooh']*len(seq)),.88+.099*i+.058*j,.58,1,.79)
   add(t+rng.uniform(.003,.045),x,lev,pan)
words.update({'last':'l ae - t','train':'tr eh ih n','leaves':'l ee - z','lights':'l aa ih s','burn':'b er - n',
 'lay':'l eh ih -','hand':'h ae - n','heart':'h aa er t','thats':'th ae - s','where':'w eh er -','i':'- aa ih -',
 'go':'g oh uh -','one':'w ah - n','more':'m ao er -','time':'t aa ih m','take':'t eh ih t','me':'m ee - -',
 'stay':'s eh ih -','here':'h ih er -','with':'w ih - th','near':'n ih er -','mine':'m aa ih n',
 'be':'b ee - -','there':'th eh er -','hear':'h ih er -','now':'n aa uh -','light':'l aa ih t'})
def mark(x):
 s=int(round(x*1000))
 return f'{s//3600000:02d}:{s//60000%60:02d}:{s//1000%60:02d},{s%1000:03d}'
lyrics=[]
def lead(t,phrase,notes,durs,g=.164,ch=0,shape=.949,breath=.71,sub=None):
 line(t,phrase,notes,durs,g,ch,False,shape,breath)
 text=sub or phrase.replace("thats","that's").replace(' i ',' I ').replace('ill ',"I'll ")
 lyrics.append((t,t+sum(durs)+.17,text[0].upper()+text[1:]))
def export():
 with open('One_More_Second.en.srt','w') as out:
  for j,(a,b,c) in enumerate(lyrics):
   if j+1<len(lyrics):b=min(b,lyrics[j+1][0]-.042)
   print(j+1,file=out);print(mark(a)+' --> '+mark(b),file=out);print('♪ '+c+' ♪\n',file=out)
words.update({'if':'- ih - v','could':'k uh - d','bor':'b ao er -','row':'r oh uh -','sec':'s eh - k','sec2':'- ax - d',
 'id':'- aa ih d','spend':'sp eh - n','it':'- ih - t','sit':'s ih - t','ting':'t ih - ng','next':'n eh - s','to':'t oo - -','morn':'m ao er n','ing':'- ih - ng','finds':'f aa ih z','run':'r ah - n','ning':'n ih - ng','car':'k ae - r','ry':'r ee - -','ev':'- eh - v','beat':'b ee - t','of':'- ah - v','huh':'h ah - -'})
def score():
 # A held breath, then a tightening open fifth before the clock stops.
 line(.16,'mm ooh',[50,57],[1.03,1.46],.11,0,False,.92,.89)
 choir(2.4,[[38,41,43],[57,57,58],[62,60,62]],[1.62,1.62,.86],.028,'mm mm oh')
 choir(6.46,[[38,38,41,45],[50,53,57,60],[62,65,64,64]],[.79,.84,.79,1.45],.037,'ha oh oh ah')
 lead(6.64,'hold on',[57,62],[.68,1.61],.143,1)
 lead(9.37,'hold on',[65,64],[.57,1.76],.149,1)
 choir(10.34,[[46,45,43],[53,52,53],[65,61,62]],[1.22,1.49,1.31],.034,'ah oh hm')
 choir(14.31,[[45,45,45],[57,57,57],[60,61,64]],[.97,.71,1.2],.035,'hm hm ah')
 # The suspended second. Let the knock interrupt the first half of the refrain.
 # Quiet hint of Aaron's three-note theme.
 line(19.46,'hmm mm mm',[50,53,57],[.58,.66,1.05],.086,0,False,.875,.86)
 lead(22.08,'when the last train leaves',[50,52,53,57,55],[.4,.29,.71,.68,1.31],.147)
 choir(22.12,[[38,41,43],[57,57,58]],[1.42,.72,1.31],.019,'mm mm ooh')
 lead(27.38,'and the lights burn low',[53,55,57,60,57],[.45,.32,.87,.62,2.02],.156)
 choir(27.47,[[41,43,45],[53,55,52],[60,62,64]],[1.51,.82,2.12],.025,'mm ooh mm')
 choir(31.65,[[41,43,45],[48,50,53],[57,58,60]],[.71,1.14,.65],.024,'hm hm ah')
 line(35.86,'hmm mm mm',[50,53,57],[.68,.65,1.47],.107,0,False,.882,.77)
 choir(39.33,[[38,43,41],[50,55,53],[57,58,60]],[1.36,1.49,2.41],.022,'hm mm ooh')
 line(48.41,'hm mm mm',[50,53,57],[.84,.72,1.25],.053,0,False,.977,.84)
 choir(51.33,[[43,48,41],[55,55,57]],[1.59,1.68,1.83],.019,'hm mm ooh')
 # short paired breath-laugh, two different registers
 for j in (0,1):
  for i in range(3):
   a=56.008+j*.26+i*.217
   ph=synth([51+9*j-i],[.17],'ha',.907+.154*j,1.36)
   add(a,ph*(.96-.19*i),.052,-.36+.72*(1-j))
 choir(57.89,[[41,43,45],[53,55,57],[60,62,64]],[.61,.69,1.38],.023,'hm mm ah')
 line(65.09,'hmm mm mm',[50,53,57],[.52,.48,.94],.103,0,False,1.09,.69)
 choir(67.46,[[46,43,41],[53,55,57]],[1.38,1.49,1.49],.025,'hmm mm mm')
 # First half of the lyric rests on the quiet reaction shot.
 lead(74.15,'if i could bor row one more sec sec2',[53,55,57,60,58,57,55,53,50],[.226,.306,.328,.49,.53,.555,.625,.53,1.24],.136,0,.926,.85,'If I could borrow one more second')
 choir(74.32,[[41,43,45,38],[53,55,57,53]],[.83,1.06,1.069,1.75],.022,'hm mm ooh mm')
 choir(79.89,[[45,43,41],[52,55,57],[61,62,64]],[1.25,1.44,1.66],.027,'oh oh mm')
 choir(84.23,[[46,48,45],[53,55,57],[62,64,61]],[1.83,1.47,2.48],.023,'mm oh ah')
 line(90.24,'hm mm',[50,48],[1.12,1.64],.058,0,False,.931,.84)
 choir(94.11,[[46,45],[53,57]],[2.44,1.69],.018,'mm mm')
 choir(98.31,[[43,45,50],[55,57,53]],[1.87,1.53,1.32],.017,'hmm oh mm')
 lead(105.35,'id spend it sit ting next to you',[53,55,57,60,58,57,55,53],[.26,.611,.29,.486,.46,.51,.38,1.24],.142,0,.936,.81,"I'd spend it sitting next to you")
 choir(105.38,[[46,48,50],[53,55,57],[62,60,62]],[1.31,.82,2.12],.022,'hm ooh mm')
 lead(110.04,'one more sec sec2',[55,57,60,57],[.69,.82,.53,1.55],.151,1,.971,.72,'One more second')
 choir(110.06,[[43,48,45],[55,55,57],[58,60,64]],[1.18,.51,2.07],.032,'ooh oh ah')
 # Twenty seconds of call and response, with a break for the drawing.
 choir(114.14,[[38,41,43,45],[50,53,55,57],[62,60,58,61]],[1.53,1.48,1.49,1.53],.032,'hm hm ho oh')
 lead(114.88,'hold on',[57,62],[.69,1.92],.156,2)
 lead(117.76,'hold on',[65,64],[.61,1.77],.149,2)
 choir(120.29,[[38,41,43,45],[50,53,55,57],[62,64,65,64]],[.89,1.12,1.01,1.05],.031,'ha ah oh ah')
 lead(120.53,'if i could bor row one more sec sec2',[57,60,62,65,64,65,67,65,62],[.19,.255,.29,.48,.38,.41,.603,.443,.86],.159,2,1,.62,'If I could borrow one more second')
 line(124.62,'hm mm mm',[62,65,69],[.36,.43,.94],.109,0,False,1.07,.76)
 lead(126.55,'id spend it sit ting next to you',[62,65,64,65,67,69,67,65],[.3,.53,.236,.34,.43,.45,.312,1.32],.153,2,1.02,.54,"I'd spend it sitting next to you")
 choir(126.51,[[46,48,50],[53,55,57],[62,64,65]],[1.13,1.19,1.65],.034,'ha oh ah')
 lead(130.67,'and when the morn ing finds me run ning',[62,64,65,69,67,65,64,62,60],[.224,.419,.245,.438,.346,.64,.43,.47,1.22],.152,2,1.01,.56,'And when the morning finds me running')
 choir(130.51,[[46,48,50],[58,60,57],[65,64,65]],[1.24,1.55,1.56],.03,'oh oh ah')
 choir(135.04,[[46,48,43,45],[53,55,55,57],[62,64,65,64]],[.8,.87,.77,1.04],.036,'ha ha ha ah')
 lead(135.12,'hold on',[69,67],[.55,2.365],.123,2,1.031,.5)
 # 0.08 - only the breath and the taps.
 choir(142.71,[[46,48,50],[53,55,57],[62,64,65]],[1.62,1.57,2.69],.033,'ha oh ah')
 lead(143.52,'ill car ry ev ry beat of you',[60,65,67,69,67,65,64,62],[.33,.49,.542,.473,.508,.949,.401,1.727],.161,2,1.02,.52,"I'll carry every beat of you")
 choir(146.99,[[38,41],[50,53],[57,60]],[.77,1.28],.032,'ah ah')
 choir(150.35,[[38,41],[53,53]],[.844,1.19],.019,'oh mm')
 choir(155.88,[[41,43,46,48],[53,55,58,60],[60,62,65,64]],[1.43,1.31,1.52,1.72],.025,'hm ooh oh mm')
 lead(156.19,'one more sec sec2',[57,60,62,65],[.59,.76,.69,1.24],.134,1,.954,.68,'One more second')
 lead(159.65,'here with you',[65,64,60],[.53,.45,1.07],.13,0,.942,.78)
 line(162.25,'hmm mm mm',[50,53,57],[.69,.72,1.34],.116,0,False,1.069,.85)
 choir(170.68,[[38,41,38],[50,53,50],[57,60,57]],[.63,.66,1.69],.034,'hm ooh mm')
 line(170.72,'hm mm mm',[50,53,50],[.63,.66,1.74],.095,0,False,.902,.79)
 x=mix.copy()
 for i in range(2):
  tt=times(3.42)
  ir=noise(len(tt),236,5160)*np.exp(-tt*1.85)*ramp((tt-.028)/.056)
  ir*=.37/np.linalg.norm(ir)
  for delay,level in [(.031,.068),(.061,.111),(.152,.114),(.279,.063),(.397,.041)]:ir[round(S*(delay+.012*i))]+=level
  v=signal.fftconvolve(mix[:,i],ir)[:len(x)]
  x[:,i]+=v*np.interp(times(174),[0,10,18,25,38,49,73,86,94,114,126,141,170,174],[1.39,1,1.37,1.22,1.71,1.12,1.33,1.61,1.1,1.37,1.05,1.27,1.5,1.61])
 x+=.23*signal.sosfilt(signal.butter(2,[1730,5480],btype='band',fs=S,output='sos'),x,axis=0)
 x*=np.interp(times(174),[0,.21,16.88,17.24,18.1,19,61,63,65,66,103.2,103.86,104.65,105.07,138.06,138.53,142.36,142.73,149.01,149.13,150.21,150.45,152,152.49,155.44,155.95,165.2,165.6,170.62,170.69,173.42,173.98],[0,1,1,.01,0,1,1,.18,.13,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0])[:,None]
 wavfile.write('vocal.wav',S,x.astype('f'))
 export()
if __name__=='__main__':score()
