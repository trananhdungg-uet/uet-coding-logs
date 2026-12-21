n = int(input())
c = []
d = []
def nguyento(k):
  for i in range(2,int(k**0.5)):
    if k%i==0:
      return False
    elif k==1:
      return False
  return True
for i in range(1,n+1):
  if n%i==0:
    c.append(i)
for i in c:
  if not nguyento(i):
    d.append(i)
print(c)
print(d)
