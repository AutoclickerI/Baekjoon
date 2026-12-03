_,s=open(0)
print(sum('C'==i>'/'<j<':'for i,j in zip(s,s[1:])))