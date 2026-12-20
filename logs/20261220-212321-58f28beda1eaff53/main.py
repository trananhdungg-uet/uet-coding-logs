def sap_xep(ds):
  for i in range(len(ds)-1):
    for j in range(len(ds)-1-i):
      if ds[j]>ds[j+1]:
        ds[j],ds[j+1] = ds[j+1],ds[j]
  return ds
ds = list(map(int, input().split()))
f = sap_xep(ds)
print(*f)