next(I:=open(0))
for _ in I:
    *l,=map(int,next(I).split());n=len(l);P=[-1]*n;N=[n]*n;d={}
    for i in range(n):
        j=P[i]=d.get(l[i],-1);d[l[i]]=i
        if j>=0:N[j]=i
    st=[(0,n-1)];r='non-boring'
    while st:
        l,e=st.pop();a,b=l,e
        while a<=b:
            if P[a]<l and e<N[a]:m=a;break
            if P[b]<l and e<N[b]:m=b;break
            a+=1;b-=1
        else:r='boring';break
        if l<m-1:st+=(l,m-1),
        if m+1<e:st+=(m+1,e),
    print(r)