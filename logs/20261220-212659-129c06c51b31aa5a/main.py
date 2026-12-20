ds = list(map(int, input().split()))
c = []
d = []
e = []
for i in range(len(ds)):
  if ds[i]%2==0:
    c.append(ds[i])
  else:
    d.append(ds[i])
    d = sorted(d)
    e.append(i)
n  = 0
for i in e:
  c.insert(i,d[n])
  n+=1
print(*c)