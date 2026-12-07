def sum_of_digits(n: int) -> int:
    total = 0
    while n > 0:
     total += n % 10
     n //= 10
    return total

n = int(input())
print(sum_of_digits(n))