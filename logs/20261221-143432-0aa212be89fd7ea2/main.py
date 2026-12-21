n,k = map(int, input().split())
x = 0
while x<int(n/2)+1:
  y = (n-2*x)/k
  x+=1
  if y == int(y) and y>0:
    print("YES")
    break 
if x==int(n/2)+1:
  print("NO")
