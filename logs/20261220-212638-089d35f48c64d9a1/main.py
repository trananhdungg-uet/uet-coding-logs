ds = list(map(int, input().split()))
c = []
def tang_dan(n:list):
  if n == sorted(n):
    return True
  return False
for i in range(len(ds)):
  for j in range(i+1, len(ds)+1):
    if tang_dan(ds[i:j]):
      c.append(ds[i:j])
r = max(c, key = len)
print(*r)