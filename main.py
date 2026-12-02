import json as j,os,http.client as Z
U=os.getenv("MAKEFUN_ENV_URL")or exit()
u=Z.HTTPConnection(U[7:])
A=int("01"*8,16);B=A<<7;D=A<<1;E=A<<6
F=2**64-1;G=0x3C3C3C3C<<16;I=10**6;W=(0,3,6,10,15,21,28,36)
N=0;O=20000;T={};H=[0]*4096;K=[0]*16;L=[0]*16
bc=int.bit_count
X=Exception
def f(p,b):
 u.request("POST",p,j.dumps(b))
 r=u.getresponse()
 if r.status!=200:exit(r.status)
 return j.loads(r.read())
def a(s):
 B=[0]*4
 for i,h in enumerate(s):
  j="bBwW".find(h)
  if j>=0:B[j]|=1<<i//4*8+i%4*2+(i//4&1)
 return tuple(B)
def k(q,i,g,a,b,c,d,p,s,o):
 e=c|d;v=a|b|e;f=0
 for S,M in((14,7),(18,9),(-14,-7),(-18,-9)):
  if not i and(S>0)!=g:continue
  K=(A|D,E|B)[S%32!=14]
  L=((q&~K)<<S)&~v&F if S>0 else((q&~K)>>-S)&~v
  n=(L>>M if M>0 else L<<-M)&e
  L&=(n<<M if M>0 else n>>-M)&F
  while L:
   z=L&-L;L^=z;n=z>>M if M>0 else z<<-M;t=z.bit_length()-1;f=1
   x=a&~q;y=b&~q;u=c&~n;w=d&~n
   r=t>>3==7 if g else t>>3==0
   if i:y|=z
   elif r:y|=z
   else:x|=z
   if r and not i:o.append((p+(t,),s|n,1))
   else:k(z,i,g,x,y,u,w,p+(t,),s|n,o)
 if not f and len(p)>1:o.append((p,s,0))
def C(m,v,e,o,u):
 r=0
 for i,(S,M)in enumerate(((14,7),(18,9),(-18,-9),(-14,-7))):
  x=m|v if u^(i>1)else v
  K=(A|D,E|B)[S%32!=14]
  L=((x&~K)<<S)&~o&F if S>0 else((x&~K)>>-S)&~o
  n=(L>>M if M>0 else L<<-M)&e
  L&=(n<<M if M>0 else n>>-M)&F
  r|=L
 return r
def m(a,b,c,d,g,y=False):
 o=a|b|c|d
 if g:h,n,e=a,b,c|d
 else:h,n,e=c,d,a|b
 q=[]
 if C(h,n,e,o,g):
  z=h|n;W2=(a,b,c,d)if g else(c,d,a,b)
  while z:
   t=z&-z;z^=t;s=t.bit_length()-1
   k(t,t&n!=0,g,*W2,(s,),0,q)
  return q
 if y:return q
 cr=7 if g else 0
 for P,z in((h,1),(n,0)):
  D=((7,A),(9,B),(-7,B),(-9,A))
  D=D[:2]if z and g else D[2:]if z else D
  for S,K in D:
   T=((P&~K)<<S)&~o&F if S>0 else((P&~K)>>-S)&~o
   while T:
    x=T&-T;T^=x;t=x.bit_length()-1;q.append(((t-S,t),0,int(z and t>>3==cr)))
 return q
def y(a,b,c,d,g,v):
 f,t,n,k=v[0][0],v[0][-1],v[1],v[2];u=1<<f;z=1<<t
 if g:p,q,r,s=a,b,c,d
 else:p,q,r,s=c,d,a,b
 r&=~n;s&=~n
 if u&q:q=q&~u|z
 elif k:p&=~u;q|=z
 else:p=p&~u|z
 if g:return p,q,r,s
 return r,s,p,q
def e(a,b,c,d):
 s=100*(bc(a)-bc(c))+260*(bc(b)-bc(d))
 for r in range(8):s+=W[r]*bc(a>>8*r&255)-W[~r]*bc(c>>8*r&255)
 return s+3*(bc(b&G)-bc(d&G))
def q(a,b,c,d,g,l,h,n):
 global N;N+=1
 if N>O:raise X
 if n>=40:return 0
 s=e(a,b,c,d)
 if not g:s=-s
 r=m(a,b,c,d,g,True)
 if not r:
  if m(a,b,c,d,g):
   if s>=h:return s
   return max(s,l)
  return-I
 for v in r:
  A,B,C,D=y(a,b,c,d,g,v)
  s=-q(A,B,C,D,not g,-h,-l,0)
  if s>l:l=s
  if l>=h:break
 return l
def s(a,b,c,d,g,e,l,h,n,p):
 global N;N+=1
 if N>O:raise X
 if n>=40:return 0
 if e<=0:return q(a,b,c,d,g,l,h,n)
 z=a|(b<<64)|(c<<128)|(d<<192)|(g<<256)|n<<257
 t=T.get(z);u=t[3]if t and t[0]>=e else-1
 if t and t[0]>=e and(t[1]==0 or t[1]==1 and t[2]>=h or t[1]==2 and t[2]<=l):return t[2]
 r=m(a,b,c,d,g)
 if not r:return-I+p
 l0=l;w2=-I;v2=r[0]
 def o(v):
  f,t2=v[0][0],v[0][-1];z=f*64+t2;x=H[z]
  if z==u:x+=20000
  if v[1]:x+=10000+100*bc(v[1])
  if v[2]:x+=5000
  if K[p]==z or L[p]==z:x+=4000
  return x
 r.sort(key=o,reverse=True)
 for v in r:
  A,B,C,D=y(a,b,c,d,g,v)
  n2=0 if v[1] else n+1
  sc=0 if n2>=40 else-s(A,B,C,D,not g,e-1,-h,-l,n2,p+1)
  if sc>w2:w2=sc;v2=v
  if sc>l:l=sc
  if l>=h:
   if not v[1]:
    e2=v[0][0]*64+v[0][-1];L[p]=K[p];K[p]=e2;H[e2]+=e*e
   break
 if len(T)>4e5:T.clear()
 T[z]=(e,(l>=h)+2*(l<h and w2<=l0),w2,v2[0][0]*64+v2[0][-1])
 return w2
def h(a,b,c,d,g,n):
 global N
 r=m(a,b,c,d,g)
 if len(r)==1:return r[0]
 N=0;w2=r[0]
 for e in range(12):
  try:
   l=-I;v=w2
   for mv in r:
    A,B,C,D=y(a,b,c,d,g,mv)
    n2=0 if mv[1] else n+1
    sc=0 if n2>=40 else-s(A,B,C,D,not g,e,-I,-l,n2,1)
    if sc>l:l=sc;v=mv
   w2=v;r.remove(v);r.insert(0,v)
  except X:break
 return w2
while 1:
 g=f("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split();a2,b2,c2,d2=a(p[0]);bl=p[1]<"c";n=int(p[2])
  mv=h(a2,b2,c2,d2,bl,n)
  t="".join(chr(97+(x&7))+str((x>>3)+1)for x in mv[0])
  v=g["legal_moves"]
  if t not in v:t=v[0]
  g=f("/move",{"game":g["game"],"move":t})
