import math
def hamming_distance(x: int, y: int) -> int:  
    a=0
    if x == y:
      return 0
    while x > 1 and y > 1:
      a = a + abs((x%2) -(y%2))
      x=x//2
      y=y//2
    return a+1
x, y = map(int,input().split())
print(hamming_distance(x, y))