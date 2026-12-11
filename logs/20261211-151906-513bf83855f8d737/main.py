ten = input() 
sinh_nhat = list(map(int, input().split('-')))
nam = int(input())
d = {}
a = 'name'
b = 'age'
tuoi = nam - sinh_nhat[2]
if tuoi <0:
  print(f"Calculated age is negative ({tuoi})!")
else:
  d[a] = ten
  d[b] = tuoi
  print(d)