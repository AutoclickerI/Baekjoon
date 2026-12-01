s,e=map(int,input().split())
d=e-s or 1
d=d//abs(d)
for i in range(s,e+d,d):
    for j in 1,4,7:
        print(f'{i} * {j} = {i*j:2}   {i} * {j+1} = {i*j+i:2}   {i} * {j+2} = {i*j+2*i:2}')
    print()