from math import*
T,W,H,D=map(int,input().split())
print((~W*~H*(T<2)+sum(comb(n+T-2,n)*(abs(x)+~W)*(y+~H)for x in range(-W,W+1)for y in range(x<1,H+1)if(n:=(g:=gcd(x,y))-~-T*ceil(D*g/hypot(x,y)))>=0))%10**9)