ds = list(map(int, input().split())) 
dt = []
for c in ds:
  if c not in dt:
    dt.append(c)
print(dt)    