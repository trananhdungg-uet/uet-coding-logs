ds = list(map(int, input().split()))
cc={}
for i in ds:
  cc[i]= cc.get(i,0)+1
k = max(cc.values())
print(min(h for h in cc if cc[h]==k))
