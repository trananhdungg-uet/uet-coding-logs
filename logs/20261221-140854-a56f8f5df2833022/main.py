n,k = map(int, input().split())
x = 0
while x<n:
  y = (n-2*x)/k
  if y == int(y):
    print("YES")
    break 
if x==n:
  print("NO")