#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
int N,M; int in[1000]; int aps[200000][6]; int na=0;
int pen_of(int v,int delta){ // change if toggle v (delta +1 add,-1 remove) approx via aps containing v: use list
 return 0;}
int *vlist[1000]; int vcnt[1000];
int cntap(int idx){int c=0;for(int i=0;i<6;i++)c+=in[aps[idx][i]];return c;}
int totalpen(){int p=0;for(int i=0;i<na;i++)if(cntap(i)==6)p++;return p;}
unsigned long long rngs; unsigned rnd(){rngs^=rngs<<13;rngs^=rngs>>7;rngs^=rngs<<17;return rngs>>32;}
int main(int argc,char**argv){N=atoi(argv[1]);M=atoi(argv[2]);long iters=atol(argv[3]);rngs=strtoull(argv[4],0,10);
 for(int d=1;d<N;d++)for(int a=1;a+5*d<=N;a++){for(int i=0;i<6;i++)aps[na][i]=a+i*d;na++;}
 for(int v=1;v<=N;v++){vcnt[v]=0;}
 for(int i=0;i<na;i++)for(int j=0;j<6;j++)vcnt[aps[i][j]]++;
 for(int v=1;v<=N;v++){vlist[v]=malloc(vcnt[v]*sizeof(int));vcnt[v]=0;}
 for(int i=0;i<na;i++)for(int j=0;j<6;j++){int v=aps[i][j];vlist[v][vcnt[v]++]=i;}
 // init from file argv5 (json set) padded random to M, or random
 if(argc>5){FILE*f=fopen(argv[5],"r");char buf[100000];int n=fread(buf,1,99999,f);buf[n]=0;char*p=strstr(buf,"\"set\"");p=strchr(p,'[');char*q=strchr(p,']');*q=0;char*t=strtok(p+1,",");int c=0;while(t){int v=atoi(t);if(v>=1&&v<=N&&!in[v]){in[v]=1;c++;}t=strtok(0,",");}fprintf(stderr,"init %d\n",c);
  while(c<M){int v=1+rnd()%N;if(!in[v]){in[v]=1;c++;}}
  while(c>M){int v=1+rnd()%N;if(in[v]){in[v]=0;c--;}}
 } else {int c=0;while(c<M){int v=1+rnd()%N;if(!in[v]){in[v]=1;c++;}}}
 int pen=totalpen();int best=pen;int bestin[1000];memcpy(bestin,in,sizeof(in));
 fprintf(stderr,"start pen %d\n",pen);
 for(long it=0;it<iters&&best>0;it++){
  double T=0.6*pow(0.02/0.6,(double)it/iters);
  int out,in_ ; do{out=1+rnd()%N;}while(!in[out]); do{in_=1+rnd()%N;}while(in[in_]);
  // delta: remove out, add in_
  int delta=0;
  for(int k=0;k<vcnt[out];k++){int c=cntap(vlist[out][k]); if(c==6)delta--;}
  in[out]=0;
  for(int k=0;k<vcnt[in_];k++){int c=cntap(vlist[in_][k]); if(c==5)delta++;}
  if(delta<=0|| (rnd()%1000000)/1e6 < exp(-delta/T)){in[in_]=1;pen+=delta; if(pen<best){best=pen;memcpy(bestin,in,sizeof(in));fprintf(stderr,"it %ld pen %d T %.3f\n",it,best,T);}}
  else in[out]=1;
 }
 printf("N=%d M=%d bestpen=%d set=",N,M,best);int first=1;for(int v=1;v<=N;v++)if(bestin[v]){printf("%s%d",first?"":",",v);first=0;}printf("\n");return 0;}
