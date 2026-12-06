def nx(c,v):
    o,*a=c
    if o=='SET':
        b=1<<ord(a[0])-65
        return int(a[2])-1,v&~b|b*int(a[1])
    if o=='TEST':
        return int(a[1+(v>>ord(a[0])-65&1)])-1,v
    return int(a[0])-1,v

def fair(X):
    for a in R:
        for g,q in G[a]:
            if g&1>X>>g&1:
                V={q}
                st=[q]
                while st:
                    for h,y in G[st.pop()]:
                        if X>>h&1:
                            continue
                        if h&1<(y==a):
                            return 1
                        if y not in V:
                            V.add(y)
                            st+=y,
    return 0

m,*L=[i.split()for i in open(0)]
a,b=map(int,m)
P=[c[1:]for c in L[:a]],[c[1:]for c in L[a:]]
G=[[]for _ in range(648)]
for s in range(648):
    i,j,v=s//72,s//8%9,s%8
    if i<a and j<b:
        for t,q,w in(0,i,72),(1,j,8):
            c=P[t][q]
            p,u=nx(c,v)
            G[s]+=(2*(c[0]=='CS')+t,s+(p-q)*w+u-v),
            if c[0]=='NCS':
                G[s]+=(4+t,s),

R={0}
st=[0]
while st:
    for _,y in G[st.pop()]:
        if y not in R:
            R.add(y)
            st+=y,

print('YN'[any(P[0][s//72][0]==P[1][s//8%9][0]=='CS'for s in R)]+'YN'[fair(44)or fair(28)]+'YN'[fair(40)or fair(20)])