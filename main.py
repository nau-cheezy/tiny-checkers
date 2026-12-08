import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):return json.load(U.urlopen(U.Request(E+p,json.dumps(b).encode(),{"content-type":"application/json"})))
# 36-bit board: square q (0..31) sits at bit q+(q+4)//8, so a step forward is always +4 or +5
M=sum(1<<p for p in range(36)if p%9-4)
R=[int(f"{i:012b}"[::-1],2)for i in range(4096)]
def r(x):return R[x&4095]<<24|R[x>>12&4095]<<12|R[x>>24]
c=int.bit_count
T={};H={};N=0;Z=0
def J(b,o,x,K,k,p,L):
 f=1
 for s in(4,5,-4,-5)if k else(4,5):
  if s>0:m=b<<s;t=m<<s
  else:m=b>>-s;t=m>>-s
  if m&x and t&M&~(o|x):
   f=0
   if k or t<1<<32:J(t,o,x^m,K&~m,k,p+(t,),L)
   else:L+=[(p+(t,),x^m,o|t,K&~m|t)]
 if f and p[1:]:L+=[(p,x,o|b,K|b if k else K)]
def V(o,x,K,n):
 a=o&~K;b=x&~K;i=c(a);m=100*(i-c(b))+130*(c(o&K)-c(x&K))
 v=m+m*(24-c(o|x))//96+3*(7*i-c(a&A)-2*c(a&B)-4*c(a&D)-c(b&A)-2*c(b&B)-4*c(b&D))+4*(c(o&C)-c(x&C))+6*(c(a>>32)-c(b&15))
 return v-v*n//64
def S(o,x,K,d,a,b,n):
 global N
 N+=1
 if n>39:return 0
 e=M&~(o|x);j=(e<<8&x<<4|e<<10&x<<5)&o|(e>>8&x>>4|e>>10&x>>5)&o&K;m=(e<<4|e<<5)&o|(e>>4|e>>5)&o&K
 if not j:
  if not m:return-9000-d
  if d<1:return V(o,x,K,n)
 if N>Z:raise 0
 k=(o,x,K,n>20 and n);h=T.get(k)
 if h and h[0]>=d:
  f,v=h[1],h[2]
  if f==0 or(v<=a if f<0 else v>=b):return v
 O=r(o);X=r(x);Q=r(K);e=r(e);L=[];D=d-(d>0);F=1
 if j:
  j=r(j);F=0
  while j:
   q=j&-j;j^=q;J(q,O^q,X,Q&~q,q&Q,(q,),L)
 else:
  m=r(m);D=d-1
  while m:
   q=m&-m;m^=q
   for t in(q<<4,q<<5,q>>4,q>>5)if q&Q else(q<<4,q<<5):
    if t&e:L+=[((q,t),X,O^q|t,Q^q|t if q&Q else Q|t&15<<32)]
 g=h and h[3]
 L[1:]and L.sort(key=lambda z:(z[0]!=g,-H.get(z[0],0)))
 w=-99999;f=-1;i=0;n=F and n+1
 for p,y,u,z in L:
  e=M&~(y|u)
  if D<1 and not(e<<8&u<<4|e<<10&u<<5)&y|(e>>8&u>>4|e>>10&u>>5)&y&z:N+=1;v=-V(y,u,z,n)if(e<<4|e<<5)&y|(e>>4|e>>5)&y&z else 9000
  elif i:
   c=i>2<D and F
   v=-S(y,u,z,D-c,-a-1,-a,n)
   if v>a and(c or v<b):v=-S(y,u,z,D,-b,-a,n)
  else:v=-S(y,u,z,D,-b,-a,n)
  i+=1
  if v>w:
   w=v;g=p
   if v>a:
    a=v;f=0
    if a>=b:f=1;H[p]=H.get(p,0)+d*d;break
 T[k]=(d,f,w,g)
 return w
A=sum(1<<p for p in range(36)if p%9-4 and(p-(p+4)//9)>>2&1)
B=sum(1<<p for p in range(36)if p%9-4 and(p-(p+4)//9)>>3&1)
D=M>>18<<18;C=0x3198c00
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 T.clear();H.clear()
 while g["status"]=="your_move":
  l=g["legal_moves"];m=l[0]
  if l[1:]:
   s=g["position"];W=s[33]>"b";o=x=K=0
   for i in range(32):
    q=1<<i+(i+4)//8;h=s[i]
    if h in"bB":o|=q
    if h in"wW":x|=q
    if"A"<h<"a":K|=q
   if W:k=(x,o,K)
   else:k=(r(o),r(x),r(K))
   n=int(s[35:]);Z=N+(6000 if n<12 and g["plies"]<110 and N<5e6 else 2500)
   if len(T)>2e5:T.clear()
   try:
    for d in range(1,60):S(*k,d,-99999,99999,n)
   except:0
   h=T.get(k+(n>20 and n,));m=""
   for q in h[3]if h else():
    p=q.bit_length()-1
    if W:p=35-p
    p-=(p+4)//9;m+="abcdefgh"[p%4*2+p//4%2]+str(p//4+1)
   if m not in l:m=l[0]
  g=P("/move",{"game":g["game"],"move":m})
