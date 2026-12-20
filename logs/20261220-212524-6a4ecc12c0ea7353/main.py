ds = eval(input())
f = []
for i in range(len(ds)):
  c = 0
  for j in ds[i::1]:
    if j<ds[i]:
      c+=1
  f.append(c)
print(f)