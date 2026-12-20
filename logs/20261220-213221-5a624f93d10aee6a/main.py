import sys

tokens = sys.stdin.read().split()
if len(tokens) < 2:
  print("invalid")
else:
  n = int(tokens[0])
  t = int(tokens[1])

  days_in_month = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

  if t < 1 or t > 12 or n < 1 or n > days_in_month[t - 1]:
    print("invalid")
  else:
    day_of_year = sum(days_in_month[: t - 1]) + n
    print(day_of_year)