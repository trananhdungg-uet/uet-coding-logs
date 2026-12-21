n = int(input())
c = []
d = []
def nguyento(k):
  for i in range(2,int(k**0.5)):
    if k%i==0:
      return False
  return True
print(nguyento(13))