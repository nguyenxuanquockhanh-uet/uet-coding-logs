def hamming_distance(x: int, y: int) -> int:
    a=[]
    b=[]
    while x > 1 :
      i=x%2
      a.append(i)
      x=x//2
    while y > 1:
      z=y%2
      b.append(z)
      z=z//2
      
         
    kcach= len(a)-len(b)
    return kcach
    
x, y = map(int,input().split())
print(hamming_distance(x, y))