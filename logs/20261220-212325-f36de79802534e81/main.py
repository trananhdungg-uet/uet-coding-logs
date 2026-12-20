def demso(ds,a):
  c =0
  for i in ds:
    if i==a:
      c+=1
  return c
def nhieunhat(ds):
  c= []
  for a in ds:
    c.append(demso(ds,a))
  for a in ds:
    g  = demso(ds,a)
    if g == max(c):
      return(f"{a} xuat hien nhieu nhat, som nhat, {g} lan")
ds = list(map(int, input().split()))
print(nhieunhat(ds)) 
    
  