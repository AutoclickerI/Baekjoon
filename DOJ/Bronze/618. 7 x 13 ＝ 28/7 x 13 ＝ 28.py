for i in[*open(0)][1:]:
    p,q=i.split()
    print(sum(int(p)*int(j)for j in q))