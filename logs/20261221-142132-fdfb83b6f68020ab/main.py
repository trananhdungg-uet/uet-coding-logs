ds = list(input().split())
d = {}
for i in ds:
  d[i] = d.get(i,0)+1
for i in d:
  print(f"{i}:{d[i]}")