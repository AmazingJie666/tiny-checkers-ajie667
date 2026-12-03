import json as j,os,sys,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
B=10000
I=1000000
Q=99999
def S(i,d):
 r=i>>2;f=(i&3)*2+(r&1);a,b=((1,-1),(1,1),(-1,-1),(-1,1))[d];x=r+a;y=f+b
 return x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 else -1
D=[]
for i in range(32):
 t=[]
 for d in range(4):
  a=S(i,d);t.append((a,S(a,d) if a>=0 else -1))
 D.append(t)
PM=[];PK=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 PM.append(2*r+(2<=f<=5)+(r==0)*2)
 PK.append(7-int(max(abs(f-3.5),abs(r-3.5))*2))
QM=[PM[31-i] for i in range(32)]
def T(p,b):
 r=u.Request(U+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return j.load(x)
 except Exception as y:sys.exit(str(y))
def E(a,b,c,d):
 m=100*(a.bit_count()-c.bit_count())+175*(b.bit_count()-d.bit_count())
 s=m
 for x,t,g in((a,PM,1),(b,PK,1),(c,QM,-1),(d,PK,-1)):
  while x:
   y=x&-x;s+=g*t[y.bit_length()-1];x^=y
 return s+m*(24-(a|b|c|d).bit_count())//24
def C(a,b,c,d,e,s,p,t):
 o=[];k=(b>>s)&1
 for x in(range(4) if k else(range(2) if e==0 else range(2,4))):
  n,l=D[s][x]
  if n<0 or l<0 or not(c|d)>>n&1 or(a|b|c|d)>>l&1:continue
  if k:nm,nk=a,b&~(1<<s)|(1<<l);r=0
  else:
   r=(l>=28) if e==0 else(l<4)
   if r:nm,nk=a&~(1<<s),b|(1<<l)
   else:nm,nk=a&~(1<<s)|(1<<l),b
  if(c>>n)&1:ne,nf=c&~(1<<n),d
  else:ne,nf=c,d&~(1<<n)
  if r:o.append((p+(l,),t+(n,),1))
  else:
   z=C(nm,nk,ne,nf,e,l,p+(l,),t+(n,));o+=z if z else[(p+(l,),t+(n,),0)]
 return o
def G(a,b,c,d,e):
 o=a|b;z=o|c|d;v=[]
 x=o
 while x:
  y=x&-x;s=y.bit_length()-1;x^=y;v+=C(a,b,c,d,e,s,(s,),())
 if v:return v,[]
 q=[]
 x=o
 while x:
  y=x&-x;s=y.bit_length()-1;x^=y;k=(b>>s)&1
  for n in(range(4) if k else(range(2) if e==0 else range(2,4))):
   t,_=D[s][n]
   if t>=0 and not z>>t&1:
    q.append(((s,t),(),1 if not k and((e==0 and t>=28)or(e==1 and t<4))else 0))
 return[],q
def P(a,b,c,d,e,m):
 p,f,r=m;s=p[0];t=p[-1]
 if(b>>s)&1:b=b&~(1<<s)|(1<<t)
 elif r:a=a&~(1<<s);b=b|(1<<t)
 else:a=a&~(1<<s)|(1<<t)
 for x in f:
  if(c>>x)&1:c&=~(1<<x)
  else:d&=~(1<<x)
 return a,b,c,d
class A(Exception):pass
N=[0]
TT={}
K=[[None,None] for _ in range(128)]
H=[[[0]*32 for _ in range(32)] for _ in range(2)]
def R(a,b,c,d,e,g,h,i,j,k):
 N[0]+=1
 if N[0]>B:raise A
 if k>=40:return 0
 y=a|b<<32|c<<64|d<<96|e<<128|k<<129
 t=None
 if k<=30:
  v=TT.get(y)
  if v:
   t=v[3]
   if v[0]>=g:
    if v[1]==0:return v[2]
    if v[1]==1 and v[2]>h:h=v[2]
    elif v[1]==2 and v[2]<i:i=v[2]
    if h>=i:return v[2]
 v,w=G(a,b,c,d,e)
 if not v and not w:return-Q+j
 if g<=0:
  if not v:return E(a,b,c,d)
  m=v
 else:m=v+w
 def O(n):
  if n==t:return 1000000
  s=10000+sum(150 if(d>>c)&1 else 100 for c in n[1]) if n[1] else 0
  if n[2]:s+=2000
  if K[j][0]==n or K[j][1]==n:s+=5000
  return s+H[e][n[0][0]][n[0][1]]
 m.sort(key=O,reverse=1)
 s=-I;z=None;f=h
 for n in m:
  p,q,r,l=P(a,b,c,d,e,n)
  x=-R(r,l,p,q,1-e,g-1,-i,-h,j+1,0 if n[1] else k+1)
  if x>s:s=x;z=n
  if s>h:h=s
  if h>=i:
   if not n[1]:
    if K[j][0]!=n:K[j][1]=K[j][0];K[j][0]=n
    H[e][n[0][0]][n[0][1]]+=g*g
   break
 if k<=30 and abs(s)<90000:
  TT[y]=(g,0 if f<s<i else(1 if s>=i else 2),s,z)
 return s
def X(a,b,c,d,e,f):
 v,w=G(a,b,c,d,e);m=v if v else w
 if len(m)==1:return m[0]
 y=m[0];s={}
 for g in range(1,40):
  N[0]=0;m.sort(key=lambda n:-s.get(n,0))
  try:
   z=None;v2=-I;h=-I;n={}
   for o in m:
    p,q,r,l=P(a,b,c,d,e,o)
    x=-R(r,l,p,q,1-e,g-1,-I,-h,1,0 if o[1] else f+1)
    n[o]=x
    if x>v2:v2=x;z=o
    if v2>h:h=v2
   y=z;s=n
  except A:break
 return y
while 1:
 g=T("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split();a=b=c=d=0
  for i,ch in enumerate(p[0]):
   if ch=="b":a|=1<<i
   elif ch=="B":b|=1<<i
   elif ch=="w":c|=1<<i
   elif ch=="W":d|=1<<i
  e=0 if p[1]=="b" else 1;f=int(p[2])
  m=X(a,b,c,d,0,f) if e==0 else X(c,d,a,b,1,f)
  g=T("/move",{"game":g["game"],"move":''.join(chr(97+(x&3)*2+((x>>2)&1))+str((x>>2)+1) for x in m[0])})
