import sys,os,subprocess,time
from concurrent.futures import ProcessPoolExecutor
from edit import frame,frames
start=time.time()
def section(spec):
 a,b,w=spec
 os.makedirs('segments',exist_ok=True)
 name=f'segments/w{w}_{a:04d}.mp4'
 cmd=['ffmpeg','-y','-nostdin','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{w}x{w*9//16}','-r','24','-i','pipe:0','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','1','-filter_threads','1','-preset','veryfast' if w<1200 else 'veryfast','-crf','19' if w<1200 else '17.8','-maxrate','16M','-bufsize','24M',name]
 proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 try:
  for i in range(a,b):
   surf=frame(i,w)
   proc.stdin.write(surf.get_data())
 finally:proc.stdin.close()
 if proc.wait():raise RuntimeError("FFmpeg did not finish segment "+name)
 print(name,b-a,round(time.time()-start,2),flush=True)
if __name__=='__main__':
 start=time.time();w=int(sys.argv[1]);a,b=map(int,sys.argv[2:4])
 if b>a:
  with ProcessPoolExecutor(max_workers=int(os.environ.get('WORKERS',7))) as p:list(p.map(section,[(i*48,(i+1)*48,w) for i in range(a,b)]))
