def is_isomorphic(a: str, b: str) -> bool:
  map1 = {}
  map2 = {} 
  for i in range(len(a)):
    x = a[i]
    y = b[i]
    if x in map1:
      if map1[x] != y: 
        return False
    else:
      map1[x] = y
    if y in map2:
       if map2[y] != x:
         return False 
    else: 
       map2[y] = x
  return True    
a, b = input().split()
print(is_isomorphic(a, b))