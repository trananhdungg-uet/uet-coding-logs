n = int(input())
d = {}
for i in range(n):
  a = list(input().split())
  d[a[0]] = int(a[1])
k = int(input())
for i in list(d.keys()):
  if d[i]<=k:
    d.pop(i)
for i in sorted(list(d.keys())):
  print(i, d[i])
if d =={}:
  print("EMPTY")