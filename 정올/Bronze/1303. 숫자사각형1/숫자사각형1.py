N,M=map(int,input().split())
i=0
while i<N*M:print(i:=i+1,end=' \n'[i%M<1])