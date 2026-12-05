import sys
sys.setrecursionlimit(10**5)

s,*g=open(0)
R,S=map(int,s.split())
G=[*''.join(i.strip()for i in g)]
N=R*S

edges=[[]for _ in[0]*4*N]
W=[-1]*2*N

def sweep(c,d):
    k=-1
    for p in c:
        if G[p]=='#':k=-1
        elif G[p]=='T':
            if k>=0:edges[k]+=k^1,
            k=4*p+d
        elif k>=0:W[2*p+d//2]=k

for i in range(R):
    c=range(i*S,i*S+S)
    sweep(c,0);sweep(c[::-1],1)
for j in range(S):
    c=range(j,N,S)
    sweep(c,2);sweep(c[::-1],3)

for p in range(N):
    if G[p]=='n':
        h,v=W[2*p:2*p+2]
        if h<0:h=v
        if v<0:v=h
        edges[h^1]+=v,
        edges[v^1]+=h,

stack=[]
res=[]

order=[0]*4*N
finished=[0]*4*N
cnt=0
def scc(n):
    global cnt
    cnt+=1
    low=order[n]=cnt
    stack.append(n)
    for e in edges[n]:
        if order[e]<1:
            low=min(low,scc(e))
        elif finished[e]<1:
            low=min(low,order[e])
    if low==order[n]:
        c=[]
        v=-1
        while n!=v:
            v=stack.pop()
            c+=v,
            finished[v]=1
        res.append(c)
    return low

for i in range(4*N):
    if order[i]<1:
        scc(i)

scc_num=[0]*4*N

for i,t in enumerate(res):
    for v in t:
        scc_num[v]=i

for p in range(N):
    if G[p]=='T':
        G[p]='4312'[(scc_num[4*p]<scc_num[4*p+1])+2*(scc_num[4*p+2]<scc_num[4*p+3])]

for i in range(R):
    print(*G[i*S:i*S+S],sep='')