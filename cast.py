from talent import *
def title(x,y,z,u=1,angle=-.065):
 with T(x,y,z,angle):
  for j,(w,word,h,left,co) in enumerate([(285,'THE',81,-444,Y),(600,'LAST',115,-119,WH),(926,'TRAIN',174,-450,Y)]):
   v=ease(3.4*u-j*.35);dx=((-1)**j)*1680*(1-v)
   with T(left+dx,[0,0,193][j]):
    for r,c in [(4,N),(2,'f60951'),(1,CYN),(0,N)]:
     txt(-r*4,r*5,word,h,c,w,'Oswald',-.23,c,13)
    txt(0,0,word,h,co,w,'Oswald',-.23,N,1)
  for j in range(6):
   L(al(WH,sm(3*u-1.7)),j*.77+1,-442-13*j,32+j*28,-326-17*j,32+j*28)
  if u>.52:txt(19,246,'A   S P I D E R - V E R S E   F A N   F I L M',23,al(WH,sm(4*u-2.1)),719,'Barlow Condensed',-.14,align=.5)
def sheet(w=3200):
 s=init(w,31)
 R(0,0,1280,720,N)
 for j,(name,co) in enumerate([('MILES MORALES',WH),('AARON DAVIS',Y),('GWEN STACY',CYN)]):
  x=j*435-8
  with mask([x+(0 if j==0 else 36),3,x+466,3,x+420,429,x-10,429]):
   with T(x,0):
    R(-30,-4,526,477,G(51,351,432,41,['130e38','310829','18092c'][j],['dd1245','bb4924','5e2ba3'][j],['fe7f56','ffdc81','4efafa'][j]))
    burst(211,181,2,co+'44',29)
    if j==0:human(0,228,246,1.08,-.39,-.032,-.084,.98,.04,.15,.028,.47,0,.39,flip=-1)
    if j==1:human(1,221,214,1.19,-.43,.014,.091,.92,.06,.81,.1,.06,0,.05,.93)
    if j==2:cast(1,'stand',199,368,2.21,.052,head=(-.61,.18,-.07))
    R(-30,302,546,142,V(310,426,N+'00',N+'d9',N))
    txt(30,398,'0'+str(j+1),17,co,28,slant=0)
    txt(76,399,name,32,co,None,slant=-.19)
 with clip(0,433,1280,288):
  skyline(.7,125,-310,-.05);R(0,432,1280,290,H(136,1290,N,'281036ad','390f3327'))
  with T(0,0):title(262,539,.459)
  dust(1)
  for j,(k,p,x,y,z,a) in enumerate([(0,'pend',578,532,.39,.36),(0,'bow',820,522,.64,-.07),(1,'swan',1101,528,.48,-.44)]):
   pt=cast(k,p,x,y,z,a,hot=.23,hands=(0,2))
   if j!=1:web(*pt[1],x+164,368,2,2)
  txt(37,700,'C H A R A C T E R   S T U D I E S     /     B R O O K L Y N     0 0 : 0 1',10,WH,358,slant=0)
 L(WH,1.7,0,431,1280,431)
 grade(s,17,1.16,1.18,.77)
 return s
if __name__=='__main__':sheet().write_to_png('cast.png')
