import sys
input=sys.stdin.readline

L,C,N=map(int,input().split())
tree=[0]*4*L
tree[1]=1
cnt=[0]*(C+1)
cnt[1]=L

def propagate(i):
    if tree[i]:
        tree[i<<1]=tree[i<<1|1]=tree[i]

def update_lazy(s,e,l,r,x,i=1):
    if e<=l or r<=s:
        return
    if l<=s and e<=r and tree[i]:
        cnt[tree[i]]-=e-s
        tree[i]=x
        return
    propagate(i)
    m=s+e>>1
    update_lazy(s,m,l,r,x,i<<1)
    update_lazy(m,e,l,r,x,i<<1|1)
    tree[i]=tree[i<<1]if tree[i<<1]==tree[i<<1|1]else 0

for _ in[0]*N:
    P,X,A,B=map(int,input().split())
    S=cnt[P]
    l,r=sorted(((A+S*S)%L,(A+(S+B)**2)%L))
    update_lazy(0,L,l,r+1,X)
    cnt[X]+=r+1-l
print(max(cnt))