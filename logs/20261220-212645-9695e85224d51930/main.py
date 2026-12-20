ds = input()
c = []
s = ''
for i in ds:
  if i.isdigit():
    s+=i
  else:
    if s!='':
     c.append(int(s))
     s = ''
if s!= '':
  c.append(int(s))
if sum(c)%len(c)==0:
  print(sum(c), int(sum(c)/len(c)))
else:
  print(sum(c), sum(c)/len(c))