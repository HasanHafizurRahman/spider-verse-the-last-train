// Miles and his uncle. Sculpted profile sections and expression-driven eyelids, lips and brows.
enum FamilyMat{DERMIS=41,LIP,LOWER,MOUTH,TONGUE,TEETH,LASH,SCLERA,IRIS,PUPIL,GLINT2,HAIR,SHINE,REDCURL,NOSTRIL,AURICLE,BEAD,DROP,SHADOW,PHONES,PHONES2,CRIMSON,BROW,STUD,LINER2,STREAK,JACKET,PLUM,ZIPPER,COIL,FADE,BEARD,COLLAR,SUNSET,SUIT,TRIM};
int uncle;
float youth,shape,quiver;
float archB,breath,lean,humor,lookY;
float eyeOpen,gaze,smile,mouth,tears,loss,cool,hear,angle,stageLight;
V skinLight(int mat,float u,float v,V n,float ao,float edge,int x,int y){
 float a=(u-.5f)*TA,sy=v*(301+mouth*8)-180;
 float rim=1-n.z,up=-n.y;
 float key=sat(-.83f*n.x*hflip+.42f*up+.55f*n.z+.043f*sinf(tim*2.2f));
 float lamp=sat(-.88f*n.x*hflip-.54f*n.y-.09f*n.z);
 float scatter=sat(.48f*up-.7f*n.x*hflip+.37f);
 float dusk=.4f+.6f*cool;
 V dark=mix(V{55,10,42},V{26,13,53},dusk),red=mix(V{165,53,36},V{112,37,73},cool);
 V rimcol=mix(V{255,190,71},V{51,231,255},cool),back=mix(V{255,108,69},V{255,28,114},cool);
 V sun=mix(V{241,142,74},V{222,107,96},cool);
 if(uncle){red=red*.74f;sun=sun*.84f;} V c=mix(dark,red,ss((key+.18f)*1.32f));
 c=mix(c,sun,ss((key-.52f)*1.74f)*.91f);
 float fx=x*1280.f/w,fy=y*1280.f/w;
 float p=ss(3-26*(sq(f(.2f*fx+.09f*fy))+sq(f(.2f*fy-.09f*fx))));
 float q=ss((1-n.z-.6f)*3);
 V line=(n.x*hflip<0?rimcol:back);
 if(mat==DERMIS){
  float cheek=sq((abs(a)-.54f)*3.6f)+sq((sy-22)*.034f);
  float brow=sq((abs(a)-.49f)*2.4f)+sq((sy+15)*.054f);
  float shine=expf(-sq((sy-19)/4.f)-sq(a*11));
  c=mix(c,V{193,29,37},.176f*expf(-cheek));
  c=c*(1-.32f*expf(-brow)-.21f*ss((sy-73)*.041f));
  // Saturated screen shading, fine ink across cheek planes and broken terminators
  float paper=rnd((int)(u*980)*193+(int)(v*396));
  float band=ss((key-.47f)*33)*ss((.6f-key)*27);
  float scratch=ss((.11f-f((fx-1.54f*fy)*.152f))*16.f);
  c=c*(1-.15f*band*scratch-.093f*ss((.38f-key)*16)+.024f*paper);
  c=c+V{35,24,14}*ss((key-.82f)*15)+V{27,11,6}*ss((key-.59f)*35);
  c=c+back*(.14f*expf(-cheek*1.7f)*p)+rimcol*(.24f*ss((lamp-.52f)*8)*scratch);
  c=c+V{83,39,28}*(.66f*expf(-sq((sy-13)/4.f)-sq((abs(a)-.42f)*6.f))*ss(2*key));
  c=c+rimcol*(.71f*shine+.21f*ss((lamp-.8f)*21));
  if(!uncle&&sy>7&&sy<47&&abs(a)<.92f&&abs(a)>.16f){
    float g=abs(a)*22.7f,b=sy*.19f;int j=int(g)*771+int(b);
    float dist=sq(frac(g)-.5f-.24f*rnd(j))+sq(frac(b)-.5f-.33f*rnd(j+21));
    if(rnd(j*47)<-.12f) c=mix(c,V{74,12,51},sat((.073f-dist)*19)*.47f*expf(-cheek*.9f));
  }
 }else if(mat==LIP||mat==LOWER){
  c=mix(V{51,6,26},V{157,48,36},(.27f+.73f*key)*(mat==LIP?.68f:1.f));
  if(mat==LOWER)c=c+rimcol*(.16f*ss((up-.34f)*11.f));
 }else if(mat==TEETH)c=mix(V{233,154,133},V{255,255,217},key);
 else if(mat==MOUTH)c=V{44,6,26};
 else if(mat==TONGUE)c=V{212,38,69};
 else if(mat==BROW||mat==LASH||mat==PUPIL)return V{14,4,22};
 else if(mat==NOSTRIL)return V{74,13,41};
 else if(mat==SCLERA){
  float s=ss((v-.03f)*2.64f);
  c=mix(V{156,76,110},V{255,238,217},s);
 }else if(mat==IRIS){
  c=mix(V{57,9,27},V{246,128,36},ss((v-.34f)*2.15f));
  c=c*(1+.18f*sinf(atan2f(v-.5f,u-.5f)*38)) + V{40,27,19}*ss((v-.83f)*8);
 }else if(mat==GLINT2)return V{255,253,236};
 else if(mat==HAIR||mat==SHINE||mat==REDCURL){
  float shine=ss((lamp-.3f)*1.36f);
  float gloss=sq(sat(-.24f*up-.48f*n.x*hflip+n.z*.78f));
  c=mix(V{12,6,28},V{88,22,53},.51f*key+.33f*shine+.14f*gloss);
  c=c+mix(V{151,26,27},V{54,40,121},cool)*(.48f*sq(shine));
  c=c+back*(.14f*ss((up-.74f)*8));
  if(mat==REDCURL)c=c+back*.31f;
  if(mat==SHINE)c=c+back*.19f;
  c=c*(1-.36f*ao-.28f*edge);
  return c+line*(.55f*ss((rim-.69f)*4)*(1-ao));
 }else if(mat==COIL||mat==FADE||mat==BEARD){
  c=mix(V{8,4,22},V{52,17,42},key*.73f);
  if(mat==FADE)c=mix(c,red,.11f+.28f*ss(v*2-1));
  float d=rnd(int(fx*1.12f)+int(fy*1.12f)*3593);
  c=c+line*(mat==COIL?(.085f*lamp+.114f*q)*(.9f+.31f*d):.025f*lamp);
  if(mat==BEARD)c=c*(.74f+.21f*d);
  return c*(1-.31f*ao)+line*(ss((rim-.79f)*6)*.21f*(1-ao));
 }else if(mat==JACKET||mat==PLUM||mat==ZIPPER||mat==COLLAR||mat==TRIM||mat==SUIT||mat==SUNSET){
  c=mat==PLUM?V{119,41,146}:mat==ZIPPER?V{187,126,59}:mat==COLLAR?V{29,28,45}:mat==TRIM?V{226,4,42}:mat==SUNSET?V{255,155,47}:mat==SUIT?V{11,11,27}:V{43,36,65};
  if(mat==SUIT&&v>.37f)c=texture[3].get(u,sat(1.16f*(v-.37f)));
  float h=ss((lamp-.43f)*4.92f);
  c=c*(.28f+.65f*key+.15f*h)+line*((.23f*h+.084f*key)*(.68f+dusk*.5f));
  if(mat==JACKET)c=c+V{52,45,94}*ss((up-.63f)*7);
  if(mat==ZIPPER)c=c+sun*(.51f*p);
  float twill=ss((.22f-f(.25f*fx-.16f*fy))*12)*ss((.21f-f(.16f*fx+.25f*fy))*14);
  c=c*(.96f+.11f*twill)+line*(.045f*twill+.084f*ss((.008f-f(4*u+.024f*sinf(22*v)))*142)*ss((.37f-f(62*v))*20));
 }else if(mat==PHONES) c=V{13,16,46}*(.61f+key);
 else if(mat==PHONES2)c=V{38,36,68}*(.46f+key);
 else if(mat==CRIMSON)return V{255,9,78}+V{17,77,61}*ss(up);
 else if(mat==STUD){
  return mix(V{120,30,43},V{255,162,26},key)+V{207,174,112}*ss((lamp-.63f)*5);
 }else if(mat==LINER2)return V{38,245,255};
 else if(mat==AURICLE)c=c*.51f;
 else if(mat==DROP)return V{255,216,197}*.85f+rimcol*(.51f*ss(rim*2.3f));
 else if(mat==STREAK)return mix(V{176,34,87},rimcol,.52f);
 return c*(1.f-.52f*ao-.39f*edge)*(.988f+.081f*p)+line*(.62f*q*(1-ao)+.21f*ss((lamp-.81f)*5));
}
V world(V p){return hpos+p.rot(hr);}
V cheeks(float a,float y,float offset=0){
 float q=(y+31)/(y<-31?149.1f:152.1f+mouth*8);
 float r=sqrtf(max(.0008f,1-q*q));
 float b=ss((y-25)/108.f);
 float si=sinf(a),co=cosf(a),front=max(0.f,co);
 float x=r*(115+(uncle?24.f:-6.f)*b)*si;
 float z=r*(133-4*b)*co+77*b+3;
 if(front>0){
  float cheek=expf(-sq((abs(x)-54)*.025f)-sq((y-20+smile*5)*.033f));
  float eye=expf(-sq((abs(x)-48)*.029f)-sq((y+6)*.058f));
  float high=expf(-sq((y+36)*.058f)-sq((abs(x)-47)*.023f));
  float nose=(uncle?18:14)*expf(-sq(x*.073f)-sq((y-9)*.039f))+12*expf(-sq(x*.052f)-sq((y-22)*.094f));
  float lip=8*expf(-sq(x*.031f)-sq((y-59)*.034f));
  float nostril=9*expf(-sq((fabsf(x)-15)*.137f)-sq((y-26)*.131f));
  z+=front*(cheek*(6+smile*3)-eye*5+high*5+nose+lip+nostril);
 }
 return world({x*(1+youth*.032f)+si*offset,y-youth*max(0.f,y-20.f)*.204f+(uncle?17:0)*ss((y-66)*.0175f),z+co*offset-(uncle?3:12)*ss((y-67)/55.f)});
}
V at(float x,float y,float dz=0){
 float q=(y+31)/(y<-31?149.1f:152.1f+mouth*8);
 float r=sqrtf(max(.0008f,1-q*q))*(115+(uncle?24.f:-6.f)*ss((y-25)/108.f));
 float a=asinf(clamp(x/r,-.998f,.998f));
 return cheeks(a,y,dz);
}
void expression(int s){
 float wide=uncle?28:30+youth*2.4f,vert=uncle?.76f:.97f+youth*.17f;
 float eyeOpen=::eyeOpen*(1-.17f*smile+.14f*s*archB);
 float far=ss((hr.x*s-.72f)*2.58f);
 auto eye=[&](float u,float v,float layer){
  float r=2*u-1;
  float x=s*(48+wide*r);
  float arch=max(.0001f,1-r*r);
  float y=-4-r*3+arch*(5-4*smile)+vert*eyeOpen*powf(arch,.77f)*mix(-23.f,8.f,v);
  float z=2+(eyeOpen*6.9f)*arch*(.47f+v*(1-v)*2.4f);
  return at(x,y,z+layer-17*far);
 };
 // iris and pupil are printed onto the curved eye to track under the eyelids
 if(eyeOpen>.025f){
   patch(SCLERA,54,26,[&](float u,float v){return eye(u,v,0);},false);
   float center=.483f+s*(-.043f+gaze*.23f+.017f*tanhf(8.1f*sinf(tim*1.38f)));
   float rr=.254f+youth*.038f;
   auto iris=[&](float u,float v,float z){
    float r=(u-.5f)*2,xx=center+r*rr,yy=-7+lookY*12+(2*v-1)*sqrtf(max(.0f,1-r*r))*18;
    float a=2*xx-1, arch=max(.01f,1-a*a);
    float h=vert*eyeOpen*powf(arch,.77f);
    float ev=sat(((yy+4+a*3-arch*(5-4*smile))/h+23.f)/31.f);
    return eye(xx,ev,z);
   };
   patch(LASH,26,19,[&](float u,float v){return iris(u,v,.44f);},false);
   patch(IRIS,26,19,[&](float u,float v){return iris(.065f+u*.87f,.047f+v*.906f,1.01f);},false);
   patch(PUPIL,28,16,[&](float u,float v){return iris(.19f+.62f*u,.138f+v*.647f,1.46f);},false);
   if(eyeOpen>.40f&&far<.4f){
    ellipse(GLINT2,eye(center-s*.086f,.32f,2.31f),{3.55f,3.76f,3.8f},hr);
    ellipse(GLINT2,eye(center+s*.112f,.71f,2.04f),{1.36f,1.54f,1.19f},hr);
   }
 }
 strand(LASH,9,26,[&](float u){return eye(1-u,0,2.41f);},2.03f,.62f);
 strand(NOSTRIL,6,21,[&](float u){return eye(1-.93f*u,1,1.51f);},.89f,.19f);
 for(int j=0;j<1;j++)strand(LASH,7,8,[&](float u){return eye(.98f-.028f*j,0,2.18f)+V{(10.f-j)*s*u,-(5.4f+j)*u*u,6*u}.rot(hr);},1.85f,.13f);
 strand(BROW,10,19,[&](float v){
   float y=-33-9*sinf(v*2.8f)+11*v-18.f*loss*(1-v)+4*smile+6*uncle-10*s*archB*(1-v*.48f)-2.f*mouth;
   return at((17+66*v)*s,y,2.62f);
 },uncle?7.1f:5.5f,1.1f);
 // Broken upper eyelid crease and lower-lid fold
 strand(NOSTRIL,5,16,[&](float u){return eye(.16f+.72f*u,.0f,1.61f)-Y.rot(hr)*(6.1f+1.8f*sinf(u*PI));},.93f,.11f);
 strand(NOSTRIL,5,13,[&](float u){return at(s*(50+27*u),10+3*loss-7*u*u,1.45f);},.72f,.09f);
 if(uncle){
  for(int j=0;j<2;j++)strand(NOSTRIL,5,9,[&](float u){return at(s*(75+12*u),-3+6*j+(8*j-2)*u,1.19f);},.93f,.16f);
  strand(NOSTRIL,5,11,[&](float u){return at(s*(24+24*u),30+23*u*u-smile*5,1.8f);},.74f,.22f);
 }
 for(int i=0;i<4;i++)strand(BROW,5,7,[&](float u){return at((22+4*i-6*u)*s,-40-loss*6-5*u+smile*4,3.18f);},1.14f,.1f);
 strand(NOSTRIL,8,12,[&](float u){return at((8+10*u)*s,29-1.54f*sinf(PI*u),.53f);},1.42f,.16f);
 if(tears>.02f&&s==1){
  strand(DROP,8,18,[&](float u){return eye(.26f+.67f*u,1,2.64f);},1.44f,.37f);
  float y=5+tears*tears*69;
  V pt=at((63-18*tears)*s,y,3.96f);
  ellipse(DROP,pt,{4,6,3},hr);
  ellipse(GLINT2,pt+V{0,-2,2.27f},{1.98f,1.32f,2.f});
  strand(STREAK,7,14,[&](float t){return at((63-18*tears*t)*s,5+(y-5)*t,2.77f);},.39f,.92f);
 }
}
void lips(){
 float wide=31+uncle*6+smile*9-mouth*3-9*shape-youth*4;
 auto pos=[&](float u,int l,float grow){
  float r=u*2-1;
  float p=1-r*r;
  float y=56-smile*14*r*r+loss*6*r*r+humor*4*r+loss*1.04f*cosf(24*tim)*r;
  float s=powf(max(0.f,p),.68f);
  float lo=(.46f+mouth*(21+5*shape)+quiver*(1.35f*sinf(tim*31)+1.45f))*s,hi=mouth*8*s;
  float list[]={-hi-5.1f*s-2.13f*expf(-sq((abs(r)-.21f)*7)), -hi,-hi+min(5.f*s,lo*.6f),lo*.69f,lo,lo+7.2f*s};
  return at(r*wide,y+list[l]+(l>3?1.7f*quiver*sinf(tim*33+r)*s:0),1+grow*s+shape*6*s);
 };
 for(int j=0;j<5;j++){
  int m=j==0?LIP:j==1&&mouth>.14?TEETH:j==3&&mouth>.33?TONGUE:j==4?LOWER:MOUTH;
  patch(m,43,10,[&](float u,float v){float v1=1.12f;
    float g=j==0||j==4?3.f:2.f;
    return mix(pos(u,j,g),pos(u,j+1,g),v)+Z.rot(hr)*((j==0||j==4?3.5f:1.2f)*sinf(v*PI)*sinf(u*PI));
  },false);
 }
 strand(GLINT2,5,11,[&](float u){float t=.38f+.17f*u;return mix(pos(t,4,6),pos(t,5,6),.67f)+Z.rot(hr)*3;},.67f,.13f);
}
void cutHair(){
 if(uncle){
  // angular beard, close above the lip
  patch(BEARD,81,11,[&](float u,float v){
   float a=3.f*(u-.5f);
   float y=88-48*sq(a)-7*cosf(a*9);
   return cheeks(a,mix(y,119.7f+mouth*8,v),3.5f+5*sinf(PI*v));},false);
  for(float s:{-1.f,1.f}){
   strand(BEARD,10,21,[&](float t){return at(s*(2+46*t),43+15*t*t-2*sinf(t*PI),2.6f);},6.3f,1.6f);
   strand(BEARD,10,15,[&](float t){return at(s*(45-6*t),55+31*t,3.6f);},5.f,7.f);
   strand(BEARD,9,10,[&](float t){return at(s*(58+22*t),20+4*sinf(3*t),1.24f);},.64f,.01f);
   strand(NOSTRIL,6,9,[&](float t){return at(s*(38+19*t),15+1.8f*sinf(t*3),.81f);},.84f,.11f);
   for(int j=0;j<11;j++)strand(SHINE,4,5,[&](float t){
    float a=(1.03f+j*.027f)*s;
    return cheeks(a,53-2*j+10*t,4.4f);},.78f,.14f);
  }
  return;
 }
 patch(FADE,67,18,[&](float u,float v){
  float a=(u-.5f)*TA;
  float y=-92+39*ss((abs(a)-.59f)*4)+59*ss((abs(a)-1.08f)*3)+74*ss((abs(a)-1.45f)*1.45f);
  return cheeks(a,mix(-174.f,y,v),3);
 });
 auto fro=[&](float a,float t,float grow){
  float r=powf(max(.00001f,sinf(t)),.53f),z=cosf(t);
  float j=1+.031f*sinf(a*7+t*5)+.024f*cosf(a*16-t*9)+.011f*sinf(22*t+a*19);
  return V{((124-13*youth)*j+grow)*r*sinf(a),-134-((64-14*youth)*j+grow)*z+(16-9*youth)*sinf(a)*cosf(t)+5*sinf(a*3),-4+((146-12*youth)*j+grow)*r*cosf(a)};
 };
 patch(COIL,66,28,[&](float u,float v){return world(fro(u*TA,PI*v,0));});
 for(int i=0;i<366;i++){
  float a=i*2.39996f,b=acosf(rnd(91*i+2)*.998f);
  V q=fro(a,b,1.8f);q.x+=lean*(1.72f+1.31f*cosf(i*11))+1.51f*sinf(4.21f*tim+a*2.f);q.y+=1.24f*sinf(3.f*tim+b);float r=(8.6f+4.53f*rnd(i*137))*(1-.29f*youth);
  ellipse(COIL,world(q),{r,r*.96f,r},hr,8,6);
  if(i%3==1){
   strand(i%7==0?SHINE:HAIR,5,15,[&](float u){float t=u*7.61f;return world(q+V{r*sinf(t),r*cosf(t),r*.78f}.ry(a));},1.17f,.22f);
  }
 }
 for(float s:{-1.f,1.f})for(int i=0;i<2;i++)
  strand(DERMIS,6,14,[&](float u){return cheeks((1.28f+.86f*u)*s,-36+9*i+16*u,4.3f);},1.51f,.32f);
}
void soundset(){
 for(float s:{-1.f,1.f}){
  ellipse(DERMIS,world({114*s,3,7}),{19,34,18},hr+V{0,.16,-s*.31f});
  ellipse(AURICLE,world({127*s,0,8}),{7,23,12},hr);
  strand(DERMIS,9,11,[&](float u){return world({130*s,6-15*sinf(PI*u),16-18*u});},4.57f,1.f);
  if(!uncle)continue;
  ellipse(STUD,world({129*s,26,19}),{5,5,5},hr);ellipse(GLINT2,world({131*s,24,22}),{2,2,2});
 }
 if(!uncle)return;
 // headphone yokes settle over his jacket as he turns
 float b=hear;
 for(float s:{-1.f,1.f}){
  V c=mix(world({s*135,2,6}),V{108*s,158+breath+3*sinf(tim*3.2f+s),72}.ry(angle),b);
  V rot=mix(hr,V{angle-.32f*s,.38,.06f*s},b);
  for(int i=0;i<6;i++){
   V q=c+(X*((float[]){-13,-3,7,12,15,19}[i]*s)).rot(rot);
   float r=(float[]){52,48,46,42,39,23}[i];
   ellipse((int[]){PHONES,PLUM,COLLAR,STUD,PHONES2,BEARD}[i],q,{i==0?20.f:i==1?14.f:7.f,r*1.15f,r},rot,24,14);
  }
  for(int j=0;j<5;j++){
   V q=c+V{28*s,0.f,4.f*j-8}.rot(rot);
   V t=Y.rot(rot)*(14-4*abs(j-2));
   line3(STUD,q-t,q+t,1.26);
  }
  if(s>0)strand(PHONES,7,24,[&](float v){
    return bez(c, V{161,256,169}.ry(angle), V{27,428,181}.ry(angle),v)+V{12*sinf(7*v+tim*2),0,5}*v;
  },2.43,1.71);
 }
 for(int j=0;j<2;j++)strand(j?STUD:PHONES,10,44,[&](float t){
   float a=t*PI;
   return mix(world({(140.f+j*10)*cosf(a),-(195.f+j*9)*sinf(a),6.f+9*j}),
    V{111*cosf(a),157-79*sinf(a),68-179*sinf(a)}.ry(angle),b);
  },j?2:11,j?2:11);
}
void clothes(){
 bool young=youth>.5f;
 V rx=X.ry(angle),nz=Z.ry(angle);
 float b=breath+3*sinf(2.2f*tim),sc=uncle?1.18f:.93f-youth*.15f;
 vector<Ring> R;
 auto row=[&](float y,float x,float r,float z){R.push_back({Y*(y+b)+nz*z,sc*x,r,rx});};
 row(10,55,50,-21);row(96,58,52,-22);row(130,72,61,-22);row(156,143,91,-29);
 row(174,209,110,-31);row(224,217,120,-22);row(273,203,125,-15);row(330,183,119,-10);row(413,185,117,-6);row(542,173,101,-1);
 loft(uncle?JACKET:young?SUNSET:SUIT,R,58,3,.012);
 for(float s:{-1.f,1.f}){
  V q=rx*(s*196*sc);
  if(stageLight>0){
   float f=stageLight;
   float v=s*cosf(f),k=s*sinf(f);
   V a=q+Y*218,el=a+Y*(186-83*v*v)+nz*(-198*v-63)+rx*(s*18);
   V wr=el+nz*(165-59*v*v)-Y*(61+169*v);
   loft(JACKET,{{a-Y*45,28,35,rx},{a,78,87,rx},{mix(a,el,.51f),71,72,rx},{el,66,71,rx},{mix(el,wr,.28f),66,62,rx},{wr,47,43,rx}},24,3,.032f);
   ellipse(PLUM,wr,{52,50,49});ellipse(DERMIS,wr+(wr-el).norm()*61,{53,52,64});
   V hip=rx*(s*94)+Y*535;
   V knee=hip+Y*(221-104*abs(v)) +nz*(239*v+36);
   V ankle=knee+Y*(188+55*v-103*k)+nz*(-122+154*v-106*k);
   loft(COLLAR,{{hip-Y*55,88,94,rx},{hip,108,115,rx},{mix(hip,knee,.28f),99,96,rx},{knee,70,78,rx},{mix(knee,ankle,.34f),69,64,rx},{ankle,44,45,rx}},25,4,.019f);
   ellipse(PLUM,ankle+nz*44+Y*25,{65,62,132},{0,angle,0});
   ellipse(ZIPPER,ankle+nz*55+Y*69,{66,18,141},{0,angle,0});
  }else
  loft(uncle?JACKET:young?SUNSET:SUIT,{{q+Y*(169+b)-nz*8,23,24,rx},{q+Y*(223+b),72*sc,84,rx},{q+Y*(291+b)+rx*(18*s),69*sc,83,rx},{q+Y*(391+b)+rx*(26*s),66*sc,79,rx},{q+Y*655+rx*(19*s),46,59,rx}},29,4,uncle?.043f:.008f);
  if(!uncle){
   if(!young)strand(TRIM,12,20,[&](float u){return bez(V{30*s,139+b,37},V{130*s,177+b,131},V{214*s,274+b,85},u).ry(angle);},12,3);
  }else{
   patch(PLUM,19,27,[&](float u,float v){
    float a=s*(.46f+u*1.76f);
    return V{(103+70*v)*sinf(a),54+v*126+43*cosf(a)+b,(124+54*v)*cosf(a)-42}.ry(angle);
   },false);
   strand(COLLAR,12,29,[&](float u){return V{99*sinf(s*(.46f+u*1.76f)),51+43*cosf(.46f+u*1.76f)+b,126*cosf(.46f+u*1.76f)-41}.ry(angle);},11,11);
   for(int j=0;j<2;j++){
    strand(j?ZIPPER:COLLAR,10,25,[&](float t){
     return V{s*(57+51*t+sin(t*5)*28+j*8),104+t*349+b,77+sin(PI*t)*26+9*j}.ry(angle);},j?3.4f:22.f,j?3:16);
   }
   if(stageLight<=0)for(int j=0;j<4;j++)line3(j==1?STUD:PLUM,V{240*s,264+j*12.f,40}.ry(angle),V{298*s,235+j*12.f,62}.ry(angle),3);
  }
 }
 if(uncle){
  for(int j=0;j<21;j++){
   float f=j*.05f;
   V point=V{-91+182*f,158+146*sinf(f*PI)+b,67+63*sinf(PI*f)}.ry(angle);
   ellipse(STUD,point,{2.84f,2.91f,2.91f},hr,7,5);
  }
 }
 if(uncle)strand(STUD,8,39,[&](float t){return V{-91+t*182,158.f+146*sin(t*PI)+b,61.f+63*sin(t*PI)}.ry(angle);},1.86f,2.3f);
}
void family(float*p){
 youth=p[36];shape=p[37];quiver=p[38];
 uncle=p[20];eyeOpen=p[21];gaze=p[22];smile=p[23];mouth=p[24];loss=p[25];tears=p[26];cool=p[27];hear=p[28];angle=p[29];stageLight=p[30];archB=p[31];breath=p[32];lean=p[33];humor=p[34];lookY=p[35];
 patch(DERMIS,111,84,[](float u,float v){return cheeks((u-.5f)*TA,v*(301+mouth*8)-180);});
 for(int s:{-1,1})expression(s);
 lips();cutHair();clothes();soundset();
}
