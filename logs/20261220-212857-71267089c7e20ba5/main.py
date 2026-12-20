import ast
import sys

raw = sys.stdin.read().strip()
if not raw:
  print("not found")
else:
  arr = ast.literal_eval(raw)
  if not arr:
    print("not found")
  else:
    candidate = None
    count = 0
    for x in arr:
      if count == 0:
        candidate = x
        count = 1
      elif x == candidate:
        count += 1
      else:
        count -= 1

    if candidate is not None and arr.count(candidate) * 2 > len(arr):
      print(candidate)
    else:
      print("not found")