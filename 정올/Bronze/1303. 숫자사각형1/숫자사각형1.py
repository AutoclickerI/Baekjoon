N,M=map(int,input().split())
i=0
while i<N*M:i+=1;print(i,end=' \n'[i%M<1])