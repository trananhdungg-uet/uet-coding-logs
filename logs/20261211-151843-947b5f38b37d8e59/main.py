a = list(input().split())
b = int(input())
c = len(a)
d = {}
for i in range(0,c,2):
  d[a[i]]= int(a[i+1])
for f in list(d.keys()):
  if d[f]<=b:
    d.pop(f)
print(d)
  