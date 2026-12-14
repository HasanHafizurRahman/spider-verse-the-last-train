"""A shorter exchange for the trailer. Use an original shot with only the spoken line."""
import sys,subprocess
from edit import frame
import reunion
letter=reunion.letter
def alt(x,y,text,*args):
 if text=='I know, kid.':return
 letter(x,y-59,text,*args)
reunion.letter=alt
start,n=map(int,sys.argv[1:])
cmd=['ffmpeg','-nostdin','-v','error','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','24','-i','pipe:0','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-threads','1','-filter_threads','1','-f','rawvideo','pipe:1']
proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
for count in range(n):
 s=frame(start+count,1920)
 proc.stdin.write(s.get_data())
proc.stdin.close()
assert proc.wait()==0
