def so(n):
  c = 0
  while n>=1:
    n/=10
    c+=1
  return c
ds = list(map(int, input().split()))
k = int(input())
h = []
u = []
l = []
for i in range(len(ds)):
  g = so(ds[i])
  if g== k:
    h.append(ds[i])
    h = sorted(h)
    u.append(i)
  else:
    l.append(ds[i])
r = 0
for i in u:
  l.insert(i,h[r])
  r+=1
print(*l)


    