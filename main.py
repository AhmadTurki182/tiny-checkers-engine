import json,os,urllib.request as U
E=os.environ['MAKEFUN_ENV_URL']
F='abcdefgh'
def nm(i):return F[(i&3)*2+((i>>2)&1)]+str((i>>2)+1)
def ix(s):return (ord(s[1])-49)*4+((ord(s[0])-97)>>1)
S=[[]for _ in range(32)];J=[[]for _ in range(32)];MD={}
for i in range(32):
 r,f=i>>2,(i&3)*2+((i>>2)&1)
 for dr in(-1,1):
  for df in(-1,1):
   a,b=r+dr,f+df
   if 0<=a<8 and 0<=b<8:
    S[i].append(a*4+(b>>1))
    c,d=r+2*dr,f+2*df
    if 0<=c<8 and 0<=d<8:J[i].append((a*4+(b>>1),c*4+(d>>1)));MD[i,c*4+(d>>1)]=a*4+(b>>1)
P=tuple(6*(i>>2)+3-abs(2*((i&3)*2+((i>>2)&1))-7)//2 for i in range(32))
K=tuple(3-abs(2*((i&3)*2+((i>>2)&1))-7)//2+3-abs(2*(i>>2)-7)//2 for i in range(32))
KI=[[None,None]for _ in range(12)]
H={}
def cp(b,i,s,p,out):
 k=b[i];f=False
 for a,t in J[i]:
  if k==1 and t<i or k==3 and t>i:continue
  q=b[a]
  if q and (q-1)//2!=s and b[t]==0:
   f=True
   d=b[:];d[i]=0;d[a]=0
   z=2 if k==1 and t>>2==7 else(4 if k==3 and t>>2==0 else k)
   d[t]=z
   if z!=k:out.append(p+(t,))
   elif not cp(d,t,s,p+(t,),out):out.append(p+(t,))
 return f
def gn(b,s):
 c=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:cp(b,i,s,(i,),c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==s:
   for t in S[i]:
    if b[t]==0 and (p%2==0 or (s==0 and t>i) or (s==1 and t<i)):m.append((i,t))
 return m
def ap(b,p):
 d=b[:]
 for a,t in zip(p,p[1:]):
  q=d[a];d[a]=0
  e=MD.get((a,t))
  if e is not None:d[e]=0
  d[t]=q
 if q==1 and p[-1]>>2==7:d[p[-1]]=2
 if q==3 and p[-1]>>2==0:d[p[-1]]=4
 return d
def ev(b,s):
 v=0
 for i,p in enumerate(b):
  if p==1:v+=100+P[i]
  elif p==2:v+=165+K[i]
  elif p==3:v-=100+P[31-i]
  elif p==4:v-=165+K[31-i]
 return v if s==0 else -v
N=50000
n=[0]
T={}
class O(Exception):pass
def od(ms,b,bv,d):
 return sorted(ms,key=lambda m:-((100000 if m==bv else 0)+(1000+(100 if b[MD[m[0],m[1]]]%2 else 165) if (m[0],m[1]) in MD else(500 if m==KI[d][0] else 400 if m==KI[d][1] else H.get(m,0)))))
def q(b,s,a,bb):
 n[0]+=1
 if n[0]>N:raise O
 v=ev(b,s)
 if v>=bb:return v
 if v>a:a=v
 ms=gn(b,s)
 if not ms:return -9999
 if abs((ms[0][1]>>2)-(ms[0][0]>>2))!=2:return a
 for m in od(ms,b,None,0):
  v=-q(ap(b,m),1-s,-bb,-a)
  if v>a:a=v
  if a>=bb:break
 return a
def ab(b,s,d,a,bb):
 n[0]+=1
 if n[0]>N:raise O
 if d==0:return q(b,s,a,bb)
 k=(bytes(b),s);e=T.get(k);bm=None
 if e and e[3]>=d:
  v,fl,bm=e[0],e[1],e[2]
  if fl==0:return v
  if fl==1:a=max(a,v)
  elif fl==2:bb=min(bb,v)
  if a>=bb:return v
 elif e:bm=e[2]
 ms=gn(b,s)
 if not ms:return -9999
 al=a;best=-99999;bv=None
 for i,m in enumerate(od(ms,b,bm,d)):
  c=ap(b,m);z=MD.get((m[0],m[1]))
  v=-ab(c,1-s,d-1,-bb,-a)
  if v>best:best=v;bv=m
  if best>a:a=best
  if a>=bb:
   if z is None:KI[d]=[m,KI[d][0]];H[m]=H.get(m,0)+d*d
   break
 fl=2 if best<=al else(1 if best>=bb else 0)
 if not e or d>=e[3]:T[k]=(best,fl,bv,d)
 return best
def rt(b,s,leg):
 ps=[tuple(ix(x[i:i+2]) for i in range(0,len(x),2)) for x in leg]
 best=ps[0];n[0]=0;T.clear()
 for d in range(1,10):
  try:
   sc=sorted([(-ab(ap(b,m),1-s,d-1,-99999,99999),m) for m in ps],reverse=True)
   best=sc[0][1];ps=[m for _,m in sc]
  except O:break
 return best
def post(p,o):
 r=U.Request(E+p,data=json.dumps(o).encode(),headers={'content-type':'application/json'})
 return json.load(U.urlopen(r))
def ch(g):
 leg=g['legal_moves']
 if len(leg)==1:return leg[0]
 f=g['position'].split();b=[0]*32
 for i,c in enumerate(f[0]):b[i]='.bBwW'.index(c)
 s=0 if f[1]=='b' else 1
 try:m=rt(b,s,leg)
 except Exception:return leg[0]
 return ''.join(nm(x) for x in m)
while True:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=post('/move',{'game':g['game'],'move':ch(g)})
