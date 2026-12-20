from collections import Counter

data = input().split()
if not data:
  print(0)
else:
  arr = list(map(int, data))
  freq = Counter(arr)

  deletions = 0
  for x, c in freq.items():
    if x > 0 and c >= x:
      deletions += c - x
    else:
      deletions += c

  print(deletions)