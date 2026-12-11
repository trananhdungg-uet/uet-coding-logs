a = list(input().split())
b = int(len(a))
c = a[:b+1:2]
d = a[1:b:2]
ds={}
for i in range(int(b/2)):
  ds[d[i]]=c[i]
print(ds)
