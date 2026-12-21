ds = list(input().split())
d = {}
for i in ds:
  d[i] = d.get(i,0)+1
print(d)