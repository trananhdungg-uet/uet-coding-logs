a = input().split()
d ={}
for i in a:
  key,values = i.split(':')
  if key not in d:
    d[key] = []
    d[key].append(values)
  elif key in d:
    d[key].append(values)
print(d)
    
