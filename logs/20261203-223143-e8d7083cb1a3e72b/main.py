a = input()
b = input()
c = int(input())
def uses_only(word,a):
  word = word.lower()
  a  = a.lower()
  for i in word:
    if i not in a:
      return False
  return True 
def uses_all(word,a):
  word = word.lower()
  a = a.lower()
  for i in a:
    if i not in word:
      return False
  return True
def check_diem(word,a,b): 
  if b.lower() not in word.lower():
    return 0
  elif len(word)<4: 
    return 0
  elif not uses_only(word,a):
    return 0
  elif len(word)== 4:
    return 1
  elif len(word)>4:
    diem = len(word)
  if uses_all(word,a):
    diem += 7
  return diem
total = 0
for i in range(c):
  word = input()
  diem = check_diem(word,a,b)
  print(word,diem)
  total+=diem
print("Total:", total)
  
  
    