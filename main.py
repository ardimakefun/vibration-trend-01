import os,json
from math import log as G
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
def M(a):
 a=sorted(a);n=len(a);return a[n//2] if n%2 else(a[n//2-1]+a[n//2])/2
def C(t,v):
 n=len(v);s=sorted(v);c=sorted(x for x in v if x<=3*s[0]);p=list(zip(t,v))
 if len(c)>2:
  f=[c[0]]
  for x in c[1:]:
   if x/c[0]<=2:f.append(x)
   else:break
  if 2<len(f)<n-14:
   r=[x for x in v if x>f[-1]]
   if r and f[-1]<.5*M(r):
    q=[t[i] for i,x in enumerate(v) if x<=f[-1]];w=[u for j,u in enumerate(t) if v[j]>f[-1]]
    if q and w and(min(w)<max(q) and min(q)<max(w)or not(max(q)<min(w) and max(w)-min(w)>=14)):p=[(a,b)for a,b in zip(t,v)if b>f[-1]]
 if len(p)<15 or p[-1][0]-p[0][0]<14:return'insufficient_data',None
 T=[a for a,b in p];x=[G(b)for a,b in p];n=len(x);y=x[:15];b0=M(y);k=[z for z in y if abs(z-b0)<=.3];B=M(k);q=sorted(k);U=B+max(.12,q[3*len(q)//4]-q[len(q)//4] if len(q)>3 else 0)
 m=[M(x[max(0,i-1):min(n,i+2)])for i in range(n)];S=[];d=None
 for i in range(n):
  if x[i]>U:
   if d is None:d=[i,i]
   elif T[i]-T[d[1]]<=7:d[1]=i
   else:S.append(d);d=[i,i]
 if d is not None:S.append(d)
 S=[g for g in S if sum(1 for i in range(g[0],g[1]+1)if x[i]>U)>1]
 if not S:return'no_change',None
 P=lambda g:max(x[i]for i in range(g[0],g[1]+1))
 R=[g for g in S if g[1]>=n-3];N=[g for g in S if g not in R]
 if len(N)>1 and not R:
  e=sorted(P(g)for g in N)
  if e[-1]-e[0]<.3:return'no_change',None
 for a,b in S:
  w=x[a:b+1]
  if b<n-3 and sum(1 for z in w if z<=U)>.5*len(w):continue
  K=P((a,b));h=B+.5*(K-B);H=[T[i]for i in range(a,b+1)if x[i]>h];j=(H[-1]-H[0])if len(H)>1 else 0
  if b<n-3 and j<1.5 and sum(1 for i in range(a,b+1)if x[i]>K-.15)<4:continue
  H2=B+.5*max(K-B,.3);h3=None
  for W in(10,3):
   for j in range(a,n):
    if m[j]>H2:
     z=x[j:j+W]if j+W<=n else x[j:]
     if len(z)>2 and M(z)>H2:h3=j;break
   if h3 is not None:break
  if h3 is None:h3=a
  l=-1;j=h3
  while j>=0:
   if m[j]<=U:l=j;break
   j-=1
  o=l+1
  if o>=n:o=n-1
  o=max(o,a-1);A=T[o]
  if h3-o>1:
   X=T[o:h3+1];Y=m[o:h3+1];X1=sum(X)/len(X);Y1=sum(Y)/len(Y);V=sum((z-X1)**2 for z in X);W2=sum((z-X1)*(y-Y1)for z,y in zip(X,Y));s2=W2/V if V else 0
   if s2>.005:
    E=T[o]-(m[o]-B)/s2;E=max(T[o]-14,min(T[o],E));A=.5*(T[o]+E)
  if o<6 or T[o-1]-T[0]<10:return'insufficient_data',None
  if n-o<7 or T[-1]-T[o]<14:return'insufficient_data',None
  Q=x[o:];P1=M(x[a:b+1]);z=Q[3*len(Q)//4:];P2=M(z)if z else Q[-1]
  if P1-B>.2 and P2-B<.5*(P1-B):return'spike_recovery',A
  if sum(1 for z in Q if z>U)<.4*len(Q):return'no_change',None
  Z=T[o:];e=len(Q);Y1=sum(Z);Y2=sum(Q);Y3=sum(z*z for z in Z);Y4=sum(z*y for z,y in zip(Z,Q));D=e*Y3-Y1*Y1;S2=(e*Y4-Y1*Y2)/D if D else 0;h=len(Q)//2;H1=M(Q[:h])if h else Q[0];H3=M(Q[h:])if h else Q[-1]
  if S2*(Z[-1]-Z[0])>.25 and H3-H1>.15:return'sustained_rise',A
  return'step_stable',A
 return'no_change',None
for f in os.listdir(I):
 if f.endswith('.in'):
  d=json.load(open(os.path.join(I,f)));L,o=C(d['timestamps'],d['values'])
  json.dump({'label':L,'onset_time':o},open(os.path.join(O,f[:-3]+'.out'),'w'))
