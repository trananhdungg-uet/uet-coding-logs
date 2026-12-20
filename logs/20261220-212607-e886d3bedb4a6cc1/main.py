ds = list(map(int, input().split()))
k = int(input())
c = []
e = 0
def demso(n):
  c = 0
  while n>=1:
    n/=10
    c+=1
  return c
for i in ds:
  g = demso(i)
  if g==k:
    c.append(i)
print(sum(c))
    