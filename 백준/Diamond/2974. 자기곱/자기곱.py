from functools import*
F=cache(lambda x,p,m=10**17,s=0:p<x+2and(m<p<2)+sum(F(min(x-d*m,m-1),p//e,m//10,d>0)for d in range(s,10)if p%(e:=d or 1)<1))
a,b=map(int,input().split())
P={1}
for d in[2,3,5,7]*29:P|={p*d for p in P if p<b}
print(sum(F(b//p,p)-F(~-a//p,p)for p in P))