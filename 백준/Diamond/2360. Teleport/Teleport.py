n,k,*r=map(int,open(0).read().split())
N=1<<n
for i in range(1,N):l=i&-i;t=k>>n-1;d=(l|(k^t-1)*2&N-1&-2*l)*(1-2*t);r+=d,;k+=d
print(N-1,*r)