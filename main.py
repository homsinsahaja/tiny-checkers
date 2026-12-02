import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
S=[-1]*128;J=[-1]*128;M=[0]*32;K=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);v=(0,1,3,6,10,15,22,0)[r]
 if 2<=r<=5 and 2<=f<=5:v+=4
 if f==0 or f==7:v-=2
 if r==0:v+=8 if f in(2,6)else 4 if f==4 else 0
 M[q]=v;K[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
def jp(sq,oc,th,tk,fr,kg,sd,v):
 a=0
 for d in range(0 if kg else 2*sd,4 if kg else 2*sd+2):
  l=J[sq*4+d]
  if l<0 or oc>>l&1:continue
  m=S[sq*4+d]
  if not th>>m&1:continue
  a=1;n=tk|1<<m
  if not kg and(l>27 if sd==0 else l<4):v.append(fr|l<<5|1<<10|n<<11)
  else:jp(l,oc&~(1<<m),th&~(1<<m),n,fr,kg,sd,v)
 if not a and tk:v.append(fr|sq<<5|tk<<11)
def gn(B,W,G,sd):
 u=B if sd==0 else W;t=W if sd==0 else B;o=B|W;v=[];w=[];p=u
 while p:
  l=p&-p;q=l.bit_length()-1;p^=l;kg=G>>q&1
  jp(q,o,t,0,q,kg,sd,v)
  for d in range(0 if kg else 2*sd,4 if kg else 2*sd+2):
   t2=S[q*4+d]
   if t2>=0 and not o>>t2&1:w.append(q|t2<<5|(1<<10 if not kg and(t2>27 if sd==0 else t2<4)else 0))
 return v if v else w
def ev(B,W,G,sd,nm):
 s=0;mt=0;n=0;b=B
 while b:
  l=b&-b;q=l.bit_length()-1;b^=l;n+=1;k=G>>q&1
  s+=175+K[q] if k else 100+M[q];mt+=175 if k else 100
 w=W
 while w:
  l=w&-w;q=l.bit_length()-1;w^=l;n+=1;k=G>>q&1
  s-=175+K[31-q] if k else 100+M[31-q];mt-=175 if k else 100
 s+=mt*(24-n)//96+4*nm
 return s if sd==0 else -s
def mk(B,W,G,sd,m):
 f=m&31;t=(m>>5)&31;c=m>>11;cr=(m>>10)&1
 if sd==0:B2=B^(1<<f|1<<t);W2=W&~c
 else:W2=W^(1<<f|1<<t);B2=B&~c
 G2=G&~c
 if G>>f&1:G2^=1<<f|1<<t
 elif cr:G2|=1<<t
 return B2,W2,G2,c
TT={};KI=[[0,0] for _ in range(256)];HI=[0]*2048;ND=[0];LM=14000
AB=Exception
def sr(B,W,G,sd,d,a,b,pl,q):
 ND[0]+=1
 if ND[0]>=LM:raise AB
 if q>=40:return 0
 ms=gn(B,W,G,sd)
 if not ms:return -100000+pl
 if d<=0 and not ms[0]>>11:return ev(B,W,G,sd,len(ms))
 k=(B,W,G,sd,q);e=TT.get(k);tm=-1
 if e:
  if e[0]>=d:
   s=e[1]
   if s>90000:s-=pl
   elif s<-90000:s+=pl
   if e[2]==1 or(e[2]==2 and s>=b)or(e[2]==3 and s<=a):return s
  tm=e[3]
 if d==1 and not ms[0]>>11:
  v=ev(B,W,G,sd,len(ms))
  if v+150<a:return v
 def ky(m):
  c=m>>11;v=(m>>10)&1
  if m==tm:return 999999
  if c:return c.bit_count()*400+(c&G).bit_count()*200+v*100
  if v:return 400000
  if m==KI[pl][0]:return 300000
  if m==KI[pl][1]:return 200000
  return HI[sd*1024+(m&31)*32+((m>>5)&31)]
 len(ms)>1 and ms.sort(key=ky,reverse=True)
 a0=a;bs=-100001;bm=ms[0]
 for m in ms:
  B2,W2,G2,c=mk(B,W,G,sd,m)
  s=-sr(B2,W2,G2,sd^1,d-1,-b,-a,pl+1,0 if c else q+1)
  if s>bs:bs=s;bm=m
  if s>a:a=s
  if a>=b:
   if not c and not(m>>10)&1:
    if KI[pl][0]!=m:KI[pl][1]=KI[pl][0];KI[pl][0]=m
    HI[sd*1024+(m&31)*32+((m>>5)&31)]+=d*d+1
   break
 s=bs
 if s>90000:s+=pl
 elif s<-90000:s-=pl
 TT[k]=(d,s,3 if bs<=a0 else 2 if bs>=b else 1,bm)
 return bs
def rt(B,W,G,sd,q):
 ms=gn(B,W,G,sd)
 if len(ms)==1:return ms[0]
 if len(TT)>150000:TT.clear()
 ND[0]=0;bst=ms[0];sc=[0]*len(ms)
 try:
  for d in range(1,13):
   a=-100001
   for ii in sorted(range(len(ms)),key=lambda i:-sc[i]):
    B2,W2,G2,c=mk(B,W,G,sd,ms[ii])
    s=-sr(B2,W2,G2,sd^1,d-1,-100001,-a,1,0 if c else q+1)
    sc[ii]=s
    if s>a:a=s
   bi=max(range(len(ms)),key=lambda i:sc[i]);bst=ms[bi]
   if sc[bi]>99000:break
 except AB:pass
 return bst
def nm(x):return F[(x&3)*2+((x>>2)&1)]+str((x>>2)+1)
def post(p,b):
 with u.urlopen(U+p,json.dumps(b).encode())as x:return json.load(x)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  s=g["position"].split();B=W=G=0
  for i,ch in enumerate(s[0]):
   if ch=="b":B|=1<<i
   elif ch=="B":B|=1<<i;G|=1<<i
   elif ch=="w":W|=1<<i
   elif ch=="W":W|=1<<i;G|=1<<i
  sd=0 if s[1]=="b" else 1;q=int(s[2])
  m=rt(B,W,G,sd,q);f=m&31;t=(m>>5)&31;j=(m>>11).bit_count() or 1
  a=nm(f);b=nm(t);L=g["legal_moves"]
  mv=[x for x in L if x[:2]==a and x[-2:]==b and len(x)==2+2*j]
  g=post("/move",{"game":g["game"],"move":mv[0] if mv else L[0]})
