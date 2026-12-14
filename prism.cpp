// Prism — small CPU rasterizer for a masked cast. Centimetres x 3.5, Y down, Z toward lens.
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <array>
using namespace std;
constexpr float PI=3.14159265f, TA=PI*2;
float sat(float x){return max(0.f,min(1.f,x));}
float sq(float x){return x*x;}
float ss(float x){x=sat(x);return sq(x)*(3-2*x);}
float frac(float x){return x-floorf(x);}
float f(float x){return fabsf(frac(x)-.5f);}
float rnd(int x){uint32_t i=x;i^=i>>15;i*=0x735a2d97u;i^=i>>16;i*=0x936ab773u;i^=i>>16;return (int)i*4.656613e-10f;}
struct V{
 float x=0,y=0,z=0;
 V operator+(V a)const{return {x+a.x,y+a.y,z+a.z};}
 V operator-(V a)const{return {x-a.x,y-a.y,z-a.z};}
 V operator*(float a)const{return {x*a,y*a,z*a};}
 V operator*(V a)const{return {x*a.x,y*a.y,z*a.z};}
 float dot(V a)const{return x*a.x+y*a.y+z*a.z;}
 V cross(V a)const{return {y*a.z-z*a.y,z*a.x-x*a.z,x*a.y-y*a.x};}
 float len()const{return sqrtf(dot(*this));}
 V norm()const{return *this*(1.f/max(len(),.00001f));}
 V reject(V a)const{return *this-a*dot(a);}
 V ry(float t)const{return {x*cosf(t)+z*sinf(t),y,z*cosf(t)-x*sinf(t)};}
 V rx(float t)const{return {x,y*cosf(t)+z*sinf(t),z*cosf(t)-y*sinf(t)};}
 V rz(float t)const{return {x*cosf(t)-y*sinf(t),y*cosf(t)+x*sinf(t),z};}
 V rot(V a)const{return rx(a.y).ry(a.x).rz(a.z);}
};
const V X{1,0,0},Y{0,1,0},Z{0,0,1};
template<class T>T mix(T a,T b,float u){return a+(b-a)*u;}
template<class T>T bez(T a,T b,T c,float u){return mix(mix(a,b,u),mix(b,c,u),u);}
struct Tex{
 unsigned char*data;int w,h;
 V get(float u,float v)const{
   int x=int(sat(u)*(w-1)+.5f);int y=int(sat(v)*(h-1)+.5f);
   auto p=data+(y*w+x)*4;return {(float)p[2],(float)p[1],(float)p[0]};
 }
}texture[16];
extern "C" void bindtex(int k,unsigned char*p,int w,int h){texture[k]={p,w,h};}
enum Mat{ FACE=1,CHEST,CLOTH,INK,SCARLET,WHITE,TURQ,METAL,GLASS,EDGE,FLAME,HOOD,LINER,GOLD,LOCK,SKIN,SOLES,SHOE,RESERVED,SOCK,RIBBON,GLINT,WAIST,SOLE2,FOOT,CHERRY,FOAM,ZIP,JADE };
struct Px{float z,u,v;V n;int m;};
struct Node{V p,n;float u,v,q;};
vector<Px> buf;
int w,h,k;int xmin,ymin,xmax,ymax,lod;
float tim,ox,oy,zoom,roll,hflip,fl,ex,heat,lit,aura,fg;
V spin;
V cam(V p){p=p.rot(spin);p.x*=hflip;return p.rz(roll);}
V proj(V p){float a=zoom*fl/max(35.f,(fl-p.z));return {ox+p.x*a,oy+p.y*a,p.z};}
inline void tri(const Node&a,const Node&b,const Node&c,int mat){
 float l=min({a.p.x,b.p.x,c.p.x}),r=max({a.p.x,b.p.x,c.p.x}),t=min({a.p.y,b.p.y,c.p.y}),bt=max({a.p.y,b.p.y,c.p.y});
 if(r<0||bt<0||l>=w||t>=h||min({a.q,b.q,c.q})<0)return;
 int x0=max(0,int(ceilf(l))),x1=min(w-1,int(r)),y0=max(0,int(ceilf(t))),y1=min(h-1,int(bt));
 if(x0>x1||y0>y1)return;
 V d=b.p-a.p,e=c.p-a.p;
 float det=d.x*e.y-d.y*e.x;
 if(fabsf(det)<.00001f)return;
 float inv=1.f/det,ux=e.y*inv,uy=-e.x*inv,vx=-d.y*inv,vy=d.x*inv;
 xmin=min(xmin,x0);xmax=max(xmax,x1);ymin=min(ymin,y0);ymax=max(ymax,y1);
 for(int y=y0;y<=y1;y++){
   float u=ux*(x0-a.p.x)+uy*(y-a.p.y),v=vx*(x0-a.p.x)+vy*(y-a.p.y);
   Px*ptr=buf.data()+y*w+x0;
   for(int x=x0;x<=x1;x++,ptr++,u+=ux,v+=vx){
     if(u<-.0001f||v<-.0001f||u+v>1.0001f)continue;
     float B=u*b.q,D=v*c.q,A=(1-u-v)*a.q,sc=1.f/(A+B+D);
     float z=(a.p.z*A+b.p.z*B+c.p.z*D)*sc;
     if(mat>=100 && ptr->m==CHEST && fabsf(z-ptr->z)<16 && (A*a.v+B*b.v+D*c.v)*sc<.328f){
       V m=(a.n*A+b.n*B+c.n*D)*sc, old=ptr->n;
       if(m.z<0)m=m*-1.f;
       if(old.z<0)old=old*-1.f;
       V norm=mix(old,m,ss(.5f+(z-ptr->z)/32.f)).norm();
       float ed=max(z,ptr->z)+4.f*sq(1-fabsf(z-ptr->z)/16);
       if(z>ptr->z)*ptr={ed,(A*a.u+B*b.u+D*c.u)*sc,(A*a.v+B*b.v+D*c.v)*sc,norm,mat};
       else {ptr->z=ed;ptr->n=norm;}
       continue;
     }
     if(ptr->m && z<ptr->z)continue;
     *ptr={z,(A*a.u+B*b.u+D*c.u)*sc,(A*a.v+B*b.v+D*c.v)*sc,(a.n*A+b.n*B+c.n*D)*sc,mat};
   }
 }
}
vector<Node>grid;
template<class F>void patch(int mat,int U,int D,F fn,bool wrap=true,bool reverse=false){
 int W=U+1;grid.resize(W*(D+1));
 for(int j=0;j<=D;j++)for(int i=0;i<=U;i++){
   float u=(float)i/U,v=(float)j/D;
   V q=cam(fn(u,v));
   grid[j*W+i]={q,{},u,v,1.f/(fl-q.z)};
 }
 for(int j=0;j<=D;j++)for(int i=0;i<=U;i++){
   int a=j*W+i;
   V x=grid[a+(i==U?wrap?1-U:0:1)].p-grid[a-(i==0?wrap?1-U:0:1)].p;
   V y=grid[a+(j==D?0:W)].p-grid[a-(j==0?0:W)].p;
   V n=x.cross(y).norm();
   grid[a].n=reverse?n*(-1.f):n;
 }
 for(auto&l:grid)l.p=proj(l.p);
 for(int j=0;j<D;j++)for(int i=0;i<U;i++){
   int a=j*W+i;auto&p=grid[a];auto&q=grid[a+1];auto&r=grid[a+W];auto&s=grid[a+W+1];tri(p,q,r,mat);tri(s,r,q,mat);
 }
}
struct Ring{V o;float rx,rz;V right=X;};
void loft(int mat,const vector<Ring>&L,int U=16,int sub=2,float wrinkle=0){
 int s=L.size()-1,B=s*sub;
 vector<array<V,3>>frame;frame.reserve(B+1);
 auto spline=[](auto a,auto b,auto c,auto d,float r){return mix(bez(b,b+(c-a)*.25f,mix(b,c,.5f),r),bez(mix(b,c,.5f),c+(b-d)*.25f,c,r),r);};
 V last{};
 for(int j=0;j<=B;j++){
   int i=min(s-1,j/sub);float v=float(j)/sub-i;
   auto a=L[max(0,i-1)],b=L[i],c=L[i+1],d=L[min(i+2,s)];
   V o=spline(a.o,b.o,c.o,d.o,v);
   V axis=mix((c.o-a.o).norm(),(d.o-b.o).norm(),v).norm();
   V x=mix(b.right,c.right,v).reject(axis).norm();
   if(x.len()<.5f)x=(fabsf(axis.y)>.93?Z:Y).cross(axis).norm();
   if(x.dot(last)<0)x=x*-1.f;
   last=x;V z=x.cross(axis).norm();
   frame.push_back({o,x*spline(a.rx,b.rx,c.rx,d.rx,v),z*spline(a.rz,b.rz,c.rz,d.rz,v)});
 }
 patch(mat,U,B,[&](float u,float v){
  auto &a=frame[(int)(v*B+.5f)];float t=(u-.5f)*TA;
  float r=1.f+wrinkle*(sinf(t*5+v*7)+.49f*sinf(t*11-v*29)+.38f*sinf(t*17+v*38));
  return a[0]+(a[1]*sinf(t)+a[2]*cosf(t))*r;
 });
}
void line3(int mat,V a,V b,float r,float q=-1,int U=8){
 V p=(b-a).norm(),x=(fabsf(p.x)>.87f?Z:X).reject(p).norm();
 if(q<0)q=r;
 loft(mat,{{a-p*r*.62f,.1f,.1f,x},{a,r,r,x},{b,q,q,x},{b+p*q*.62f,.1f,.1f,x}},U,1);
}
template<class F>void strand(int mat,int U,int D,F pos,float r,float q){
 vector<Ring>L;V x=Z;
 for(int i=0;i<=D;i++){
  float t=float(i)/D;V p=pos(t);
  V ax=(pos(min(t+.02f,1.f))-pos(max(t-.02f,0.f))).norm();x=x.reject(ax).norm();if(x.len()<.9f)x=X.reject(ax).norm();
  float d=mix(r,q,t*t);L.push_back({p,d,d,x});
 }
 loft(mat,L,U,1);
}
void ellipse(int mat,V p,V dim,V r={},int u=16,int v=10){
 patch(mat,u,v,[&](float a,float b){a=(a-.5f)*TA;b=(b-.5f)*3.136f;V q{sinf(a)*cosf(b),sinf(b),cosf(a)*cosf(b)};return p+(q*dim).rot(r);});
}
V hpos,hr;float lid;
V local(V a){return hpos+a.rot(hr);}
V maskpt(float a,float q,float extra=0){
 float y=q*60;
 // temple, hollow beneath cheekbone, jaw and chin
 float w=sqrtf(max(.00004f,1.f-q*q));
 float lo=ss((q-.02f)*1.13f);
 float r=44.84f*w*(1-.26f*lo+.049f*ss(-q*4));
 float z=52.f*w*(1-.16f*lo);
 float co=cosf(a),si=sinf(a);
 float bridge=expf(-sq(si*5.4f)-sq((q-.246f)*4.6f))*max(0.f,co);
 float brow=expf(-sq((fabsf(a)-.51f)*2.3f)-sq((q+.19f)*6.7f));
 return local(V{si*(r+extra),y,co*(z+extra)+25*lo-5.f+bridge*5.8f+brow*1.1f});
}
void face(){
 int M=lod>1?100:64;
 patch(FACE,M,M/2,[&](float u,float v){return maskpt((u-.5f)*TA,sinf((v-.5f)*3.137f));});
 for(int side:{-1,1}){
  float g=(k==1?.71f:k==2?.88f:1.f);
  auto eye=[&](float u,float v,float grow,float dz){
   // custom curved, tapered goggle shells. Crown pinches on the outer corner.
   float t=u*PI, wave=powf(max(.0001f,sinf(t)),.79f);
   float s=ss(u)*.82f+u*.18f;
   float ang=.074f+1.06f*s+(k==2?.08f:0.f);
   float top=.151f-.552f*s-.228f*wave;
   float btm=.151f-.552f*s+wave*(.572f+.157f*s);
   if(k==2){top=.26f-.74f*s-.15f*wave;btm=.26f-.74f*s+wave*(.75f+.19f*s);}
   if(k==1){ang=.17f+.93f*s;top+=.11f*wave;btm-=.08f*wave;}
   float y=mix(top,btm,v),base=.167f-.53f*s;
   y=base+(y-base)*g*lid*(1+.134f*side*(1-lid)+.03f*side*sinf(tim*4.5f));
   ang=.589f+(ang-.589f)*grow;
   y=(y-.08f)*grow+.08f;
   return maskpt(side*ang,y,dz+2.f*wave*sinf(PI*v));
  };
  for(int i=0;i<3;i++)patch(i==2?(tim<1.30f && k==0 && texture[10].data?(side>0?32:31):GLASS):i==1?EDGE:INK,lod>1?44:25,lod>1?17:8,[&](float u,float v){
   return eye(u,v,(i==0?1.106f:i==1?1.054f:k==1?.94f:.9f),1.4f+i*1.2f);
  },false);
 }
 if(k==1){
  // Double-sided fabric with a forward peak and a scalloped mouth.
  auto hood=[&](float u,float v,float bias){
   float t=(u-.5f)*TA;float si=sinf(t),co=cosf(t);
   float front=1-v, arch=sq(front)*front;
   float x=(64+9*v)*si,y=-75*co+6+arch*(14*co*co+6*si);
   float z=61+arch*(co*17+8)-133*v;
   float r=1.f-.2f*v-.786f*ss((v-.6f)*2.52f);
   return local({x*r*(1-.51f*ss(-co*1.35f))+si*bias,y*r+v*8-co*bias-23*arch*ss(-co*1.18f),z-27*arch*ss(-co)+1.7f*arch*sinf(4*t)});
  };
  for(int i=0;i<2;i++)patch(i?HOOD:LINER,68,22,[&](float u,float v){return hood(u,v,i*3.5f);});
  strand(WHITE,9,72,[&](float t){return hood(t,0,2);},2,2);
 }
 if(k==2){
  ellipse(INK,local({0,-36,-9}),{56,40,55},hr,28,15);
  for(int i=0;i<54;i++){
   float a=i*2.4f;float s=sinf(a),c=cosf(a);
   float e=cosf(i*9.2f),j=sin(i*17.3f),sw=6*sin(tim*6.5f+i*3);
   strand(LOCK,10,14,[&](float v){
     float q=v*PI,r=(46+e*8)*sinf(q*.76f);
     float x=s*r+v*9+sinf(q*2+j*3)*9+e*(15+sw)*v*v+sin(10*v+j)*5;
     float y=-56+v*(c>.46f?36.f:92.f)-33*sinf(q*1.25f)+j*12+11*e+sw*v;
     float z=4+c*r*1.34f+sinf(q*2+e)*4;
     if(c>.25f)y-=ss((c-.25f)*6)*27*v*v;
     return local({x,y,z});
   },(i>29?2.f:12.f)+1.9f*e,.13f);
  }
 }
}

#include "family.h"
inline V tone(int mat,float u,float v,V n,float a,float b,int x,int y,float depth,float ao,float edge){
 if(mat>=41&&mat<80)return skinLight(mat,u,v,n,ao,edge,x,y);
 float facing=n.z,side=n.x,up=-n.y;
 float crosslight=cosf(lit),sweep=sinf(lit);
 float key=sat(-.61f*side*crosslight+.41f*up+.39f*facing+.33f*sweep);
 float dark=.37f+.36f*key+.24f*ss((key-.27f)*22)+.13f*ss((key-.73f)*12);
 float rim=sat(1.f-facing);
 float gl=ss(1.f-4.2f*facing)*.62f+.32f*sq(rim);
 float violet=ss(side*.9f+up*.42f+.22f);
 V blue=mix(V{10,209,255},V{254,63,33},heat);
 V rose=mix(V{255,18,113},V{255,213,71},heat);
 V hot=mix(blue,rose,violet);
 V base={14,14,36};
 float spec=.5f;
 float tx=(float)x*(1280.f/w),ty=(float)y*(1280.f/w);
 float val=0;
 int limb=mat/100;mat%=100;
 #include "wet.inc"
 switch(mat){
  case FACE:base=texture[k].get(u,v);
    if(k==1)dark=.53f+.49f*key;
    if(k==2)dark=.48f+.59f*key;
    break;
  case CHEST:base=texture[k+3].get(u,v);
    if(k==0){
      if(base.x>112.f)dark=.73f+.37f*key;
      if(v<.22f && abs(u-.5f)>.125f && abs(u-.5f)<.374f)
       base=mix(base,V{211,5,40},ss((.22f-v)*18));
    }
    break;
  case CLOTH:base=k==2?V{22,55,116}:V{16,20,45};break;
  case FOOT:case SOCK:base=V{7,13,33};break;
  case WAIST:base=V{26,103,158};break;
  case FLAME:base=k==3?V{125,88,183}:V{255,41,18};break;
  case SCARLET:base={242,5,39};break;
  case CHERRY:base={123,9,45};break;
  case HOOD:case WHITE:base={255,244,255};break;
  case SOLES:base={222,208,217};break;
  case FOAM:base={255,235,199};dark=.55f+.42f*key;break;
  case GLINT:base={255,255,221};dark=1.15f;break;
  case METAL:base={95,100,126};spec=2;break;
  case ZIP:base={35,43,73};break;
  case JADE:case TURQ:base={42,226,231};break;
  case LINER:base=(min(f(u*21),f(v*14+.36f*cosf(u*TA*21)))<.034f)?V{15,213,225}:V{209,6,86};dark*=.74f;break;
  case GOLD:base=k==3?V{57,40,86}:V{255,162,30};spec=2;break;
  case EDGE:base=k==1?V{137,12,66}:k==2?V{14,52,99}:V{255,1,44};dark=.71f+.49f*key;break;
  case LOCK:base=V{19,9,36};spec=.42f;break;
  case SHOE:base=k==0?V{231,25,32}:k==1?V{31,181,185}:V{5,38,81};break;
  case SKIN:base={161,76,42};break;
  case RIBBON:base={28,93,138};break;
  case SOLE2:base=(f(v*19)<.068f||f(u*11+v*8)<.045f)?V{26,11,37}:V{187,12,28};break;
  case GLASS:{
    float q=ss(.16f+side*.41f+up*.94f+.42f*sweep);
    float uw=frac(side*2.21f+u*.55f+lit*.24f);
    int j=int(uw*18);float skyline=.97f-.16f*(.5f+.5f*rnd(j*1751))+.04f*sinf(7*uw);
    float ref=.67f+.58f*n.y+.09f*sweep;
    float pane=ss((ref-skyline)*110)*(.43f+.2f*ss(17*(f(uw*58)-.27f))*ss(27*(f(ref*63)-.27f)));
    float shine=ss(1-abs(ref-.51f)*10)*.31f+ss(1-abs(ref-.62f)*46)*.17f;
    V light=mix(V{253,189,255},V{112,219,255},ss(.48f+side+.14f*sweep));
    light=mix(light,V{255,213,91},heat*.91f);
    base=mix(V{255,253,255},light,sat(.09f*q+.14f+pane+.43f*sq(abs(v-.57f)*2)+.36f*(1-facing)-shine));
    // recess the lens within two strokes of reflected light
    float glint=ss(1-abs(u+.48f*v-.41f-.21f*sweep)*61);
    base=base+V{61,35,39}*glint-V{20,32,23}*ss((.19f-v)*8);
    float fringe=sat((abs(v-.5f)-.413f)*16);
    return mix(base,mix(hot,base,.41f),fringe*.8f)+V{24,24,33}*shine;
  }
  default:base={7,6,21};
 }
 if(limb){
  float path=f(u*2.0f+.045f*sinf(v*17));
  float band=ss(.25f+19.f*(.166f-v+.032f*cosf(u*TA)));
  if(k==0 && limb!=2){base=mix(base,V{218,5,39},band);dark+=.12f*band;}
  if(mat==CLOTH||k==2){
    float seam=ss((.012f-path)*115.f);
    base=base*(1.f-.6f*seam)+V{44,93,139}*ss((.007f-abs(path-.019f))*178);
    if(k==0&&limb!=2&&v>.72f)base=mix(base,V{201,6,41},ss((v-.7f)*9)*ss((.08f-path)*70));
    float h=abs(v-.5f);
    base=base*(1-.3f*ss((.06f-h)*21)*ss((f(v*33+u)-.31f)*23));
  }
 }
 float hl=sat(-.55f*side*crosslight+.57f*up+.53f*facing+.21f*sweep);
 float refl=sq(sq(hl))*(.34f+.59f*ss((hl-.84f)*12))*spec;
 float fill=sat(.33f-.59f*side+.22f*up);
 if(k==1&&(mat==WHITE||mat==HOOD||(mat==CHEST&&base.x>150)))dark=.47f+.63f*key;
 float dot=f(.114f*tx+.203f*ty),dot2=f(.203f*tx-.114f*ty);
 float d=ss(2.6f-23.f*(dot*dot+dot2*dot2));
 float work=sat((key+.05f)*2.1f)*sat(1.5f-key*1.73f);
 float cloth=1.f+.07f*work*(d*2-1);
 if(mat==FACE&&zoom>2.2f){
   float su=f((u*211+v*81)),sv=f(v*148-u*44);
   cloth+=.14f*ss((zoom-2.f)/3.f)*(.51f-ss((su+sv-.52f)*19));
 }
 float spec2=sq(sat(-side*.91f+up*.38f-.087f*facing));
 float spec3=sq(sat(side*.87f+up*.43f-.24f*facing));
 V light=mix(V{44,104,210},V{255,87,35},heat);
 V shade=V{16,11,47}*(.18f+.37f*(1-key));
 V c=(base*dark+shade+light*(refl*.85f+.078f*fill)
      +blue*(.52f*spec2)+rose*(.66f*spec3))*cloth;
 c=c*(1-.76f*ao)*(1-.52f*edge);
 c=c+hot*(gl*(1-ao)*(1.25f+.21f*d)) + (n.x>0?rose:blue)*(.093f*sq(1-facing));
 float edgeRim=ss((.39f-facing)*12.f)*(.64f+.36f*d);
 c=c+mix(blue,rose,ss(n.x*2+.5f))*(edgeRim*.67f*(1-ao));
 if(mat==FACE&&k==0)c=c*(.79f+.17f*key);
 if(mat==FACE||mat==CHEST||limb||mat==HOOD){
   float seam=f((u+.009f*sinf(7*v))*(limb?2.f:4.f));
   float stitch=ss((.014f-abs(seam-.018f))*111)*ss((.34f-f(v*66))*14);
   float l=ss((zoom-.82f)*.42f);
   float twill=ss((f((tx+ty*.53f)*.304f)-.21f)*9)*ss((f((ty-tx*.53f)*.304f)-.12f)*7);
   c=c*(1+.114f*l*(twill-.37f))+(hot*(.23f*stitch)+V{33,22,57}*(.17f*twill))*l;
   if(!k&&mat==FACE)c=c+V{58,16,56}*ss((base.x-22)*.074f)*(.36f+.4f*work);
   if(mat!=FACE)c=c+hot*(.15f*ss((key-.5f)*31)*ss((.64f-key)*29)*d);
 }
 if(mat==FACE||mat==CHEST||limb){
   float graz=sat(.23f+up*.84f-.32f*side-.58f*facing);
   c=c+light*(.31f*ss((graz-.36f)*15)*(.52f+.48f*d));
 }
 if(tim<16.25f && (mat==FACE || mat==HOOD || mat==CHEST || mat==EDGE)){
  float X=u*99.f,Y=v*48.f-tim*.42f;
  int cell=int(X)+131*int(Y+60.f);
  float noise=rnd(cell);
  if(noise>.34f){
   float x=frac(X)-.5f-.22f*rnd(cell+1771), y=frac(Y)-.5f-.23f*rnd(cell+61);
   float r=(.041f+.117f*sq(noise));
   float d=(x*x+.61f*y*y)/(r*r);
   if(d<1) {
    float z=ss(1.f-d);
    c=c*(.45f+.37f*z)+V{46,136,198}*sat(y*7.f)+V{224,245,252}*ss(1.7f-3.f*(sq(.45f+x/r)+sq(.53f+y/r)));
   }
  }
  if(mat==FACE && !k){
   float light=ss((base.x-24)*.056f);
   c=c+V{42,17,15}*light*(.38f+.42f*key)+V{2,19,52}*ss(.45f-.9f*n.x)*ss(up+1);
  }
 }
 if(k==0 && limb==1 && tim>136.1f && v>.12f && v<.43f){
   // Broken seam propagates along the right sleeve and stays through the resolution
   float t=ss((tim-136.38f)*1.38f);
   for(int j=0;j<3;j++){
    float axis=.241f-.064f*sinf(u*TA*2+.71f*j)+.009f*sinf(u*TA*8)+.003f*sinf(u*TA*14)+.049f*j;
    float distance=fabsf(axis-v);
    float rad=(.010f+.017f*cosf(TA*3*u+.13f*j))*t*sat(1.5f*t-.2f*j);
    if(distance<rad && rad>.001f){
     float f=distance/rad;
     c=f>.76f?mix(V{249,73,63},V{255,185,104},key):f>.56f?V{7,4,21}:mix(V{87,36,49},V{208,109,58},key);
     if(frac(u*37)<.056f)c=V{252,161,139};
    }
   }
 }
 return c;
}
void shade(unsigned char*pic){
 if(xmin>xmax||ymin>ymax)return;
 for(int y=ymin;y<=ymax;y++)for(int x=xmin;x<=xmax;x++){
   int i=y*w+x;auto&p=buf[i];if(!p.m)continue;
   V n=p.n.norm();
   V view=V{(ox-x)/(zoom*fl),(oy-y)/(zoom*fl),1}.norm();
   if(n.dot(view)<0)n=n*(-1.f);
   n.z=sat(n.dot(view));
   float ao=0,ed=0;
   float size=zoom*fl/(fl-p.z);int r=max(1,min(46,int(7*size))),l=max(1,int(w/990.f));
   for(int d:{1,-1,w,-w}){
    auto diff=[&](int j){int a=i+j*d;return a>=0&&a<w*h&&buf[a].m?buf[a].z-p.z:-1e4f;};
    float q=diff(l),b=diff(r),c=diff(3*r);
    ed=max(ed,ss((-q-5.f-1.7f/size)*.092f)*float(q> -9900));
    ao+=.145f*ss((b-5)*.094f)*ss((80.f-b)*.02f)+.12f*ss((c-11)*.048f)*ss((142-c)*.01f);
   }
   auto c=tone(p.m,p.u,p.v,n,0,0,x,y,p.z,ao,ed);
   auto q=pic+4*i;
   q[2]=clamp(c.x,0.f,255.f);q[1]=clamp(c.y,0.f,255.f);q[0]=clamp(c.z,0.f,255.f);q[3]=255;
 }
}
V read3(float*p){return{p[0],p[1],p[2]};}
void body(float *p,float *out);
extern "C" void prism(unsigned char*pic,int W,int H,float*p,float*out){
 w=W;h=H;k=p[0];tim=p[1];ox=p[2];oy=p[3];zoom=p[4];roll=p[5];hflip=p[6];fl=p[7];heat=p[8];lit=p[9];lid=p[10];spin=read3(p+11);hr=read3(p+14);hpos=read3(p+17);
 lod=zoom>2.0f?2:1;
 xmin=w;xmax=-1;ymin=h;ymax=-1;buf.assign(w*h,{});
 if(k==3)family(p);else body(p,out);shade(pic);
 out[8]=xmin;out[9]=ymin;out[10]=xmax;out[11]=ymax;
}
// The skater rig uses a shoulder frame, an independent pelvis and four two-bone chains.
V finger(int mat,V root,V dir,V palm,float len,float curl,float thick){
 V side=dir.cross(palm).norm();
 auto bend=[&](float a){return dir*cosf(a)+palm*sinf(a);};
 V a=root+dir*(len*.46f),b=a+bend(curl)*(len*.31f),c=b+bend(curl*1.86f)*(len*.23f);
 float r=thick;
 loft(mat,{{root-dir*3,r,r,side},{root,r*1.09f,r,side},{a-dir*3,r*.87f,r*.94f,side},{a,r,r*.95f,side},{mix(a,b,.63f),r*.79f,r*.82f,side},{b,r*.84f,r*.84f,side},{c,r*.64f,r*.72f,side},{c+bend(curl*1.82f)*(r*.67f),.21f,.21f,side}},lod==1?7:11,2);
 return c;
}
V gloved(V o,V ax,V front,int s,int mode,float bias){
 // 0 wide, 1 fire, 2 clench, 3 cradle, 4 offer, 5 open reach
 V in=mode==4?V{0,-1,.1f}:mode==3?V{0,0,-1}:mode==5?V{.1f,.1f,1}:front;
 V dir=mode==4?V{-1,-.08f,.25f}.norm():ax;
 V n=in.reject(dir).norm();if(n.len()<.8f)n=Y.reject(dir).norm();
 V width=n.cross(dir).norm()*(float)s;
 float sc=k==1?.87f:1.f;
 int mat=k==2?SCARLET:k==1?WHITE:SCARLET;
 V wrist=o-dir*4,mid=o+dir*11,end=o+dir*(27*sc);
 loft(mat,{{wrist,10*sc,9*sc,width},{o,11.5f*sc,8.4f*sc,width},{mid,14*sc,8.1f*sc,width},{end,15*sc,6.7f*sc,width},{end+dir*5,12*sc,.6f,width}},16,2);
 V pt;
 for(int j=0;j<4;j++){
  float i=j-1.5f,l=(34-2.4f*i-3*i*i)*sc;
  float a=i*(mode==0?.279f:mode==1?.31f:mode==2?.006f:mode==5?.17f:.059f);
  V u=(dir+width*a+n*((mode==2?.73f:mode==4?.11f:mode==3?.1f:mode==5?-.15f:.05f)+.071f*j+bias)).norm();
  V pos=end+(width*(7.31f*i)-dir*(.5f*j+.86f*i*i))*sc;
  float b=mode==2?1.47f:mode==1?j==1||j==2?1.5f:.1f:mode==3?.31f:mode==4?.18f:mode==5?.14f:.16f+j*.06f;
  if(mode!=2)b+=.13f*sinf(4*tim+.9f*j)+.095f*cosf(7*tim-.5f*j)+.42f*max(0.f,bias);
  V tip=finger(mat,pos,u,n.reject(u).norm(),l,b,(4.04f-.13f*i)*sc);
  if(j==0)pt=tip;
  if(lod>1&&mode!=2&&j<3)line3(INK,pos-n*6-dir*3,pos-n*6-dir*11,.49f,.15f,5);
 }
 V th=(dir*(mode==2?.96f:.39f)-width*.93f+n*.4f).norm();
 finger(mat,mid-width*9,th,n,31*sc,mode==2?1.26f:.53f,5.46f*sc);
 return mode==1||mode==2?mid:pt;
}
void shoe(V o,int s,float yaw,float heel){
 V rot={yaw,heel,.075f*s};
 auto P=[&](float x,float y,float z){return o+V{x,y,z}.rot(rot);};
 V right=X.rot(rot);int gm=k==1?JADE:k==2?GOLD:SOLES;
 vector<Ring>L;float t=k==1?.86f:1;
 auto add=[&](float z,float y,float a,float b){L.push_back({P(0,y,z),a*t,b,right});};
 add(-24,7,1,3);add(-20,6,12,18);add(-8,4,17,24);add(7,4,17,23);add(24,9,15,16);add(39,15,18,10);add(55,16,16,8);add(62,17,6,4);add(63,17,1,1);loft(SHOE,L,20,3);
 for(int u=0;u<2;u++){
  L.clear();for(auto j:vector<pair<float,float>>{{-25,.3f},{-20,14},{-9,18.5f},{7,18},{24,16},{41,19},{55,17},{63,9},{66,.3f}}){
   float z=j.first;float r=j.second;
   add(z,23+u*4-sq(max(z-37,0.f))*.005f,r,u?3:5);
  }
  loft(u?(k==1?WHITE:k==2?GOLD:SOLE2):gm,L,18,2);
 }
 loft(k==1?WHITE:k==2?GOLD:INK,{{P(0,-18,-4),16*t,17,right},{P(0,-13,-4),18*t,18,right},{P(0,7,1),17*t,20,right}},17,2);
 for(float j:{-1.f,1.f}){
  line3(gm,P(16*j*t,9,-16),P(16*j*t,17,8),2.4f,3);
  line3(gm,P(16*j*t,17,8),P(15.6*j*t,8,34),3.1f,.9f);
 }
 for(int i=0;i<5;i++){
  float y=-15+4.2f*i,z=12+5.7f*i;
  line3(k==1?FOAM:WHITE,P(-9*t,y,z),P(9*t,y+2,z+2),1.43f);
  line3(WHITE,P(9*t,y,z),P(-9*t,y+2,z+2),.9f);
 }
}
void shell(V a,V b,V c,int sign,bool leg,int mat){
 V d=(b-a).norm(),q=(c-b).norm();
 V side=d.cross(q).norm();
 if(side.len()<.9f)side=(abs(d.x)>.81f?Y:X).cross(d).norm();
 vector<Ring>L;
 float g=leg?(k==1?.95f:1.f):(k==1?.79f:1.f);
 auto add=[&](V p,float x,float z){L.push_back({p,g*x,g*z,side});};
 auto A=[&](float v,float x,float z){add(mix(a,b,v),x,z);};auto B=[&](float v,float x,float z){add(mix(b,c,v),x,z);};
 if(leg){
  A(-.13,6,9);A(-.074,26,28);A(.048,35,36);A(.24,34,39);A(.49,30,31);A(.73,23,25);A(.887,20,22);A(.96,19,19);
  add(b,18.4f,19);B(.052,18.1f,18);B(.14,20,20);B(.31,22,23);B(.49,19,21);B(.68,14.8,16);B(.89,12,13);B(1.04,12,12);B(1.07,2,3);
 }else{
  A(-.202,1,2);A(-.123,21,22);A(.016,27,27);A(.15,26,26);A(.34,21,21);A(.55,20,22);A(.71,17,20);A(.89,14.2,15);
  add(b,14.4f,14);B(.12,15,16);B(.24,16.1,17);B(.42,15,15.7);B(.67,12.3,13);B(.91,9.7,10);B(1.04,9.2,9.4);B(1.065,2,2);
 }
 loft(mat+(leg?200:sign==1?100:300),L,lod==1?18:26,3,.006f);
 if(!leg){
  auto band=[&](int m,V p,V dir,float rad,float h){
   loft(m,{{p-dir*h,(rad-2)*g,(rad-2)*g,side},{p-dir*h*.73f,rad*g,rad*g,side},{p+dir*h*.73f,(rad-.6f)*g,(rad-.6f)*g,side},{p+dir*h,(rad-1)*g,(rad-1)*g,side}},18,2);
  };
  if(!k){
   band(SCARLET,mix(b,c,.96f),q,10.66f,7.9f);
   band(INK,mix(b,c,.852f),q,11.6f,5.4f);
   for(float j:{-1.f,1.f}){
    V x=side*j;
    strand(SCARLET,6,11,[&](float r){return bez(b+x*14.2f,b+q*53+x*18.1f,c+x*8,r);},1.78f,.3f);
   }
  }
  if(k==2){band(GOLD,mix(a,b,.27f),d,25,7.1f);for(float v:{.71f,.79f,.88f,.98f})band(GOLD,mix(b,c,v),q,14.f-7*(v-.68f),3.7f);}
  if(k==1){band(TURQ,mix(b,c,.94f),q,11.6f,3.7f);band(CHERRY,mix(b,c,.79f),q,12.5f,3.2f);}
 }
}
void body(float*p,float*out){
 V tor=read3(p+20),hip=read3(p+23);float hy=p[26];
 int hold=(int)p[57];float time=p[1];
 V right=X.rot(tor),fwd=Z.rot(tor),down=Y.rot(tor);
 V hX=X.ry(hy),hF=Z.ry(hy);
 auto put=[&](V a,int j){V q=proj(cam(a));out[2*j]=q.x;out[2*j+1]=q.y;};
 put(hpos,2);
 float slim=k==1?.85f:1.f;
 V spine=hip.norm();
 vector<Ring>L;
 auto add=[&](float i,float rx,float rz,float offset){
   float v=ss((i-.1f)*1.33f);
   V pos=bez(V{},down*91,hip,i)+fwd*offset;
   L.push_back({pos,rx*slim,rz,mix(right,hX,v).norm()});
 };
 add(-.15f,19,19,2);add(-.08f,46,26,2);add(.006f,78,35,1);add(.089,82,38,2);add(.18f,79,44,3);add(.278f,73,44,3);add(.373f,63,39,0);add(.5f,53,36,0);add(.646f,k==1?42:45,32,1);add(.761f,44,34,0);add(.857f,51,37,0);add(.956f,k==1?65:57,38,0);add(1.043f,53,35,1);add(1.111,29,22,3);add(1.14f,4,5,2);
 loft(CHEST,L,44,4,.007f);
 V neck=hpos+Y.rot(hr)*23-Z.rot(hr)*9;
 loft(k==1?WHITE:k==2?SCARLET:CLOTH,{{neck,22,23,right},{mix(neck,V{},.38f),24,24,right},{V{},31,28,right},{down*17,27,26,right}},26,3);
 if(k==2){
  for(int j=0;j<3;j++){
   strand(j==2?GOLD:WAIST,10,36,[&](float t){float a=t*TA;return hip*.837f+hX*(58*sinf(a))+hF*(41*cosf(a))+Y*(j*9+10*cosf(a)+6*sinf(a));},j==2?2:9,j==2?2:9);
  }
  for(int j=0;j<2;j++){
   patch(RIBBON,5,33,[&](float u,float v){return hip*.91f+hX*(48+222*v)+Y*(43*v+sin(v*7-tim*5+j)*37*v+(u-.5f)*51-58*j*v)+hF*(-183*v+cosf(10*v-tim*6+j)*39*v+u*6);},false);
  }
 }
 face();
 for(int i=0;i<2;i++){
  float s=2*i-1;int mode=p[55+i];
  V a=right*(61*s*slim)+down*12;
  V b=a+read3(p+27+i*6).norm()*119;
  V c=b+read3(p+30+i*6).norm()*111;
  V dir=(c-b).norm(),front=Z;
  if(mode==3){
    b=V{111*s,122+s*12,26}.rot(tor);
    c=V{(69+1.88f*sinf(3*time)+16*ss((time-44.75f)*7)*ss((45.06f-time)*5))*s,92-s*9+1.7f*cosf(4*time),86}.rot(tor);
    dir=V{-.96f*s,-.24f,.28f}.norm().rot(tor);front=Z.rot(tor)*-1.f;
  }
  if(mode==4){b=V{-120,102,39};c=V{-212,85,79};}
  shell(a,b,c,s,false,k==1?WHITE:k==2?SCARLET:CLOTH);
  V tip=gloved(c,dir,front,s,mode,.037f*sin(time*7+i));put(tip,i);
  V g=hip+hX*(s*29);
  V knee=g+read3(p+39+i*6).norm()*170;
  V ankle=knee+read3(p+42+i*6).norm()*174;
  shell(g,knee,ankle,s,true,CLOTH);
  shoe(ankle,s,p[51+2*i],p[52+2*i]);
 }
}

// Approximate rack focus in the background pass; do not sample foreground layers
extern "C" void rack(unsigned char* pic,int W,int H,int r){
 if(r<1)return;
 static vector<uint8_t> plate;
 plate.resize(W*H*4);
 for(int rep=0;rep<2;rep++){
  auto blur=[&](unsigned char*from,unsigned char*to,int step,int skip,int n,int m){
   for(int j=0;j<m;j++){
    int B=j*skip,rr=2*r+1;
    int a[3]={};
    for(int i=-r;i<=r;i++)for(int c=0;c<3;c++)a[c]+=from[B+c+max(i,0)*step];
    for(int i=0;i<n;i++){
     int src=B+min(n-1,i+r+1)*step,del=B+max(0,i-r)*step;
     for(int c=0;c<3;c++){to[B+i*step+c]=(a[c]+r)/rr;a[c]+=from[src+c]-from[del+c];}
    }
   }
  };
  blur(pic,plate.data(),4,W*4,W,H);blur(plate.data(),pic,W*4,4,H,W);
 }
}

// Macro shot of a single hand reaching into the portal. Finger closure changes during the shot.
extern "C" void palmshot(unsigned char*pic,int W,int H,float*p){
 w=W;h=H;tim=p[0];ox=p[1];oy=p[2];zoom=p[3];roll=p[4];fl=840;lit=1.28f+tim;heat=.21f;hflip=1;spin=V{0,-.18f,.0f};k=0;lod=2;
 xmin=w;xmax=-1;ymin=h;ymax=-1;buf.assign(w*h,{});
 V a{0,-262,-137},b{-4,-132,-82},r{};
 shell(a,b,r,-1,false,CLOTH);
 gloved(r,V{0,.92f,.39f}.norm(),V{0,0,1},-1,5,p[5]);
 shade(pic);
}
extern "C" void reach(unsigned char*pic,int W,int H,float*p){
 w=W;h=H;tim=p[0];ox=p[1];oy=p[2];zoom=p[3];roll=p[4];fl=770;lit=1.28f+tim;heat=p[6];hflip=1;spin=V{p[7],-.18f,0};k=3;lod=2;
 xmin=w;xmax=-1;ymin=h;ymax=-1;buf.assign(w*h,{});
 float curl=p[5];
 V r{};V L{0,1,0};
 bool kidshot=tim>=64.95836f &&tim<65.75f; if(kidshot&&p[4]<0)hflip=-1;
 // tapered sleeve, gathered cuff and stitched seams
 bool shoulder=tim>=76.45f&&tim<80.345f;
 if(shoulder){
  if(p[8]>0){
   loft(GOLD,{{{144,89,-196},30,29},{{79,14,-109},32,28},{{41,-33,-63},28,29},{{18,-48,-23},23,27},{{6,-46,-9},22,23},{{0,-32,-3},21,18}},28,3,.019f);
   shade(pic);return;
  }
 }
 else loft(kidshot?SKIN:GOLD,{{{0,-421,-48},32,32},{{0,-168,-26},34,34},{{2,-130,-17},28,31},{{-3,-92,-9},29,29},{{0,-79,-8},26,25},{{1,-65,-6},28,26},{{0,-41,-4},22,22},{{0,-38,-3},15,15}},28,4,.041f);
 loft(kidshot?SCARLET:GOLD,{{{0,-43,-4},22,20},{{0,-39,-4},24,22},{{0,-34,-4},21,20},{{0,-20,-3},20,19},{{0,-18,-2},17,17}},32,2);
 for(int j=0;j<18;j++){
  float a=TA*j/18;V right{sinf(a),0,cosf(a)};
  line3(kidshot?WHITE:FLAME,right*22-Y*37-Z*4,right*19-Y*20-Z*2,.92f,.62f);
 }
 loft(SKIN,{{{0,-35,-4},13,12},{{0,-22,-2},14,13},{{0,2,0},11,9},{{0,15,0},14.8f,8},{{0,27,0},15.4f,6.6f},{{0,32,0},12,1}},22,3);
 for(int j=0;j<4;j++){
  float i=j-1.5f,a=-i*(.255f-curl*.139f)-.069f+.052f*sinf(tim*6+j);
  V u=(Y+X*a+Z*(curl*.48f-.09f)).norm();
  V start=Y*(26-2.3f*i)-X*(i*7.18f);
  finger(SKIN,start,u,Z.reject(u).norm(),34-1.78f*i-2.6f*i*i,.13f+curl*(.48f+.12f*j),3.94f-.14f*i);
 }
 finger(SKIN,V{9,10,0},V{.8f,.68f,.3f}.norm(),Z,31,.4f+curl*.44f,5.37f);
 shade(pic);
}
