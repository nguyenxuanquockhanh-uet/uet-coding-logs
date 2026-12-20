import ast
import sys


def selection_sort(arr):
  n = len(arr)
  for i in range(n - 1):
    min_idx = i
    for j in range(i + 1, n):
      if arr[j] < arr[min_idx]:
        min_idx = j
    arr[i], arr[min_idx] = arr[min_idx], arr[i]
  return arr


def parse_input(raw):
  raw = raw.strip()
  if not raw:
    return []
  try:
    val = ast.literal_eval(raw)
    if isinstance(val, list):
      return val
  except (ValueError, SyntaxError):
    pass
  return list(map(int, raw.split()))


lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
if lines:
  arr = parse_input(lines[0])
  res = selection_sort(arr)
  if lines[0].startswith("["):
    print(res)
  else:
    print(" ".join(map(str, res)))