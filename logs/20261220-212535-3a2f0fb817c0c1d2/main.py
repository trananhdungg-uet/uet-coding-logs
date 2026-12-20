ds = list(map(int, input().split()))
a = {}
f = []
for i in ds:
  a[i] = a.get(i,0)+1
for j in a:
  if j+1 in a:
    c = a[j]+a[j+1]
    f.append(c)
k = max(f)
print(k)