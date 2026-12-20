ds = list(map(int, input().split()))
x = int(input())
k = len(ds)
c = []
for i in range(k):
  for j in range(k-1,i,-1):
    if ds[i]+ds[j]==x and ds[i]!=ds[j]:
     c.append((ds[i],ds[j]))
     
print(len(c))