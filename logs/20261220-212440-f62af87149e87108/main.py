def timten(c):
  for i in range(len(c)):
    if c[i]=='Nemo':
      return i
n = int(input())
c = []
for i in range(n):
  ten = input()
  c.append(ten)
k = timten(c)
if k == 0:
  print(f"{c[len(c)-1].strip()} and {c[1].strip()}")
elif k == len(c)-1:
  print(f"{c[len(c)-2].strip()} and {c[0].strip()}")
else:
  print(f"{c[k-1].strip()} and {c[k+1].strip()}")
  

