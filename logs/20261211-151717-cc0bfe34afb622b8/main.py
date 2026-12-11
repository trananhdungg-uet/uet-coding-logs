ds = list(map(int, input().split()))
k = int(input())
a = int(len(ds))
for i in range(k):
  ds.append(ds[0])
  ds.remove(ds[0])
ds = tuple(ds)
print(ds)
  