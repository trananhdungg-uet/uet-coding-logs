ds = list(map(int, input().split()))
k = len(ds)
tang = True
giam = True
for i in range(k-1):
  if ds[i]>=ds[i+1]:
    tang = False
    
  if ds[i]<=ds[i+1]:
    giam = False
if giam:
  print("Giam")
elif tang:
  print("Tang")
else:
  print("Vo danh")
  