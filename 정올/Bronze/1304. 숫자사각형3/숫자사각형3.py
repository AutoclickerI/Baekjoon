N=int(input())
for i in zip(*zip(*[iter(range(1,N*N+1))]*N)):print(*i)