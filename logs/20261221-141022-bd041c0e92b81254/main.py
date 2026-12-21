def hamming_distance(x: int, y: int) -> int:
    a=0
    b=0
    while x > 1 and y >1:
          x=x%2
          y=y%2
          a = a+1
          b= b+1
          x=x//2
          y=y//2
    kcach= a - b
    return kcach
    
x, y = map(int,input().split())
print(hamming_distance(x, y))