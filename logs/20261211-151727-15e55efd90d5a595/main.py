ds = list(map(int, input().split()))
x,y,z = 0,0,0
a = {'positives':0, 'negatives':0, "zeros":0 }
for c in ds:
  if c == 0:
    x+=1
    a['zeros']=x
  elif c>0:
    y+=1
    a['positives']= y
  elif c<0:
    z+=1
    a['negatives']= z
print(a)