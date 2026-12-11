ds = tuple(map(int, input().split()))
a = []
b = []
for i in ds:
  if i %2==0:
    a.append(i)
  else:
    b.append(i)
x = tuple(a)
y = tuple(b)
print(x)
print(y)