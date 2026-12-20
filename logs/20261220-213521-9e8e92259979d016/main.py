import ast
import sys


def count_occurrences(arr: list, x: int) -> int:
  count = 0
  for item in arr:
    if item == x:
      count += 1
  return count


lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
if len(lines) >= 2:
  raw_arr = lines[0]
  try:
    arr = ast.literal_eval(raw_arr)
    if not isinstance(arr, list):
      arr = list(map(int, raw_arr.split()))
  except (ValueError, SyntaxError):
    arr = list(map(int, raw_arr.split()))
  x = int(lines[1])
  print(count_occurrences(arr, x))