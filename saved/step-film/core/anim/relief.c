#include <math.h>
static inline int cl(int v,int n){return v<0?0:v>=n?n-1:v;}
/* march from near to far; z,edge: h*w maps. X,Y out (plate pixels), hit out */
void march(const float*z,const float*edge,int w,int h,double S,const double*ks,int n,double stp,double a0,double c0,double a1,double c1,double b0,double b1,double b2,float*X,float*Y,unsigned char*hit){
  float O[128],BX[128],BY[128],K[128],BG[128];
  for(int i=0;i<n;i++){double k=ks[i],o=1+b2*k; if(o<.15)o=.15; O[i]=o; BX[i]=-c0*o/a0-b0*k; BY[i]=-c1*o/a1-b1*k; K[i]=k; BG[i]=stp*2.2+.04*k;}
  float iS=1/S,ia0=1/a0,ia1=1/a1;
  for(int j=0;j<h;j++) for(int i=0;i<w;i++){
    float qx=(i+.5f)*S*ia0,qy=(j+.5f)*S*ia1,px=0,py=0,pf=0; int pi=0,ok=0;
    for(int q=0;q<n;q++){
      float x=qx*O[q]+BX[q],y=qy*O[q]+BY[q]; int u=cl((int)lrintf(x*iS-.5f),w),v=cl((int)lrintf(y*iS-.5f),h),id=v*w+u; float f=z[id]-K[q];
      if(q&&pf<0&&f>=0&&!(f>BG[q]&&(edge[id]>0||edge[pi]>0))){float d=pf-f; if(d>-1e-9f)d=-1e-9f; float t=pf/d; X[j*w+i]=px+(x-px)*t; Y[j*w+i]=py+(y-py)*t; ok=1; break;}
      pf=f;px=x;py=y;pi=id;
    }
    hit[j*w+i]=ok; if(!ok){X[j*w+i]=0;Y[j*w+i]=0;}
  }
}
