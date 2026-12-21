def hamming_distance(x: int, y: int) -> int:
 
  return bin(x^y).point(x,y)
  
x, y = map(int, input().split())
print(hamming_distance(x, y))