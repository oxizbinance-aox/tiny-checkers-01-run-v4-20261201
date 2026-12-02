import os,json,http.client
D=0xAA55AA55AA55AA55
A=0x0101010101010101
J=0x8080808080808080
M=100000
P=(0,0,1,3,5,7,11,0)
O=(7,9,-7,-9)
T={}
K=[0]*512
Y=[0]*4096
N=[0]
class Z(Exception):pass
def l(b):
 while b:
  y=b&-b;yield y.bit_length()-1;b^=y
def r(p):
 s,y,n=p.split();m=[0]*4
 for i,c in enumerate(s):
  if c!='.':
   q=1<<(i*2+((i//4)&1));m['bBwW'.index(c)]|=q
 return m,y=='b',int(n)
def u(s,k,b,o,e):
 for d in O:
  if k or b^(d<0):
   x=s+2*d
   if 0<=x<64 and abs(x%8-s%8)==2 and e>>s+d&1 and not o>>x&1:yield x,s+d
def c(w,B,s,k,p,q,o):
 v=w[0]|w[1]|w[2]|w[3];t=2-2*B;e=w[2-t]|w[3-t];z=0
 for x,m in u(s,k,B,v,e):
  z=1;g=1<<m;y=1<<s;n=w[:];n[2-t]&=~g;n[3-t]&=~g
  if k:n[t+1]=n[t+1]&~y|1<<x
  else:
   n[t]&=~y
   if x>>3==7*B:o.append((p+(x,),q|g,1));continue
   n[t]|=1<<x
  c(n,B,x,k,p+(x,),q|g,o)
 if not z and len(p)>1:o.append((p,q,0))
def v(w,B):
 o=[];t=2-2*B
 for k_,b_ in ((0,w[t]),(1,w[t+1])):
  for s in l(b_):c(w,B,s,k_,(s,),0,o)
 return o
def q(w,B):
 o=[];t=2-2*B;x=w[0]|w[1]|w[2]|w[3]
 for b_,k_ in ((w[t],0),(w[t+1],1)):
  for s in l(b_):
   for d in O:
    if k_ or B^(d<0):
     y=s+d
     if 0<=y<64 and abs(y%8-s%8)==1 and not x>>y&1:o.append(((s,y),0,y>>3==7*B and not k_))
 return o
def g(w,B):
 d=v(w,B)
 if d:d.sort(key=lambda m:(-m[1].bit_count(),not m[2]))
 return d or q(w,B)
def a(w,B,m):
 x=w[:];p,y,z=m;t=2-2*B;x[2-t]&=~y;x[3-t]&=~y;s,e=p[0],p[-1];f=1<<s
 if x[t+1]>>s&1:x[t+1]=x[t+1]&~f|1<<e
 else:
  x[t]&=~f
  if z:x[t+1]|=1<<e
  else:x[t]|=1<<e
 return x
def f(m,k,o,B):
 h=((m&~A)<<7,(m&~J)<<9,(k&~A)<<7,(k&~J)<<9,(k&~J)>>7,(k&~A)>>9) if B else ((m&~J)>>7,(m&~A)>>9,(k&~J)>>7,(k&~A)>>9,(k&~A)<<7,(k&~J)<<9)
 return sum((t&~o&D).bit_count() for t in h)
def e(w,B):
 n,b,j,d=w;X=n.bit_count()-j.bit_count();V=b.bit_count()-d.bit_count();W=100*X+175*V;S=W
 for s in l(n):S+=P[s>>3]+(2<s%8<5)
 for s in l(j):S-=P[7-(s>>3)]+(2<s%8<5)
 for s in l(b):S+=3-max(abs(s%8-3.5),abs(s//8-3.5))
 for s in l(d):S-=3-max(abs(s%8-3.5),abs(s//8-3.5))
 S+=5*(n&85).bit_count()-5*(j>>56).bit_count()
 o=n|b|j|d;S+=3*(f(n,b,o,1)-f(j,d,o,0))
 t=(n|j).bit_count()+(b|d).bit_count()
 if t<=8:S+=W*(8-t)//6
 return S if B else -S
def s(w,B,D,A,C,p,n):
 N[0]+=1
 if N[0]>4500:raise Z
 if n>=40:return 0
 k=(*w,B,n);E=T.get(k);t=None
 if E and E[0]>=D:
  t=E[3]
  if E[1]==0:return E[2]
  if E[1]==1 and E[2]>A:A=E[2]
  if E[1]==2 and E[2]<C:C=E[2]
  if A>=C:return E[2]
 m=g(w,B)
 if not m:return -(M-p)
 if D<=0:
  S=e(w,B)
  if S>=C:return C
  A=max(A,S)
  d=[x for x in m if x[1]] or [x for x in m if x[2]]
  if not d:return A
  R=-M
  for x in d:
   z=-s(a(w,B,x),not B,0,-C,-A,p+1,0 if x[1] else n+1)
   if z>R:R=z
   if z>A:A=z
   if A>=C:break
  return R
 a0=A
 def o(x):
  y=x[0];j=y[0]*64+y[-1];S=1<<30 if y==t else 0
  if x[1]:S+=(1<<20)+1000*x[1].bit_count()+(500 if x[2] else 0)
  elif K[p*2]==j or K[p*2+1]==j:S+=1<<16
  else:S+=Y[j]
  return -S
 m.sort(key=o);R=-M;F=None
 for x in m:
  z=-s(a(w,B,x),not B,D-1,-C,-A,p+1,0 if x[1] else n+1)
  if z>R:R=z;F=x[0]
  if z>A:A=z
  if A>=C:
   if not x[1]:
    j=x[0][0]*64+x[0][-1]
    if K[p*2]!=j:K[p*2+1]=K[p*2];K[p*2]=j
    Y[j]+=D*D
   break
 T[k]=(D,(R<=a0)*2+(R>=C),R,F)
 return R
def h(w,B,n):
 m=g(w,B)
 if len(m)==1:return m[0]
 R=m[0]
 for D in range(1,12):
  N[0]=0
  try:
   z=[(-s(a(w,B,x),not B,D-1,-M,M,1,0 if x[1] else n+1),x) for x in m]
   z.sort(reverse=True);R=z[0][1];m=[x for _,x in z]
  except Z:break
 return R
def main():
 U=os.getenv("MAKEFUN_ENV_URL")
 H,I=U[7:].split(':')
 C=http.client.HTTPConnection(H,int(I),timeout=9)
 def t(A,B):
  C.request("POST",A,json.dumps(B),{"Content-Type":"application/json"})
  G=C.getresponse();return G.status,json.loads(G.read())
 while 1:
  _,G=t("/game",{})
  if G.get("status")=="done":break
  while G.get("status")=="your_move":
   L=G["legal_moves"]
   try:
    W=r(G["position"]);v=''.join(chr((x&7)+97)+str(x//8+1) for x in h(W[0],W[1],W[2])[0])
    if v not in L:v=L[0]
   except Exception:v=L[0]
   S,G=t("/move",{"game":G["game"],"move":v})
   if S>=400:S,G=t("/move",{"game":G["game"],"move":L[0]})
if __name__=="__main__":main()
