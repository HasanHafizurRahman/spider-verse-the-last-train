#include <cmath>
#include <cstdint>
#include <vector>
#include <algorithm>
using namespace std;
float rand1(uint32_t x){x^=x>>16;x*=0x7feb352du;x^=x>>15;x*=0x846ca68bu;x^=x>>16;return (int)x*4.65661e-10f;}
float sat(float x){return max(0.f,min(1.f,x));}
float f(float x){return x-floorf(x)-.5f;}
extern "C" void screenprint(unsigned char *p,int w,int h,int fr,float slip,float shine,float tone){
 static vector<float> tx,ds,hatch;
 int sz=w*h;
 if(tx.size()!=sz){
  tx.resize(sz);ds.resize(sz);hatch.resize(sz);
  for(int j=0;j<h;j++)for(int i=0;i<w;i++){
   int a=i+j*w;float x=i*1280.f/w,y=j*1280.f/w,u=f((x*.8944f+y*.4472f)/4.48f),v=f((y*.8944f-x*.4472f)/4.48f);
   ds[a]=sqrtf(u*u+v*v);
   tx[a]=rand1(a)*5+rand1(int(x*.39f)+int(y*.44f)*737)*3.1f+rand1(int(x*.085f)+int(y*.089f)*737)*1.8f;
   hatch[a]=sat(1.6f-11.f*fabsf(f((x+y*.91f)/3.1f)))*sat(1.f-1.6f*fabsf(f((x-y)/49.f)));
  }
 }
 int W=w/8+2,H=h/8+2;vector<float>a(W*H),b(W*H);
 for(int j=0;j<h;j+=2)for(int i=0;i<w;i+=2){auto q=p+(j*w+i)*4;a[(1+j/8)*W+1+i/8]+=max(0.f,(q[1]*.52f+q[0]*.16f+q[2]*.32f)-147)/16;}
 for(int k=0;k<3;k++){
 for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){int u=y*W+x;b[u]=.25f*(a[u-1]+2*a[u]+a[u+1]);}
 for(int y=1;y<H-1;y++)for(int x=1;x<W-1;x++){int u=y*W+x;a[u]=.25f*(b[u-W]+2*b[u]+b[u+W]);}}
 vector<unsigned char> line(w*4);
 for(int y=0;y<h;y++){
 auto row=p+y*w*4;copy(row,row+w*4,line.begin());
 for(int x=0;x<w;x++){
  int i=y*w+x,u=((y+4)/8)*W+(x+4)/8;float xx=((x+4)%8)*.125f,yy=((y+4)%8)*.125f;
  float gl=(a[u]*(1-xx)+a[u+1]*xx)*(1-yy)+(a[u+W]*(1-xx)+a[u+W+1]*xx)*yy;
  float X=x*2.f/w-1.f,Y=y*2.f/h-1.f,rs=X*X+Y*Y;
  auto q=p+4*i;
  int d=roundf(slip*(.62f+rs)*w/1280.f),xl=4*max(0,x-d),xr=4*min(w-1,x+d);
  float r=.61f*q[2]+.39f*line[xr+2],g=q[1],bl=.61f*q[0]+.39f*line[xl];
  float l=(r+bl+2*g)*.25f,m=sat(1.f-abs(l-112.f)/116.f);
  float ink=(tx[i]+rand1(i+fr/3*41777)*1.65f)*(.42f+.58f*m);
  float ben=sat((.12f+.295f*m-ds[i])*7.f);
  float gain=1.f+tone*(.06f-.225f*ben)*m-.047f*rs*rs;
  float res=ink+tone*hatch[i]*14.f*sat(1.f-abs(l-60.f)/54.f);
  auto c=[&](float val,float glow){return (uint8_t)(max(0.f,min(255.f,(val*1.03f-.03f*l)*gain+res+glow*shine*gl)));};
  q[0]=c(bl,.218f);q[1]=c(g,.134f);q[2]=c(r,.19f);
 }}
}
extern "C" void press(unsigned char*p,int W,int H,int mode,float amount){
 auto m=[](float a,float b,float x){return a+(b-a)*x;};
 for(int j=0;j<H;j++)for(int i=0;i<W;i++){
  auto q=p+4*(i+j*W);float r=q[2],g=q[1],b=q[0];
  float x=i*1280.f/W,y=j*1280.f/W,l=r*.23f+g*.54f+b*.23f;
  float X=f(.14f*x+.07f*y),Y=f(.14f*y-.07f*x);
  float v=sat(.5f+(l-116)*.052f);
  float dots=sat(1.f-10.f*(sqrtf(X*X+Y*Y)-.46f*(1-v)));
  float t=sat(.5f+(l-72.f)*.091f)*(1-.94f*dots);
  float a=6+247*t,c=3+244*t,d=21+211*t;
  if(mode==1 && r>g*2 && r>b*1.14f){a=247;c*=.07f;d*=.16f;}
  if(mode==2){
   float h=sat((l-128)/13.f);
   a=m(m(21,9,t),255,h);c=m(m(4,211,t),227,h);d=m(m(82,248,t),81,h);
   if(r>g*1.5f){a=m(98,255,t);c=12;d=m(112,146,t);}
  }
  q[2]=m(r,a,amount);q[1]=m(g,c,amount);q[0]=m(b,d,amount);
 }
}
