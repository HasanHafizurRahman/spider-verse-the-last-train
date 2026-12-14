from edit import *
import sys,traceback
for ss in sys.argv[1:]:
 try:frame(round(float(ss)*24),768).write_to_png('still/'+ss+'.png')
 except Exception:
  traceback.print_exc()

