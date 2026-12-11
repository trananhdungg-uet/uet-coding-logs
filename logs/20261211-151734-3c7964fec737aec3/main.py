ds = list(map(str, input().split()))
k = len(ds)
a = tuple(ds[::-1])
print(ds[0],ds[k-1],a)