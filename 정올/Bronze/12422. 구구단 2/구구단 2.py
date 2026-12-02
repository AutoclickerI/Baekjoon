while 1:
    s,e=map(int,input().split())
    if 1<s<10>e>1:break
    print('INPUT ERROR!')

d=e-s
d=d//(abs(d)or 1)or 1
for i in range(s,e+d,d):
    for j in range(1,10):
        print(i,'*',j,'=',i*j)
    print()