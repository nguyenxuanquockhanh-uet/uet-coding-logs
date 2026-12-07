def Max_Of_Two(a: int, b: int) -> int:
  if a > b:
    return a
  else: 
    return b


a, b = map(int, input().split())
print(Max_Of_Two(a, b))