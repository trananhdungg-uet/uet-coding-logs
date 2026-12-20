def demso(ds: list,a: int)->int:
  c = 0
  for i in ds:
     if i==a:
       c+=1
  return c
ds = list(map(int, input().split()))
a = int(input())
print(demso(ds,a))
    