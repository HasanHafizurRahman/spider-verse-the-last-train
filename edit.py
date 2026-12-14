from beats import *
frames=24*174
def frame(i,w):
 s=init(w,i);t=i/24
 sequence(t)
 grade(s,i,.91 if t<28 or 113<=t<=150 else .47,1.08,1.04)
 R(0,0,1280,52,'04030a');R(0,668,1280,52,'04030a')
 return s
