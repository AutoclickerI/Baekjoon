def chk(n):
    return 0<int(n)<13
f=1
for i in[*open(0)][1:]:
    f&=chk(i[:2])&chk(i[8:10])
print(f*'check the time again'or'KHU Library')