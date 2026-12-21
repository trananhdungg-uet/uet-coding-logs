ds = list(input().split())
k = []
v = []
d = {}
for i in ds:
  d[i] = d.get(i,0)+1
d = sorted(d, key = values)
print(d)