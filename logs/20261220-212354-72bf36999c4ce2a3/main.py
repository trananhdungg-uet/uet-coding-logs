n = int(input())
ds = list(map(float, input().split()))
c = []
for i in range(n):
  if ds[i]==7:
    c.append(i)
if c == []:
  print("Not found")
print(*c[::-1])
  
 