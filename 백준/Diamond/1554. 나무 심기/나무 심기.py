from math import*
T,W,H,D=map(int,input().split())
A=[0]*501
for x in range(W+1):
 for y in range(H+1):
  if g:=gcd(x,y):
   n=g+~-T*~isqrt((D*D*g*g-1)//(x*x+y*y))
   if n>=0:A[n]+=(x+~W)*(y+~H)<<(x>0<y)
print(~W*~H%10**9if T<2 else sum(a*comb(n+T-2,T-2)for n,a in enumerate(A))%10**9)