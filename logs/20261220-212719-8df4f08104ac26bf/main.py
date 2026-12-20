from collections import Counter

data = input().split()
if not data:
  print(0)
else:
  arr = list(map(int, data))
  freq = Counter(arr)

  best_len = 0
  best_x = None

  for x in freq:
    if (x + 1) in freq:
      length = freq[x] + freq[x + 1]
      if length > best_len:
        best_len = length
        best_x = x

  if best_len == 0 or best_x is None:
    print(0)
  else:
    subseq = [v for v in arr if v == best_x or v == best_x + 1]
    subseq_str = "[" + ",".join(map(str, subseq)) + "]"
    print(f"{best_len} - Dãy hài hòa con dài nhất là {subseq_str}")