A,B=map(int,input().split())
d=B-A
d=d//(abs(d)or 1)or 1
for i in range(A,B+d,d):
    for j in range(1,10):
        print(i,'*',j,'=',i*j)
    print()