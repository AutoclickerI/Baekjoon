n,*l=open(0)
N=int(n)
G=int(l[N])
T=l[N+1:N+1+G]
A,B=map(int,l[N+1+G].split())
K=9*G+1
M=[K*[0]for _ in[0]*K]

for s in l[:N]:
    g,L=map(int,s.split())
    for h in range(G):
        M[(L-1)*G+g][h]+=T[g][h]=='Y'
    M[(L-1)*G+g][-1]+=1

for i in range(8*G):
    M[i][i+G]=1
M[-1][-1]=1

def matmul(a,b):
    return[[sum(i*j for i,j in zip(r,c))%600921647 for c in zip(*b)]for r in a]

P=Q=[G*[1]+(K-G)*[0]]
A-=1

while B:
    if A&1:
        P=matmul(P,M)
    if B&1:
        Q=matmul(Q,M)
    M=matmul(M,M)
    A//=2
    B//=2

print((Q[0][-1]-P[0][-1])%600921647)