ds = list(input().split())
k = []
v = []
d = {}
for i in ds:
  d[i] = d.get(i,0)+1
c= sorted(d)
for i in d:
  v.append(d[i])
print(v)