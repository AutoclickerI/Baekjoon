input=open(0).readline

w=[(2,28,21,14),
   (30,31,6,23),
   (8,13,20,19),
   (1,32,25,26)]

for _ in[0]*int(input()):
    s=0
    e=[]
    for row in w:
        for c,v in zip(input(),row):
            if c=='X':s+=v
            elif c=='.':e.append(v)

    e.sort()
    n=len(e)
    k=n//2
    if e and s+sum(e[:k])>=150:
        print('HAVANA DECLARES A WIN')
    elif e and s+sum(e[n-k:])<150:
        print('KIPA DECLARES A WIN')
    else:
        print('HAVANA WINS' if s+sum(e[1::2])>=150 else 'KIPA WINS')