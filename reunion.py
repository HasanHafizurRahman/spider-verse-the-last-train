from metro import *
def saying(t,start,beats):
 return vocalshape(t,start,beats,[.28+.39*abs(sin(i*11+3.9)) for i in range(len(beats))])
def slip(x,y,z,progress,yaw=-.26,tilt=0,roll=-.03,pain=.3,tear=0,cold=.3,smile=.04):
 # Mask disintegrates in offset scraps during the shift between time zones.
 u=clamp(progress);m=730-u*946
 def bare():
  human(0,x,y,z,yaw,tilt,roll,blink(d.t,43.55,105.46),.015,smile,.078,pain,tear,cold,flip=-1)
 def suited():
  cast(0,'stand',x-22*z,y+187*z,2.33*z,-.035,head=(-yaw,tilt,roll),lid=.58+.42*u,hot=1-cold)
 if u<=0:suited();return
 if u>=1:bare();return
 path=[-20,751,-20,m+71]
 for j in range(65):path+=[j*21,m+cos(j*343)*22+86*sin(j*.074)]
 path.extend([1306,742])
 with mask(path):bare()
 with mask([-20,-390,-20,m+71]+path[4:-2]+[1306,-390]):suited()
 for j in range(99):
  X=(j*85.72)%1270;Y=m+86*sin(X*.074/21)+cos(j*237)*49
  if abs(X-x)>312*z:continue
  with T(X,Y,1,sin(j*72)*.42):
   R(0,0,3+j%5*8,3+j%7,[YELLOW,RED,N,WH,CYN][j%5])
 glow(x,m+33,476,WH,.56,.19)
def kin(t):
 u=t-54.5
 # Living impression in the old photograph
 R(0,0,1280,720,V(35,688,'502338','ac2d48','eb7c35'))
 for j in range(8):
  x=j*187-110
  L('fdcf5949',29,x,0,x-381,733)
 with T(615+20*u,330,.768+.039*u,-.105+.031*u):
  R(-446,-323,911,753,N+'9b')
  R(-464,-342,919,749,'fbeac3',N,3)
  with clip(-447,-325,887,590):
   R(-447,-325,887,590,V(-301,280,'803250','fd8c33','ffeb93'))
   burst(0,-108,.5,Y+'6f',24)
   human(1,107,9,1.127,-.27,.106,.23,.75,.04,.98,.12,.03,0,.075,1)
   human(0,-156,92,.757,-.17,-.07,.09,.95,.03,.87,.21,.03,0,.06,flip=-1)
   D('M-449 292 L-403 262 -275 192 -221 174 Q-165 207 -103 172 L19 219 65 291Z','ffac24',N,7)
   L(WH,8,-403,250,-285,193,-223,178)
   R(-447,-325,887,590,'ffae532b')
   for j in range(30):
    x=sin(j*523)*413;y=sin(3+j*457)*312;L('fff2dc45',1,x,y,x+11,y+18)
  txt(-377,349,'Me & Uncle Aaron',67,'3a1635',568,'Caveat',-.12)
  I('M264 308 Q294 274 320 303 Q374 260 384 302 Q402 328 341 357 Q300 357 264 308',6,RED)
 dust(t,False,.95)
YELLOW=Y
def family(t):
 if t<39.25:
  u=(t-36)/3.25
  cabin(t,-251+43*u,0,4.6)
  human(1,704+50*u,382+41*u,1.33+.45*u,-1.1+.71*sm(u*1.81),.198-.31*sm(u*2.1),.068,blink(t,36.61,38.73),.047,.63*sm(2.4*u-.59),0,.01,0,.04,0)
  halation(t,.51)
  chrome(-122+292*u,48);focus(.55)
 elif t<41.33:
  u=(t-39.25)/2.08;cabin(t,196+47*u,0,7)
  cast(0,'stand',563,616+76*u,3.82+1.56*u,.024,head=(.69-.31*sm(2*u),.17-.25*sm(u*2),-.16+.19*u),lid=.37+.63*ease(u*2.8),hot=.96)
  halation(t,.33)
 elif t<45:
  u=(t-41.33)/3.67
  cabin(t,-4-99*u,0,6)
  slip(531+61*u,389+12*u,1.48+u*.32,sm((u-.084)*1.67),-.53+.06*sin(6*u),-.069+.31*(sin(u*3.14)**6),.056,.55,.06,.08)
  halation(t,.51)
  shock(t,[(42.64,'ffb556',.49)])
 elif t<48.75:
  u=(t-45)/3.75;cabin(t,-302+73*u,0,4)
  human(1,975+208*u,393,1.5,-.98,.027,0,.7,0,.6,cold=.084,hp=0)
  focus(6)
  a=saying(t,45.76,[.24,.175,.46,.39])
  human(0,409+59*u,386,1.21+.21*u,-.94+.36*sm(3*u),-.067+.014*sin(t*4),-.05,.98*blink(t,45.42,47.85),.04,.02,a*.62,.68,.144*sm(u),.075,flip=-1)
  halation(t)
  letter(609,153,'Uncle Aaron?',308,(t-45.68)*3.6)
 elif t<51.75:
  u=(t-48.75)/3;cabin(t,-234-38*u)
  human(0,175-88*u,403,1.55,-.99,-.07,flip=-1);focus(7)
  hp=sm((u-.13)*3.1)
  a=saying(t,49.39,[.22,.13,.44,.25,.17,.27,.43])
  human(1,845-45*u,354,1.29+.119*u,-.71,.033+.068*cos(u*12),.15-.09*sm(3*u),blink(t,49.26,50.89),.029,.8,a,.08,.0,.08,hp)
  halation(t)
  letter(290,157,'Look at you,',261,(t-49.25)*3.2,Y,-1)
  letter(251,244,'little man.',243,(t-50.27)*3.2,Y,-1)
 elif t<54.5:
  u=(t-51.75)/2.75;cabin(t,-154+31*u)
  human(0,292+43*u,413,1.16,-.85,-.09,.03,blink(t,52.59),.035,.62*sm(u*1.9-.43),.046,.33,.18,.068,flip=-1)
  human(1,969-53*u,364,1.26,-.85,.026+.11*sin(7*u),.12,blink(t,53.44),.03,.85,saying(t,52.25,[.235,.326,.591]),0,0,.05)
  halation(t,.46)
  letter(496,130,'You got tall.',268,(t-52.18)*3.3,Y,1)
  # cut on the smile
 elif t<57.25:
  kin(t)
  if t>56.84:R(0,0,1280,720,al(N,sm((t-56.84)*2.5)))
 elif t<60.5:
  u=(t-57.25)/3.25
  R(0,0,1280,720,rad(595,312,642,'841842','201133','08071d'))
  # in memoriam, mural lit by a passing beam
  with T(651,388,1.03+.18*u,.09-.112*u):
   for j in range(12):
    for l in range(12):R(l*144-832+j%2*72,j*64-423,142,62,['351435','1c1236','491637'][(j*l+l)%3],r=3)
   for i in range(19):
    x=499*sin(i*492);R(x,42,4+i%7,135+74*sin(4*i),PUR)
   burst(0,-51,.33,'ee204489',31)
   E(0,-44,203,206,'6b2887',Y,4)
   with clip(-207,-244,414,415,207):
    human(1,0,-43,1,-.23,.117,.069,1,.08,.86,.13,.0,.0,.87)
   R(-301,82,612,110,N)
   txt(0,154,'AARON DAVIS',61,'ffe09a',550,align=.5)
   txt(0,207,'F O R E V E R   I N   O U R   H E A R T S',15,WH,377,slant=0,align=.5)
  rain(t,.85)
  R(0,0,1280,720,al(N,1-sm(u*4)))
  letter(94,138,'But you died.',288,(t-57.91)*2.38)
 elif t<65:
  u=(t-60.5)/4.5
  cabin(t,-269+106*u,0,3.4)
  human(1,908-95*u,368,1.12+.12*u,-.66-.23*sin(u*4),.056+.31*sin(pi*u),.052,blink(t,61.69,63.55),.046,.45,saying(t,61.11,[.219,.42,.25])*.8+saying(t,62.58,[.235,.351,.181,.625])*.85,.38,0,.04)
  halation(t)
  letter(188,155,'I know, kid.',302,(t-61.03)*3.15,Y,1)
  letter(114,257,'I kept your seat.',389,(t-62.47)*3.5,Y,1)
  if t>64.6:chrome(1457-(t-64.6)*4146,118)
 elif t<70:
  u=(t-65)/5;v=sm(2.16*u)
  cabin(t,-258+63*u,.25*sm((u-.77)*4),3)
  human(1,836+23*u,339,1.055,-.88+.49*v,.105+.053*sin(u*5),.22*v,.97-.92*sm(3*u-.6)+.95*sm(7*u-5.62),.02,.49+.31*v,.024,.13,.0,.07)
  human(0,187+374*v,236+175*v,1.08,-.69+.61*v,.065+.12*v,.43*-v,.96-.943*sm(4*u-.83),.04,.64*v,.046,.29,.172,.09,flip=-1)
  halation(t,.58)
  if u>.84:R(0,0,1280,720,al(MAG,(u-.84)*(.73+.48*sin(55*t))))
 else:farewell(t)

def tapclose(t,ats,glove=False):
 if glove:skyline(t,136,48);focus(6)
 else:cabin(t,31,.43,7)
 human(0,508, -247,2.88,0,.081,.02,cold=.29,ax=.04)
 v=0;curl=.18
 for q in ats:
  v+=exp(-((t-q)/.096)**2)
  curl+=.38*exp(-((t-q)/.146)**2)
 s=sm((t-ats[0]+1.44)/1.29)*(1-sm((t-ats[-1]-.29)/1.08))
 if not glove:reaching(1501-609*s-66*v,611-275*s+3*sin(t*11),5.32,1.82,.4+curl,.69,.05)
 else:macro(-278+528*s+114*v,475-97*s,4.95,-1.82,curl)
 for q in ats:
  tapfx(555,313,t-q)
  if not 140.8<t<142.55 and q<=t<q+.42:comic(808 if glove else 285,218,'TAP',55,163,Y,-.21,ease((t-q)*11),3)
 halation(t,.16)
def farewell(t):
 if t<72.8:
  u=(t-70)/2.8
  cabin(t,-180+117*u,.61+.28*u,0)
  titlex=606+59*u
  with T(titlex,313,1.34+u*.39,-.071+.04*cos(t)):
   R(-321,-106,642,226,H(-317,318,'3d2349','e5916c','a44a58','361539'),N,6,24)
   R(-304,-91,608,188,'120422','ffe594',2,17)
   E(-217,5,65,65,Y)
   txt(-217,42,'A',72,N,71,slant=0,align=.5)
   txt(34,-12,'L A S T   S T O P',24,WH,312,'Barlow Condensed',0,align=.5)
   txt(56,63,'END OF TIME',55,Y if int(t*4)%2 else 'ff475f',395,slant=0,align=.5)
   for i in range(44):R(-293,-81+i*4,583,1,N+'99')
  if 70.16<t<70.48:glitch(t)
  shock(t,[(70,MAG,.61)])
 elif t<76:
  u=(t-72.8)/3.2
  cabin(t,-233+112*u,sm(u*2),2)
  human(1,869+30*u,341,1.23,-.31-.59*sm(u*1.8),.09-.16*sm(u*1.6),.01,.93*blink(t,73.24),.057,.52*(1-sm(u*2.3)),.05,.29,0,.49)
  human(0,582-238*ease(1.25*u),413-24*u,1.21+.21*u,-.04-.29*sm(u*2)+1.12*sm((u-.33)*2.3),.19-.34*sm(u*2),-.44+.53*sm(u*2),sm(u*4)*blink(t,74.57),.0,.43*(1-sm(u*2)),.08+.13*u,.36,0,.15+.59*u,flip=-1)
  halation(t,.16)
  if u>.53:letter(486,132,'MILES?!',229,(u-.53)*8,CYN,0)
 elif t<78.9:
  u=(t-76)/2.9
  abyssline(19+u*.51,.7+.07*u)
  pts=cast(1,'swan',969-89*u,345+52*u,.83+1.24*u,-.29,head=(-.63+.45*u,.13,.09),hands=(5,2),lid=.66+.34*u)
  web(*pts[1],1318,-528,t,4)
  bits(t*.26)
  letter(131,160,'We need you!',352,(t-76.32)*2.91,CYN,1)
  clock(91,596,1)
 elif t<80.25:
  u=(t-78.9)/1.35;window(.78+u*.17)
  clock(140,557,1)
  glitch(t,.32*sm((u-.76)*4))
 elif t<84.25:
  u=(t-80.25)/4;cabin(t,-118+48*u,.99,6)
  human(1,1122,471,1.86,-1.19,.11,cold=.53)
  focus(9)
  human(0,426+46*u,418,1.68+.22*u,.66-1.11*sm(1.5*u),-.03+.38*sm(2*u)-.19*sm(3*u-2),-.031,blink(t,81.16,83.35)*(.86+.12*cos(6*u)),.02,.0,saying(t,82,[.19,.27,.33,.519])*.7,.88,.04+.24*u,.63-.22*u,flip=-1)
  halation(t,.07)
  letter(734,179,'If I get off...',301,(t-81.89)*2.8)
 elif t<88.5:
  u=(t-84.25)/4.25
  cabin(t,163-51*u,.76,8)
  human(0,445+25*u,393+18*u,2.26+.4*u,-.34-.137*sm(2*u),.14-.19*sm(u*1.6),-.03,blink(t,85.14,87.74)*(.83+.16*sm(2*u)),.026,.0,saying(t,84.94,[.35,.44,.26,.36,.23,.23,.31,.56])*.52,.94,.23+.77*u,.34,flip=-1)
  halation(t,.121)
  letter(866,193,'I lose you',264,(t-84.81)*3.2)
  letter(848,289,'all over again.',344,(t-85.95)*3.5)
 elif t<92.75:
  u=(t-88.5)/4.25
  cabin(t,-233+69*u,.54-.46*sm(u),7)
  human(1,774-128*u,377,1.67+.17*u,-.63+.24*sm(1.8*u),.065+.09*sin(u*7),.13,blink(t,89.12,91.76)*(.81+.16*sm(u*1.8)),.044,.16+.56*sm(u*1.5),saying(t,89.5,[.34,.39,.29,.28,.33,.35,.59])*.64,.54,.07,.32-.28*sm(u))
  halation(t,.3)
  letter(127,149,'Then take me',324,(t-89.4)*3.81,Y,-1)
  letter(107,244,'with you, kid.',316,(t-90.69)*3.6,Y,-1)
 elif t<96:
  tapclose(t,(94.03,94.52))
 elif t<99:
  u=(t-96)/3
  cabin(t,-209+69*u,.26,3)
  human(1,923-39*u,362,1.39,-.952,.073,.136,.95*blink(t,97.32),.01,.64,.0,.22,.0,.02)
  human(0,327+32*u,403,1.281,-.87,.036+.128*sin(u*7),-.061,.9-.89*sm(4*u)+.92*sm(4*u-2.12),.04,.02+.57*sm(u*1.89),.023+saying(t,97.79,[.29,.51])*.43,.69,.95,.14,flip=-1)
  halation(t,.43)
  letter(482,133,'Always.',201,(t-97.68)*3.1)
 elif t<101.5:
  u=(t-99)/2.5
  chasm(t*.29,650,305,-u*.5)
  gate(624,361,1.01+.43*u,sm(2*u),t)
  # behind Miles on the threshold
  human(0,234-135*u,459,1.31+.44*u,-2.39-.42*u,.025,-.09,cold=.59,ax=-2.77)
  bits(t*.32,1.38)
  clock(753,489,1)
 else:
  u=(t-101.5)/2.5
  cabin(t,-159+76*u,.16,2)
  human(1,668,343,1.2-.32*u,-.14,.014+.115*sm(u*1.9),.14,.94*blink(t,102.12)-.78*sm((u-.64)*3),0,.48+.39*sm(u*1.85),.033,.32,.071+.33*u,.071)
  wave=sm((u-.035)*2.22)
  reaching(1018-151*wave,801-371*wave,3.06-.41*u,3.39-.33*wave+.08*sin(u*13),.24-.13*wave+.12*sin(8*u),.86,.19)
  halation(t,.7)
  with T(0,0):
   for j in [-1,1]:
    x=641+j*(723-658*sm((u-.36)*1.83))
    R(x if j>0 else x-1077,0,1077,721,H(0,1280,'230f34','c36249','491d4c'))
    chrome(x,41)
  glow(641,361,815*sm(3*u-1.66)+1,Y,sm(3*u-1.66))
  shock(t,[(103.87,WH,1)])

