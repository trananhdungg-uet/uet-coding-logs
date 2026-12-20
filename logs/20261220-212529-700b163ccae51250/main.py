ds = eval(input())
k = int(input())
s = []
for i in range(len(ds)):
  for j in range(len(ds)):
    c = sum(ds[i:j])%k
    s.append(c)
c = 0
for i in range(len(s)):
  if s[c]<s[i]:
    c = i
print(s[c])
  