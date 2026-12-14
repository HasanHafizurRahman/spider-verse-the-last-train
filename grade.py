import ctypes as ct
pr=ct.CDLL('./screen.so').screenprint
pr.argtypes=[ct.c_void_p]+[ct.c_int]*3+[ct.c_float]*3
pr.restype=None
def grade(s,f=0,fringe=1.55,glow=1,ink=1):
 s.flush();pr(ct.addressof(ct.c_ubyte.from_buffer(s.get_data())),s.get_width(),s.get_height(),f,fringe,glow,ink);s.mark_dirty();return s
