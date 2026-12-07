_,*l=open(0)
for i,j in zip(*[iter(l)]*2):
    N,R,*P=map(int,(i+j).split())
    for i in P:R=3*R+i>>2
    print(R)