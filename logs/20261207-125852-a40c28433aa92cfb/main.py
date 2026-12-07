
def is_prime_number(x:int) -> bool:
  if x < 2:
    return False
  for i in range(2, int(x**(1/2)+1)):
     if x % i == 0:
       return False
  return True 
x = int(input())
print(is_prime_number(x))