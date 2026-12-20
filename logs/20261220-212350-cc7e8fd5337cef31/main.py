s = input()
k = input()
c = 0
for i in range(len(s)):
  if s[i:i+len(k)]==k:
    c+=1
print(c)
  
  
  