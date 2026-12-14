# Frame-accurate 15s cinema trailer. The reveal comes on a cut to silence.
import sys,os
trailer=[
 (0,0),                 # train reflected in the lens
 (30,1.33333),           # the question
 (70,4.76),              # crack with Gwen incoming offscreen
 (91,12.19),             # failing web
 (136,23.85),            # the late train
 (158,103.78),           # taps
 (179,45.62),            # Miles
 (211,72.361),           # Aaron
 (255,65.125),            # the release
 (267,66.22),            # the rim
 (277,67.64),             # the mural
 (289,77.5),             # the shoulder
 (301,104.0),            # the answer
 (316,170.67),            # title
 (360,0)]
if __name__=='__main__':
 import subprocess
 film='The_Last_Train_Two_Beats.mp4'
 out=subprocess.Popen(['ffmpeg','-nostdin','-loglevel','error','-y','-pix_fmt','yuv420p','-s','1920x1080','-r','24','-f','rawvideo','-i','-','-vf','fade=t=out:st=14.71:d=0.28','-c:v','libx264','-preset','veryfast','-crf','16','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','3','-filter_threads','1','teaser.mp4'],stdin=subprocess.PIPE)
 for j,(i,src) in enumerate(trailer[:-1]):
  n=trailer[j+1][0]-i
  if i==211:
   subprocess.run([os.environ.get('VIDEO_PYTHON',sys.executable),'pickup_teaser.py',str(round(src*24)),str(n)],check=True,stdout=out.stdin)
   continue
  cmd=['ffmpeg','-nostdin','-loglevel','error','-threads','2','-ss',str(round(src*24)/24),'-i',film,'-frames:v',str(n),'-an','-sn','-pix_fmt','yuv420p','-f','rawvideo','pipe:1']
  subprocess.run(cmd,check=True,stdout=out.stdin)
 out.stdin.close()
 assert out.wait()==0
