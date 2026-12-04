def tong(n):
  tong = 0
  for i in n:
    tong += int(i)
  return tong 
n = input()
print(tong(n))