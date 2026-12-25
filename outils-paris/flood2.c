#include <stdio.h>
#include <stdlib.h>
#define W 4096
#define H 4096
static unsigned char g[W*H*3];static int st[W*H];
#define HT(i) (g[i*3]*256+g[i*3+1])
int main(){fread(g,1,sizeof g,stdin);int n=0,s=atoi(getenv("S"));st[n++]=s;g[s*3+2]|=16;while(n){int i=st[--n],d[4]={1,-1,W,-W};for(int k=0;k<4;k++){int j=i+d[k],x=j%W,y=j/W;if(x<26||x>W-27||y<26||y>H-27||g[j*3+2]&16)continue;int f=g[j*3+2];if(f&1||((f&2)&&!(f&8)))continue;if(abs(HT(j)-HT(i))>90)continue;g[j*3+2]|=16;st[n++]=j;}}fwrite(g,1,sizeof g,stdout);return 0;}
