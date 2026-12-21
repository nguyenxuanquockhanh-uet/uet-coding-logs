def hamming_distance(x: int, y: int) -> int:
  x=str(format(x, "b"))
  y=str(format(y, "b"))
  kcach=len(x)-len(y)
  return kcach
x, y = map(int,input().split())
print(hamming_distance(x, y))