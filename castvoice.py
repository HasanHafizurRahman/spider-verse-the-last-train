"""Performance cue sheet and voice processing. Audio in seconds, markers in screen time."""
from direct import take
import subprocess, functools, numpy as np, json
from scipy import signal,ndimage
from scipy.io import wavfile
S=48000
# Start, end of spoken phrase, character, text, vocal effort. Negative efforts are whispered.
cues=[
 (1.515,2.92,'Kid','Can you catch us?',.53),
 (7.13,7.99,'Miles','I got you.',.89),
 (11.675,12.177,'Gwen','Miles!',1),
 (12.23,13.945,'Gwen','One second to impact!',1),
 (19.49,20.85,'Miles','Time stopped?',-.3),
 (31.58,32.83,'Miles','What about them?',.57),
 (33.46,35.41,'Aaron','One second out there.',-.11),
 (36.21,36.99,'Aaron','In here?',.06),
 (37.44,38.982,'Aaron','A whole train ride.',.15),
 (45.738,46.956,'Miles','Uncle Aaron?',-.46),
 (49.309,50.097,'Aaron','Look at you,',.03),
 (50.294,51.14,'Aaron','little man.',.09),
 (52.24,53.34,'Aaron','You got tall.',.23),
 (54.121,54.498,'Miles','Nah.',.17),
 (54.617,55.748,'Miles','You got shorter.',.37),
 (57.94,59.68,'Aaron','Remember that shot?',.1),
 (60.93,61.82,'Aaron','First beat.',.24),
 (62.02,62.69,'Aaron','Breathe.',-.13),
 (63.48,64.34,'Aaron','Second beat.',.24),
 (64.58,65.08,'Aaron','Move!',.73),
 (68.88,70.21,'Miles','But you died.',-.51),
 (71.068,72.105,'Aaron','I know, kid.',-.16),
 (72.549,73.891,'Aaron','I kept your seat.',-.25),
 (78.84,80.148,'Miles','One more stop?',-.52),
 (81.69,82.634,'Aaron','I wish.',-.63),
 (84.654,85.31,'Gwen','Miles?!',.98),
 (86.374,87.598,'Gwen','We need you!',.79),
 (91.99,93.505,'Miles','If I get off...',-.43),
 (94.91,95.87,'Miles','I lose you',-.31),
 (96.013,97.648,'Miles','all over again.',-.4),
 (99.504,102.024,'Aaron','Then take me with you, kid.',-.31),
 (107.782,108.597,'Miles','Always.',-.28),
 (139.61,140.333,'Aaron','First beat.',-.14),
 (140.41,140.854,'Aaron','Breathe.',-.21),
 (140.95,141.714,'Aaron','Second beat.',.13),
 (141.886,142.35,'Aaron','Move!',.88),
 (142.603,143.495,'Miles','Gwen! The back!',1),
 (143.579,144.162,'Gwen','On it!',1),
 (151.584,152.48,'Kid','You caught us.',.05),
 (165.907,167.91,'Aaron','Proud of you, little man.',-.78)]
@functools.lru_cache(None)
def read(voice,words):
 cmd=['ffmpeg','-nostdin','-v','error','-f','lavfi','-i',"flite=voice="+voice+":text='"+words+"'",'-ar',str(S),'-f','f32le','-']
 raw=np.frombuffer(subprocess.check_output(cmd),dtype='<f4').astype(float)
 bounds=np.where(abs(raw)>.0045)[0]
 return raw[max(0,bounds[0]-960):min(len(raw),bounds[-1]+1510)]
def rms(x):return np.mean(x*x)**.5+1.e-8
def band(x,a,b):return signal.sosfilt(signal.butter(2,[a,b],btype='bandpass',fs=S,output='sos'),x)
def length(x,speed):
 if abs(speed-1)<.029:return x
 # Preserve the phonemes while fitting the dialogue to the exact span.
 cmd=['ffmpeg','-nostdin','-v','error','-f','f32le','-ar',str(S),'-ac','1','-i','-','-af',f'rubberband=tempo={speed:.6f}:pitch=1:transients=mixed:window=short:formant=preserved','-f','f32le','-']
 return np.frombuffer(subprocess.check_output(cmd,input=x.astype('<f4').tobytes()),dtype='<f4').astype(float)
def change(x,pitch,rate,effort,question,actor,rng):
 x=length(x,rate)
 a=np.linspace(0,1,len(x))
 # accent on the stressed vowel and falling release, quick upward turn on questions
 z=.014*np.sin(a*15+.72)+.021*np.sin(a*6.2)+.012*np.sin(a*24)
 z+=.051*effort*np.exp(-((a-.21)/.16)**2)
 z+=np.interp(a,[0,.24,.61,.81,1],[-.019,.016,-.015,.052 if question else -.014,.108 if question else -.072])
 z+=rng.normal()*np.sin(2*np.pi*a)*.014
 if actor=='Miles' and effort<0:z+=.013*np.sin(a*37)*np.exp(-((a-.7)/.31)**2)
 tt=np.cumsum(1/(1+z));tt*=len(x)/pitch/tt[-1]
 return np.interp(np.arange(tt[-1]),tt,x)
def voice(start,end,actor,words,e,rng):
 name,pitch,level,breath,pan={'Gwen':('slt',1.073,.113,.054,.135),'Miles':('awb',1.021,.106,.095,-.087),'Kid':('slt',1.312,.108,.14,.1),'Aaron':('rms',.961,.097,.227,.084)}[actor]
 pitch*=1+.065*e
 w=words.replace('...','.')
 if w=='I lose you':w+=','
 if w=='Gwen! The back!':w='Gwen, the back!'
 raw=read(name,w)
 rate=len(raw)/(S*pitch*(end-start))
 x=change(raw,pitch,np.clip(rate,.724,1.57),e,'?' in words,actor,rng)
 # soften sibilance and reshape the presence region for headphone and small speaker playback
 x=band(x,77 if actor=='Aaron' else 96,8050)
 x=x+.27*band(x,1710,3850)+(.18 if actor=='Aaron' else .04)*band(x,145,333)
 env=np.sqrt(np.maximum(0,ndimage.uniform_filter1d(x*x,2023)))
 x=x/(.013+env)**.23
 x=x/rms(x)
 f,t,Z=signal.stft(x,S,nperseg=1536,noverlap=1344)
 m=ndimage.gaussian_filter(abs(Z),(3.3,.67))
 air=signal.stft(rng.normal(size=len(x)),S,nperseg=1536,noverlap=1344)[2]
 air=signal.istft(m*air,S,nperseg=1536,noverlap=1344)[1][:len(x)]
 air=band(air,412,7290);air/=rms(air)
 if actor=='Aaron' and start>165:breath=.412
 elif actor=='Aaron' and start in [81.69,99.504,71.068]:breath=.287
 else:breath+=max(0,-e)*.223
 x=x*(1-breath)+air*breath
 z=1.84*np.tanh((.51+.083*max(e,0))*x/rms(x))
 z=take(z,start)
 ease=np.minimum(np.arange(len(z))/145,np.arange(len(z))[::-1]/371)
 z*=np.clip(ease,0,1)
 z*=level*(1+.125*e)/rms(z)
 return z,pan
def speak():
 rng=np.random.default_rng(143265);snd=np.zeros((174*S,2),'f')
 jaw={};rounding={}
 reads=[]
 for i,(start,end,k,line,e) in enumerate(cues):
  # independent noise seeds prevent changes to the other performances when adding lines
  ids={31.58,33.46,36.21,37.44,57.94,78.84,81.69}
  x,p=voice(start,end,k,line,e,np.random.default_rng(round(start*240)) if start in ids else rng)
  echo=.149 if start==33.46 else .119 if 60.9<start<65 else .199 if k=='Aaron' and 139<start<143 or start>165 else .115 if 17<start<39 or k=='Gwen' and 84<start<87 else .069
  # The comms and the late train have different early reflections.
  if k=='Gwen' and 84<start<87:
   x=.69*x+.47*band(x,302,3571)
  def put(y,secs,v,pan):
   ix=round((start+secs)*S);snd[ix:ix+len(y)]+=y[:,None]*np.sqrt([1-pan,1+pan])*v
  put(x,0,1,p)
  for dt,g,pan in [(.032,.82,-.7),(.061,.91,.76),(.13,.61,-.26),(.218,.53,.43),(.393,.24,-.45)]:
   put(band(x,201,4530),dt,echo*g,pan)
  # Speech envelope and mid-band energy move the jaw and change lip rounding.
  if k in ['Miles','Aaron','Kid']:
   y=band(x,231,1670);z=band(x,1800,4700);bass=band(x,140,604);edge=band(x,795,2450)
   for j in range(round(start*24)-1,round((start+len(x)/S)*24)+3):
    m=round((j/24-start+.036)*S)
    sl=slice(max(0,m-1520),max(0,m+1520))
    a,b=(rms(y[sl]),rms(z[sl])) if len(y[sl]) else (0,0)
    v=np.clip(.022+4.8*a-1.12*b,.021,.78)
    key=str(j)+'/'+str(int(k=='Aaron'))
    jaw[key]=round(float(v),4)
    if len(y[sl]):
     lo,hi=rms(bass[sl]),rms(edge[sl])
     rounding[key]=round(float(np.clip((lo-hi*.81-.006)*9,-.65,.96)),4)
  a=start+len(x)/S;reads.append([start,a,k,line])
  print(k,line,round(start,3),round(a,3),round(a-end,3),flush=True)
 json.dump(rounding,open('shapes.json','w'))
 json.dump(jaw,open('performance.json','w'))
 json.dump(reads,open('cues.json','w'),indent=1)
 wavfile.write('dialogue.wav',S,snd)
 return reads
if __name__=='__main__':speak()
