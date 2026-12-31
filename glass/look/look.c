#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define W 1920
#define H 1080
#define w 960
#define h 540
static uint32_t *A,*C; static uint8_t in[W*H*3/2],mk[w*h*2],out[W*H*3/2]; static uint8_t M[W*H],K[W*H]; static uint8_t mt[256],kt[256];
static const uint8_t B[8][8]={{0,32,8,40,2,34,10,42},{48,16,56,24,50,18,58,26},{12,44,4,36,14,46,6,38},{60,28,52,20,62,30,54,22},{3,35,11,43,1,33,9,41},{51,19,59,27,49,17,57,25},{15,47,7,39,13,45,5,37},{63,31,55,23,61,29,53,21}};
static void up(const uint8_t*s,uint8_t*d){ static uint16_t r[h][W];
 for(int y=0;y<h;y++){const uint8_t*p=s+y*w; for(int x=0;x<w;x++){int a=p[x?x-1:0],b=p[x],c=p[x<w-1?x+1:x]; r[y][2*x]=a+3*b; r[y][2*x+1]=3*b+c;}}
 for(int y=0;y<h;y++){uint16_t*a=r[y?y-1:0],*b=r[y],*c=r[y<h-1?y+1:y]; uint8_t*o=d+2*y*W,*q=o+W; for(int x=0;x<W;x++){o[x]=(a[x]+3*b[x]+8)>>4; q[x]=(3*b[x]+c[x]+8)>>4;}}}
static uint32_t*ld(const char*f){size_t n=(size_t)256*256*256*4; uint32_t*p=malloc(n); FILE*g=fopen(f,"rb"); if(!g||fread(p,1,n,g)!=n){fprintf(stderr,"lut %s\n",f);exit(2);} fclose(g); return p;}
int main(int c,char**v){ A=ld("bg.bin"); C=ld("ch.bin"); FILE*m=fopen(v[1],"rb"); if(!m)return 3; setvbuf(stdin,0,_IOFBF,1<<22); setvbuf(m,0,_IOFBF,1<<21); setvbuf(stdout,0,_IOFBF,1<<22); long n=0;
 for(int i=0;i<256;i++){double a=(i-70)*1.75; mt[i]=a<0?0:a>255?255:(int)(a+.5); double d=1-i/255.,e=d<.48?d*.14:.0672+(d-.48)/.42*(.65-.0672); if(e>.65)e=.65; kt[i]=(int)(255*(1-e)+.5);}
 while(fread(in,1,sizeof in,stdin)==sizeof in){ if(fread(mk,1,sizeof mk,m)!=sizeof mk){fprintf(stderr,"mask short at %ld\n",n);return 4;}
  for(int i=w*h;i<2*w*h;i++)mk[i]=kt[mk[i]]; up(mk,M); up(mk+w*h,K); const uint8_t*U=in+W*H,*V=U+w*h; uint8_t*OU=out+W*H,*OV=OU+w*h;
  for(int y=0;y<H;y++){const uint8_t*Y=in+y*W,*u=U+(y>>1)*w,*q=V+(y>>1)*w,*mm=M+y*W,*kk=K+y*W; uint8_t*o=out+y*W; const uint8_t*b=B[y&7];
   for(int x=0;x<W;x++){uint32_t i=((uint32_t)u[x>>1]<<16)|((uint32_t)q[x>>1]<<8)|Y[x]; int a=mt[mm[x]]; a+=a>>7; int bg=0,ch=0; if(a<256){bg=(A[i]>>16&0xffff)-4096; bg=4096+((bg*(kk[x]+(kk[x]>>7)))>>8);} if(a)ch=C[i]>>16&0xffff; int r=(bg*(256-a)+ch*a)>>8; o[x]=(r+b[x&7]*4)>>8;}}
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){int j=y*w+x; const uint8_t*Y=in+2*y*W+2*x; uint32_t i=((uint32_t)U[j]<<16)|((uint32_t)V[j]<<8)|((Y[0]+Y[1]+Y[W]+Y[W+1]+2)>>2); int a=mt[mk[j]]; a+=a>>7; int k=mk[w*h+j]; k+=k>>7; int bu=((int)(A[i]>>8&255)-128)*k,bv=((int)(A[i]&255)-128)*k; int cu=((int)(C[i]>>8&255)-128)*256,cv=((int)(C[i]&255)-128)*256; OU[j]=128+((bu*(256-a)+cu*a+32768)>>16); OV[j]=128+((bv*(256-a)+cv*a+32768)>>16);}
  if(fwrite(out,1,sizeof out,stdout)!=sizeof out)return 5; n++; }
 fprintf(stderr,"frames %ld\n",n); return 0;}
