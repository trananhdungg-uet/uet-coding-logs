ds = list(input().split())
k = []
v = []
d = {}
for i in ds:
  d[i] = d.get(i,0)+1
for i in list(d.keys):
  k.append(i)
for i in list(d.values):
  v.append(i)
print(k)
print(v)