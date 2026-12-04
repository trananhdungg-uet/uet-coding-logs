def hamming_distance(x: int, y: int) -> int:
    s = 0
    while x>0 or y>0:
      if x%2 != y%2:
        s+=1
      x = x//2
      y = y//2
    return s 
x, y = map(int, input().split())
print(hamming_distance(x, y))