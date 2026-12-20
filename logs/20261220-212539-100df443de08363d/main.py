ds = list(map(int, input().split()))
d = {}
c = []
for i in ds:
  d[i] = d.get(i,0)+1
for i in d:
  if d[i]>i:
    k = d[i]-i
    c.append(k)
  elif d[i]<i:
    c.append(d[i])
print(sum(c))