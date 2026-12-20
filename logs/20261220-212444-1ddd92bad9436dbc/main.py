ds = eval(input())
c = []
d = []
for i in ds:
  if i%2==0:
    c.append(i)
  else:
    d.append(i)
c.sort()
d.sort(reverse = True)
print(c+d)