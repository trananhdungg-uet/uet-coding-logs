n,k = map(int, input().split())
x = 0
while x<n:
  y = (n-2*x)/k
  x+=1
  if y == int(y) and y>0:
    print("YES")
    break 
if x==n:
  print("NO")
