def hamming_distance(x: int, y: int) -> int:
  x=format(x, "b")
  y=format(y, "b")
  kcach= len(x)-len(y)
  return kcach
  
x, y = map(int, input().split())
print(hamming_distance(x, y))