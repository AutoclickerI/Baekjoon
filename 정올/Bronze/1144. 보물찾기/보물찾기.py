x,y,s=input().split()
L,D,R,U=map(s.count,'LDRU')
print(int(x)+R-L,int(y)+U-D)