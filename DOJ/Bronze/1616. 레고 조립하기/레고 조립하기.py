_,p,q=[map(int,i.split())for i in open(0)]
print('YNEOS'[any(i<j for i,j in zip(p,q))::2])