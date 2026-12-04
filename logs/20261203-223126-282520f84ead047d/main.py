def fib(n: int) -> int:
  a,b = 0,1
  if n==0:
    return 0
  for i in range(1,n-1):
    a,b= b,a+b
  return a+b
n = int(input())
print(fib(n))