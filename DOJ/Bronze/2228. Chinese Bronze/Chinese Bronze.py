I=map(int,open(0).read().split()[1:])
for n in I:print(sum(k>=next(I)-next(I)for k in[next(I)]*n))