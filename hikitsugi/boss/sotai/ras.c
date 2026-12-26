// gcc -O3 -march=native -ffast-math -shared -fPIC ras.c -o ras.so
#include <math.h>
void ras(int nt,const int*T,const float*P,const float*C,int w,int h,float*Z,float*O){ // P: x,y,depth  C: r,g,b
 for(int t=0;t<nt;t++){const float*a=P+3*T[3*t],*b=P+3*T[3*t+1],*c=P+3*T[3*t+2];const float*ca=C+3*T[3*t],*cb=C+3*T[3*t+1],*cc=C+3*T[3*t+2];
  float A=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]); if(fabsf(A)<1e-9f)continue;
  int x0=floorf(fminf(a[0],fminf(b[0],c[0]))),x1=ceilf(fmaxf(a[0],fmaxf(b[0],c[0]))),y0=floorf(fminf(a[1],fminf(b[1],c[1]))),y1=ceilf(fmaxf(a[1],fmaxf(b[1],c[1])));
  if(x0<0)x0=0;if(y0<0)y0=0;if(x1>w-1)x1=w-1;if(y1>h-1)y1=h-1;
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){float u=((b[0]-x)*(c[1]-y)-(b[1]-y)*(c[0]-x))/A,v=((c[0]-x)*(a[1]-y)-(c[1]-y)*(a[0]-x))/A,q=1-u-v; if(u<-1e-4f||v<-1e-4f||q<-1e-4f)continue;
   float z=u*a[2]+v*b[2]+q*c[2]; int i=y*w+x; if(z<Z[i]){Z[i]=z;for(int k=0;k<3;k++)O[3*i+k]=u*ca[k]+v*cb[k]+q*cc[k];}}}}
