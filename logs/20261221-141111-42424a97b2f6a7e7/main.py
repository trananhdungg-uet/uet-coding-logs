n,k = map(int, input().split())
x = 0
while x<n:
  y = (n-2*x)/k
  x+=1
  if y == int(y):
    print("YES")
    break 
if x==n:
  print("NO")
if k ==2 or k>n or K<0:
  print("NO")