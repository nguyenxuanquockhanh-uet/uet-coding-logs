import math
def hamming_distance(x: int, y: int) -> int:  
    a=0
    while x > 2 and y > 2:
      a = a + abs((x%2) -(y%2))
      x=x//2
      y=y//2
    return a
x, y = map(int,input().split())
print(hamming_distance(x, y))