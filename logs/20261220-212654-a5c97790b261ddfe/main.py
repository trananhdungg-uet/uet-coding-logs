ds = list(map(int, input().split()))
c = []
d = []
f = []
for i in range(len(ds)):
  if i%2==0:
    c.append(ds[i])
    c = sorted(c)
    f.append(i)
  else:
    d.append(ds[i])
n = 0
for i in f:
  d.insert(i, c[n])
  n+=1
print(d)

