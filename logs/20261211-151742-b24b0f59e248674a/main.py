ds = list(map(int, input().split()))
k = int(input())
h = len(ds)
f=[]
for i in range(h):
  for c in range(h):
    if ds[i]+ds[c]==k and ds[i]<=ds[c]:
      f.append((ds[i],ds[c]))
      f = set(f)
      f = sorted(f)
print(f)  