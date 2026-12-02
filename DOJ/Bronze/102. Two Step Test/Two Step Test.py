s,t=open(0)
if'B'>s:print(int(t.replace(' ','')))
else:print(*'0'*(len(t)<3)+t)