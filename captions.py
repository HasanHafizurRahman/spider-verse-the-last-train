import json,re
def timecode(t):
 ms=round(1000*t);return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
def seconds(tc):
 h,m,s,ms=map(int,re.split('[:,]',tc))
 return h*3600+m*60+s+ms*.001
cc=[]
for a,b,name,words in json.load(open('cues.json')):
 if cc and name==cc[-1][2] and a-cc[-1][1]<.42:
  cc[-1][1]=b;cc[-1][3]+=' '+words
 else:cc.append([a,b,name,words])
for q in cc:q[3]='['+q[2]+'] '+q[3]
for entry in open('One_More_Second.en.srt').read().strip().split('\n\n'):
 _,tc,words=entry.splitlines();a,b=map(seconds,tc.split(' --> '))
 if 6<a<7:a=8.085
 if 9<a<10:b=11.535
 if 74<a<75:b=78.79
 if 105<a<106:b=107.695
 if 143<a<144:a=144.16
 cc.append([a,b,'',words])
cc.sort()
for i,q in enumerate(cc):
 q[1]=min(cc[i+1][0]-.024 if i+1<len(cc) else 174,max(q[0]+1.11,q[1]+(.256 if q[2] else 0)))
 assert q[1]>q[0]
with open('Full_Cast.en.srt','w') as f:
 for i,(a,b,_,line) in enumerate(cc,1):print(i,timecode(a)+' --> '+timecode(b),line,'',sep='\n',file=f)
