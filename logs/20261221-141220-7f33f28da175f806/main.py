n,k = map(int, input().split())
x = 0
while True:
  y = (n-2*x)/k
  x+=1
  if y == int(y):
    print("YES")
    break 
if x==n:
  print("NO")
