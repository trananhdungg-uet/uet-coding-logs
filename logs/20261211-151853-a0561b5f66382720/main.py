ds = list(map(int, input().split()))
a = len(ds)
b = []
for i in range(1,a-1):
  if ds[i-1]<ds[i]>ds[i+1]:
    b.append(ds[i])
print(sum(b))
  
