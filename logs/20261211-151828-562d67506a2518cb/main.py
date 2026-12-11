a = input().split()
c = {}
for i in a:
  c[i] = c.get(i,0)+1
print(c)