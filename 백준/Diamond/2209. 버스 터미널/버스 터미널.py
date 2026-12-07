N,*l=map(int,open(0).read().split())
*P,=zip(*[iter(l)]*2)
D=[[abs(x-X)+abs(y-Y)for X,Y in P]for x,y in P]
r=10**9
for i in range(N):
    da=D[i]
    O=sorted(range(N),key=lambda i:-da[i])[:-1]
    for j in range(i+1,N):
        d=da[j]
        if d>=r:continue
        db=D[j]
        b1=b2=0
        a1=10**9
        for u in O:
            b=db[u]
            if b>b2:
                a=da[u]
                t=a1+b2+d
                if a1+a>t:t=a1+a
                if t<r:r=t
                if b>b1:b2=b1;b1=b;a1=a
                else:b2=b
                if b1+b2>=r:break
        t=b1+b2
        if b1+d>t:t=b1+d
        if t<r:r=t
        t=a1+b2+d
        if t<r:r=t
print(r)