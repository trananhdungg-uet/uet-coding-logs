a,b = map(float, input().split())
while True:
  r = float(input())
  if r>0:
    break
c,d = map(float, input().split())
k = (c-a)**2+(d-b)**2
if k==r**2:
  print(f"A({c:.2f}, {d:.2f}) nam tren duong tron")
elif k>r**2:
  print(f"A({c:.2f}, {d:.2f}) nam ngoai duong tron")
elif k<r**2:
  print(f"A{c:.2f}, {d:.2f} nam trong duong tron")