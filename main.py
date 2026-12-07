import json,os,sys,urllib.request
E=os.environ["MAKEFUN_ENV_URL"]
RC=[(i//4,(i%4)*2+i//4%2) for i in range(32)]
def S(r,f):return r*4+(f-r%2)//2
N=[];J=[]
for i,(r,f) in enumerate(RC):
 n=[];j=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  if 0<=r+dr<8 and 0<=f+df<8:n.append((dr,S(r+dr,f+df)))
  if 0<=r+2*dr<8 and 0<=f+2*df<8:j.append((dr,S(r+dr,f+df),S(r+2*dr,f+2*df)))
 N.append(n);J.append(j)
JV=[[S((RC[a][0]+RC[z][0])//2,(RC[a][1]+RC[z][1])//2) if abs(RC[z][0]-RC[a][0])==2 else-1 for z in range(32)] for a in range(32)]
NM={chr(97+f)+str(r+1):S(r,f) for r in range(8) for f in range(8) if(r+f)%2==0}
SN=[chr(97+RC[i][1])+str(RC[i][0]+1) for i in range(32)]
M={".":0,"b":1,"B":2,"w":-1,"W":-2}
PM=[];PK=[]
for i,(r,f) in enumerate(RC):
 c=4 if 2<=r<=5 and 2<=f<=5 else 0
 PM.append(100+r*7+(6 if r==0 else 0)+c);PK.append(240+c)
EV=[[-PK[31-i] for i in range(32)],[-PM[31-i] for i in range(32)],[0]*32,PM,PK]
K=[[[],[]] for _ in range(40)]
H=[[0]*32 for _ in range(32)]
def mv(b,s):
 c=[];o=[];fw=s>0
 def rec(p,pa):
  x=0;kg=abs(b[p])==2
  for dr,ov,la in J[p]:
   if b[ov]*s<0 and not b[la] and(fw==(dr>0) or kg):
    x=1;v=b[ov];w=b[p];b[ov]=0;b[la]=w;b[p]=0
    if(s>0 and la//4==7)or(s<0 and la//4==0):b[la]=2*s;c.append(pa+[la])
    else:rec(la,pa+[la])
    b[ov]=v;b[la]=0;b[p]=w
  if not x and len(pa)>1:c.append(pa)
 for i,v in enumerate(b):
  if v*s>0:
   rec(i,[i])
   for dr,t in N[i]:
    if not b[t] and(fw==(dr>0) or abs(v)==2):o.append([i,t])
 return c or o
def do(b,m):
 v=b[m[0]];b[m[0]]=0;c=[]
 for a,z in zip(m,m[1:]):
  q=JV[a][z]
  if q>=0:c.append((q,b[q]));b[q]=0
 b[m[-1]]=2*(1 if v>0 else-1) if(v>0 and m[-1]//4==7)or(v<0 and m[-1]//4==0) else v
 return v,c
def un(b,m,v,c):
 b[m[-1]]=0
 for q,w in c:b[q]=w
 b[m[0]]=v
def ev(b,s):
 t=0
 for i,v in enumerate(b):
  if v:t+=EV[v+2][i]
 return t*s
T={};ND=0;BG=20000
class A(Exception):pass
def sr(b,s,d,a,be):
 global ND;ND+=1
 if ND>BG:raise A
 ms=mv(b,s)
 if not ms:return-9999-d
 if d<=0:
  if abs(RC[ms[0][1]][0]-RC[ms[0][0]][0])<2:return ev(b,s)
 k=None;e=None;tm=None
 if d>1:
  k=(bytes([v+2 for v in b]),s,d);e=T.get(k)
  if e:
   tm=e[3]
   if e[1]==0:return e[2]
   if e[1]==1:a=max(a,e[2])
   else:be=min(be,e[2])
   if a>=be:return e[2]
 def mk(m):
  v=0
  if m==tm:return-99999
  if d>0 and m in K[d]:return-50000
  for x,y in zip(m,m[1:]):
   q=JV[x][y]
   if q>=0:v+=100 if abs(b[q])==1 else 240
  if v:
   if(b[m[0]]>0 and RC[m[-1]][0]==7)or(b[m[0]]<0 and RC[m[-1]][0]==0):v+=50
   return-v
  return-H[m[0]][m[-1]]
 ms.sort(key=mk);bv=-10**9;bm=ms[0];al=a;oa=a
 for m in ms:
  v,c=do(b,m)
  x=-sr(b,-s,d-1,-be,-al)
  un(b,m,v,c)
  if x>bv:bv=x;bm=m
  if bv>al:al=bv
  if al>=be:
   if d>0 and JV[m[0]][m[1]]<0:
    if m!=K[d][0]:K[d][1]=K[d][0];K[d][0]=m
    H[m[0]][m[-1]]+=1<<d
   break
 if k:
  fl=2 if bv<=oa else 1 if bv>=be else 0
  T[k]=(d,fl,bv,bm)
 return bv
def best(b,s,legal):
 if len(legal)==1:return legal[0]
 ms=[[NM[m[i:i+2]] for i in range(0,len(m),2)] for m in legal]
 global ND;ND=0;bm=ms[0]
 try:
  for d in(2,3,4,5,6,7,8,9,10,12,14):
   v=-10**9;cur=None
   for m in ms:
    p,c=do(b,m)
    x=-sr(b,-s,d-1,-10**9,10**9)
    un(b,m,p,c)
    if x>v:v=x;cur=m
   bm=cur;ms.remove(cur);ms.insert(0,cur)
 except A:pass
 return "".join(SN[i] for i in bm)
def post(p,y):
 q=urllib.request.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p} {e.code}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  f=g["position"].split();b=[M[c] for c in f[0]];s=1 if f[1]=="b" else-1
  g=post("/move",{"game":g["game"],"move":best(b,s,g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print("done",file=sys.stderr)
