n,t = map(int, input().split())
if n>31 or t>12:
  print("invalid")
else:
  d = [31,29,31,30,31,30,31,31,30,31,30,31]
  s = d[:t-1]
  print(sum(s)+n)