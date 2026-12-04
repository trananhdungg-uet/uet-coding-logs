x = int(input())
def prime(x):
  if x == 1:
    return "False"
  elif x==2 or x==3:
    return "True"
  elif x<=0:
    return "False"
  for i in range(2,int(x**0.5)+1):
    if x%i==0:
      return "False"
  return "True"
print(prime(x))