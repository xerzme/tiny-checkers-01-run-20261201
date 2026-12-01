import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
R=(1,1,-1,-1);F=(-1,1,-1,1)
Z=[tuple((m,l)for d in range(4)for a,b in[(r+R[d],f+F[d])]for m in[a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 else-1]for c,e in[(a+R[d],b+F[d])]for l in[c*4+(e-c%2)//2 if 0<=c<8 and 0<=e<8 else-1])for s in range(32)for r,f in[(s//4,(s%4)*2+s//4%2)]]
V=((0,1),(2,3),range(4))
P=(-2,8,5,8,1,1,1,-1,1,7,7,3,6,10,10,4,8,14,14,10,15,19,19,13,20,22,22,22,0,0,0,-2)
def G(b,w,k,z):
 u,t=(b,w)if z==0 else(w,b);o=b|w;M=[]
 def jp(a,s,g,oc,tm,tk):
  f=0
  for d in V[2 if g else z]:
   m,l=Z[s][d]
   if l<0 or oc>>l&1 or not tm>>m&1:continue
   f=1;v=tk|1<<m
   if not g and(l>=28 if z==0 else l<4):M.append((a|l<<5|1024,v))
   else:jp(a,l,g,oc&~(1<<m),tm&~(1<<m),v)
  if not f and tk:M.append((a|s<<5,tk))
 p=u
 while p:
  q=(p&-p).bit_length()-1;p&=p-1;jp(q,q,k>>q&1,o&~(1<<q),t,0)
 if M:return M
 p=u
 while p:
  q=(p&-p).bit_length()-1;p&=p-1;g=k>>q&1
  for d in V[2 if g else z]:
   m,n=Z[q][d]
   if m>=0 and not o>>m&1:M.append((q|m<<5|(1024 if not g and(m>=28 if z==0 else m<4)else 0),0))
 return M
def E(b,w,k,z):
 n=b.bit_count()+w.bit_count();v=150+(24-n)*7;s=0;t=0
 for m,sg in((b,1),(w,-1)):
  while m:
   q=(m&-m).bit_length()-1;m&=m-1;r=q if sg>0 else 31-q
   if k>>q&1:s+=sg*(v+3*(min((r%4)*2+r//4%2,7-((r%4)*2+r//4%2))+min(r//4,7-r//4))-6);t+=sg*v
   else:s+=sg*(100+P[r]);t+=sg*100
 s+=t*(24-n)//96
 return s if z==0 else-s
def K(b,w,k,z,m,c,q):
 f=m&31;t=m>>5&31
 if z==0:b=b^(1<<f)|(1<<t);w&=~c
 else:w=w^(1<<f)|(1<<t);b&=~c
 x=k&~c
 if k>>f&1:
  if f!=t:x^=(1<<f)|(1<<t)
 elif m&1024:x|=1<<t
 return b,w,x,0 if c else q+1
def D(p):
 s,z,q=p.split();b=w=k=0
 for i,ch in enumerate(s):
  if ch!='.':
   if ch<'a':k|=1<<i
   if ch in'bB':b|=1<<i
   else:w|=1<<i
 return b,w,k,0 if z=='b' else 1,int(q)
def Y(n):
 r=int(n[1])-1;return r*4+((ord(n[0])-97)-r%2)//2
def X(mc,lg):
 m,c=mc;f=m&31;t=m>>5&31;n=c.bit_count()
 for s in lg:
  q=[s[i:i+2]for i in range(0,len(s),2)]
  if Y(q[0])==f and Y(q[-1])==t and sum(abs(int(a[1])-int(b[1]))==2 for a,b in zip(q,q[1:]))==n:return s
 return lg[0]
N=0;B=10000;T={};R=[0]*512
def F(b,w,k,z,q,p,d,a,e):
 global N
 N+=1
 if N>=B:raise StopIteration
 if q>=40:return 0
 M=G(b,w,k,z)
 if not M:return-99999+p
 if d<=0 and not M[0][1]:return E(b,w,k,z)
 y=(b,w,k,z,q);g=T.get(y);tm=-1;tc=0
 if g:
  tm,tc=g[3],g[4]
  if g[0]>=d:
   s=g[1]
   if s>9e4:s-=p
   elif s<-9e4:s+=p
   if g[2]==1:return s
   if g[2]==2 and s>=e:return s
   if g[2]==3 and s<=a:return s
 def o(x):
  m,c=x
  if m==tm and c==tc:return 1<<28
  if c:return(1<<26)+c.bit_count()*16+(1024 if m&1024 else 0)
  if m&1024:return 1<<25
  if m in R[p*2:p*2+2]:return 1<<24
  return 0
 M.sort(key=o,reverse=True)
 bs=-1e5;bm,bc=M[0];a0=a
 for m,c in M:
  b2,w2,k2,q2=K(b,w,k,z,m,c,q)
  s=-F(b2,w2,k2,z^1,q2,p+1,d-1,-e,-a)
  if s>bs:bs=s;bm=m;bc=c
  if s>a:a=s
  if a>=e:
   if not c and not m&1024:
    if R[p*2]!=m:R[p*2+1]=R[p*2];R[p*2]=m
   break
 fl=3 if bs<=a0 else 2 if bs>=e else 1
 v=bs+p if bs>9e4 else bs-p if bs<-9e4 else bs
 if len(T)>200000:T.clear()
 T[y]=(d,v,fl,bm,bc)
 return bs
def C(b,w,k,z,q,lg):
 global N
 M=G(b,w,k,z)
 if len(M)==1:return X(M[0],lg)
 N=0;O=M;bs=O[0]
 for d in range(1,15):
  try:
   S=[]
   for m,c in O:
    b2,w2,k2,q2=K(b,w,k,z,m,c,q)
    s=-F(b2,w2,k2,z^1,q2,1,d-1,-1e5,1e5)
    S.append((s,m,c))
   S.sort(reverse=True);O=[x[1:]for x in S];bs=O[0]
  except StopIteration:break
 return X(bs,lg)
def W(a,o):
 r=u.Request(U+a,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except u.HTTPError:return{"e":0}
if __name__=="__main__":
 while 1:
  g=W("/game",{})
  if g.get("status")=="done"or"e"in g:break
  while g.get("status")=="your_move":
   mv=C(*D(g["position"]),g["legal_moves"])
   h=W("/move",{"game":g["game"],"move":mv})
   if"e"in h:
    for mv2 in g["legal_moves"]:
     if mv2==mv:continue
     h=W("/move",{"game":g["game"],"move":mv2})
     if"e"not in h:break
    if"e"in h:
     W("/resign",{"game":g["game"]});break
   g=h
