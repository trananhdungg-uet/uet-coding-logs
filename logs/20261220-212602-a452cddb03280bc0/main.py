c = list(map(int, input().split()))
d = list(map(int, input().split()))
ds = c+d
for i in range(len(ds)-1):
  for j in range(len(ds)-1-i):
    if ds[j]>ds[j+1]:
      ds[j],ds[j+1]= ds[j+1],ds[j]
if c[0]-c[len(c)-1]>0:
  print(*ds[::-1])
else:
  print(*ds)
    
  