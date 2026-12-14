from render import *
picks=list(map(int,sys.argv[1:]))
with ProcessPoolExecutor(max_workers=7) as p:list(p.map(section,[(i*48,(i+1)*48,1920) for i in picks]))
