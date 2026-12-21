m,n = map(int, input().split())
c = []
d = []
for i in range(1,m):
  if m%i==0:
    c.append(i)
for i in range(1,n):
  if n%i==0:
    d.append(i)
if sum(c)==n and sum(d)==m:
  print("true")
else:
  print("false")