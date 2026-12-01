import os,json,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
A=[0,3,6,10,15,21,28,0]
EV=0x0f0f0f0f;OD=EV<<4;FA=0x01010101;FH=FA<<7
VB=[100+A[i>>2]for i in range(32)]
VW=[100+A[7-i//4]for i in range(32)]
N=0;TT={}
class X(Exception):pass
def st(b,d):
 s=(5,4,-3,-4)[d];o=b&OD;e=b&EV
 if d%2==0:o&=~FH
 else:e&=~FA
 return((o<<s if s>0 else o>>-s)|(e<<(s-1)if s>1 else e>>1-s))&0xffffffff
def jp(om,ok,em,ek,sd,ds,en,oc,pa,cp,kg,out):
 q=1<<pa[-1]
 for d in ds:
  a=st(q,d)&en
  while a:
   j=a&-a;a-=j
   l=st(j,d)&~oc
   while l:
    t=l&-l;l-=t;s=t.bit_length()-1
    cr=not kg and(s>27 if sd==0 else s<4)
    n=pa+(s,);c=cp|j
    if cr:out.append((n,c));continue
    em2,ek2=(em&~j,ek)if j&em else(em,ek&~j)
    om2,ok2=(om,ok&~q|t)if kg else(om&~q|t,ok)
    n0=len(out);jp(om2,ok2,em2,ek2,sd,ds,en&~j,(oc&~j&~q)|t,n,c,kg,out)
    if len(out)==n0:out.append((n,c))
def gen(bm,bk,wm,wk,sd):
 if sd==0:om,ok,em,ek=bm,bk,wm,wk
 else:om,ok,em,ek=wm,wk,bm,bk
 oc=bm|bk|wm|wk;en=em|ek;out=[];p=om|ok
 while p:
  q=p&-p;p-=q
  ds=(0,1,2,3)if q&ok else((0,1)if sd==0 else(2,3))
  jp(om,ok,em,ek,sd,ds,en,oc,(q.bit_length()-1,),0,q&ok,out)
 if out:return out
 p=om|ok
 while p:
  q=p&-p;p-=q
  ds=(0,1,2,3)if q&ok else((0,1)if sd==0 else(2,3))
  for d in ds:
   t=st(q,d)&~oc
   while t:
    r=t&-t;t-=r;out.append(((q.bit_length()-1,r.bit_length()-1),0))
 return out
def ap(bm,bk,wm,wk,sd,mv):
 p,c=mv
 if sd==0:om,ok,em,ek=bm,bk,wm,wk
 else:om,ok,em,ek=wm,wk,bm,bk
 f=1<<p[0];t=1<<p[-1];k=ok&f
 if k:ok=ok&~f|t
 elif(sd==0 and p[-1]>27)or(sd==1 and p[-1]<4):ok|=t;om&=~f
 else:om=om&~f|t
 em&=~c;ek&=~c
 return(om,ok,em,ek)if sd==0 else(em,ek,om,ok)
def ev(bm,bk,wm,wk,sd):
 s=300*(bk.bit_count()-wk.bit_count());b=bm
 while b:
  q=b&-b;b-=q;s+=VB[q.bit_length()-1]
 b=wm
 while b:
  q=b&-b;b-=q;s-=VW[q.bit_length()-1]
 return s if sd==0 else-s
def sr(bm,bk,wm,wk,sd,d,al,be,pl):
 global N;N+=1
 if N>16e3:raise X
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return pl-1e5
 if d<=0:return qs(bm,bk,wm,wk,sd,al,be,pl)
 k=(bm,bk,wm,wk,sd);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=al:return e[2]
  if e[1]==1:al=max(al,e[2])
  else:be=min(be,e[2])
 ms.sort(key=lambda m:-len(m[0]))
 if e and e[3]in ms:ms.remove(e[3]);ms.insert(0,e[3])
 a0=al;bs=-1e9;bv=None
 for i,m in enumerate(ms):
  nb=ap(bm,bk,wm,wk,sd,m)
  if i:
   v=-sr(*nb,1-sd,d-1,-al-1,-al,pl+1)
   if al<v<be:v=-sr(*nb,1-sd,d-1,-be,-al,pl+1)
  else:v=-sr(*nb,1-sd,d-1,-be,-al,pl+1)
  if v>bs:bs=v;bv=m
  if v>al:al=v
  if al>=be:break
 TT[k]=(d,2 if bs<=a0 else 1 if bs>=be else 0,bs,bv)
 if len(TT)>3e5:TT.clear()
 return bs
def qs(bm,bk,wm,wk,sd,al,be,pl):
 global N;N+=1
 if N>16e3:raise X
 ms=gen(bm,bk,wm,wk,sd)
 if not ms:return pl-1e5
 s=ev(bm,bk,wm,wk,sd)
 if s>=be:return s
 if s>al:al=s
 if len(ms[0][0])<3:return al
 ms.sort(key=lambda m:-len(m[0]))
 for m in ms:
  v=-qs(*ap(bm,bk,wm,wk,sd,m),1-sd,-be,-al,pl+1)
  if v>al:al=v
  if al>=be:break
 return al
def rt(bm,bk,wm,wk,sd,lg):
 global N;N=0;best=lg[0];d=1
 while d<64:
  try:
   cb=None;cv=-1e9
   for p in lg:
    c=0
    for a,b in zip(p,p[1:]):
     if abs(a//4-b//4)==2:
      ra=a>>2;ca=(a&3)*2+(ra&1);rb=b>>2;cc=(b&3)*2+(rb&1);rm=(ra+rb)//2;cm=(ca+cc)//2;c|=1<<(rm*4+((cm-(rm&1))>>1))
    v=-sr(*ap(bm,bk,wm,wk,sd,(p,c)),1-sd,d-1,-1e9,1e9,1)
    if v>cv:cv=v;cb=p
   best=cb;d+=1
  except X:break
 return best
def post(p,b):return json.load(u.urlopen(u.Request(U+p,data=json.dumps(b).encode())))
def sq(s):r=int(s[1])-1;return r*4+((ord(s[0])-97-(r&1))>>1)
def nm(i):r=i>>2;return'%c%d'%(97+(i&3)*2+(r&1),r+1)
def ps(p):
 B=[0]*4
 for i,ch in enumerate(p[:32]):
  if ch!='.':B['bBwW'.index(ch)]|=1<<i
 return B[0],B[1],B[2],B[3],0 if p[33]=='b'else 1
def main():
 while 1:
  g=post('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   bm,bk,wm,wk,sd=ps(g['position'])
   lg=[tuple(sq(m[i:i+2])for i in range(0,len(m),2))for m in g['legal_moves']]
   mv=rt(bm,bk,wm,wk,sd,lg)
   g=post('/move',{'game':g['game'],'move':''.join(nm(s)for s in mv)})
main()
