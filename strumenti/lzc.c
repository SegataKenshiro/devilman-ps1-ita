#include <stdlib.h>
#include <string.h>
int chiudi(const unsigned char*o,int N,unsigned char*r){
 int*L=calloc(N+1,4),*Q=calloc(N+1,4),*C=calloc(N+1,4),*S=calloc(N+1,4);
 for(int i=0;i<N;i++){int m=N-i<64?N-i:64;for(int q=1;q<=1024&&q<=i;q++){int l=0;while(l<m&&o[i-q+l]==o[i+l])l++;if(l>L[i]){L[i]=l;Q[i]=q;if(l==m)break;}}}
 for(int i=N-1;i>=0;i--){C[i]=9+C[i+1];S[i]=1;for(int l=2;l<=L[i];l++)if(17+C[i+l]<C[i]){C[i]=17+C[i+l];S[i]=l;}}
 int p=2,n=0,k=0,f=0;for(int i=0;i<N;){if(!k){f=p++;r[f]=0;k=8;}k--;if(S[i]==1&&(L[i]<1||S[i]<2))r[p++]=o[i];else{int w=(S[i]-1)<<10|(Q[i]-1);r[f]|=1<<k;r[p++]=w>>8;r[p++]=w;}i+=S[i];n++;}
 r[0]=n;r[1]=n>>8;free(L);free(Q);free(C);free(S);return n<65536?p:-1;}
