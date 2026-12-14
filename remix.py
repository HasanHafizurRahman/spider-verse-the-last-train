import numpy as np,json
from scipy.io import wavfile
from scipy import signal,ndimage
import effects as fx
from trailer import trailer
from boards import cuts
S=48000
def read(stem):
 r,x=wavfile.read(stem+'.wav')
 return x if r==S else signal.resample_poly(x,2,1,axis=0)
v=read('vocal');e=read('effects');sp=read('dialogue')
def montage(name,length,edit,song,accents):
 a=np.zeros((length*S,2))
 b=np.zeros_like(a)
 def cut(out,material,t,start,duration,g=1,fade=.014):
  i,k,n=[int(round(j*S)) for j in (t,start,duration)]
  n=min(n,len(out)-i,len(material)-k)
  t0=np.arange(n)
  out[i:i+n]+=material[k:k+n]*g*np.clip(np.minimum(t0,n-1-t0)/int(S*fade),0,1)[:,None]
 reads=json.load(open('cues.json'))
 cues=[]
 def speech(t,src,d):
  for start,end,role,line in reads:
   if start>=src and start<src+d:
    assert start>=src and end<=src+d,(line,src,d)
    cues.append((t+start-src,t+end-src,role,line))
  cut(b,sp,t,src,d,1.05,.008)
 for j,(dst,source,*_) in enumerate(edit[:-1]):
  d=edit[j+1][0]-dst
  cut(a,e,dst,source,d,.98)
  if length==60 and dst==56.5:source+=.14
  speech(dst,source,d)
 if length==60:speech(71/24,7.065,1.026)
 else:speech(3.239,11.644,.543)
 for t,start,d,g in song:cut(a,v,t,start,d,g,min(.135,d*.09))
 fx.snd.fill(0)
 accents()
 a+=fx.snd[:len(a)]
 level=np.sqrt(np.maximum(0,ndimage.uniform_filter1d((b*b).mean(axis=1),int(S*.16))))
 x=a*(1-.692*fx.under_dialogue(len(a),cues))+b
 for start,end,k,q in sorted(cues):
  sl=slice(round(start*S),round(end*S));level=20*np.log10(fx.rm(b[sl])/fx.rm(x[sl]-b[sl]))
  print(name,k,round(start,3),q,round(level,1))
 x=signal.sosfilt(signal.butter(2,38,btype='highpass',fs=S,output='sos'),x,axis=0)
 x=.85*np.tanh(x*2.22)
 x*=np.interp(np.arange(len(x))/S,[0,.01,length-.27,length],[0,1,1,0])[:,None]
 wavfile.write(name+'.wav',S,x.astype('f'))
def shortfx():
 fx.passby(.58,.85,.045);fx.passby(2.515,.63,.048);fx.thud(2.935,.67)
 fx.heart(3.68,.97);fx.heart(4.28,.82);fx.thud(5.67,.86);fx.thud(6.15,.51)
 fx.heart(6.83,.6);fx.passby(9.99,.9,.047)
 fx.passby(10.78,.45,.054);fx.thud(11.55,.53);fx.heart(12.48,.83);fx.thud(13.16,1.15)
def reelfx():
 fx.passby(1.36,.79,.046);fx.thud(2.97,.72);fx.latch(4.18,.57);fx.web(5.57)
 fx.heart(8.74,.76);fx.heart(11.1,.68);fx.rustle(11.86,.91,.027);fx.thud(17.365,.63);fx.rustle(20.47,.7,.028)
 fx.rustle(22.1,.36,.027);fx.thud(23,.56);fx.portal(22.68,1.41,.62);fx.passby(23.43,.64,.022)
 fx.heart(27,.61);fx.heart(30.73,.52);fx.thud(33.81,.87);fx.passby(34.64,1.25,.035)
 fx.thud(35.5,.72);fx.web(36.11,.89);fx.thud(37.49,.57);fx.glass(38.8,.39)
 fx.thud(39,.67);fx.latch(41.02,1.12);fx.thud(41.23,.8);fx.web(48.18,.81)
 fx.passby(45.63,.5,.051);fx.knock(51.628,.79,True,-.47)
 fx.heart(52.66,.48);fx.thud(58.5,.93)
montage('shortmix',15,[(a/24,b) for a,b in trailer],[(0,6.53,3.65,1.09),(3.67,84.29,1.49,.85),(5.21,19.37,2.27,.92),(7.51,67.38,2.87,.65),(10.5,120.4,4.47,1.08)],shortfx)
montage('reelmix',60,cuts,[(0,.12,2.51,1),(2.19,6.42,3.59,1.06),(5.98,22.02,3.6,1.03),(9.65,35.77,2.77,1),(11.75,57.87,5.625,.79),(17.375,68.705,3.04,.85),(20.418,78.76,2.5,.64),(23,84.21,4.69,.86),(27.14,94.06,4.3,.9),(33.51,120.41,4.19,1.06),(37.6,126.4,4.29,1.11),(41.67,137,1.23,.93),(46.02,143.26,5.8,1.09),(52.96,162.19,3.18,1.06),(58.42,168.61,1.58,1.03)],reelfx)
