def tim_nhi_phan(ds, trai, phai,k):
  if ds[trai]==k:
    return trai+1
  elif ds[phai]==k:
    return phai+1
  giua =(trai+phai)//2
  if ds[giua]==k:
    return giua+1
  elif ds[giua]>k:
    trai = giua
  elif ds[giua]<k:
    phai = giua
  return -1

ds = list(map(int, input().split()))
k = int(input())
trai,phai = 0,len(ds)-1
print(tim_nhi_phan(ds,trai,phai,k))