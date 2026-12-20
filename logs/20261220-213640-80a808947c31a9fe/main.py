import ast
from collections import Counter
import sys


def most_frequent_element(arr):
  if not arr:
    return None, 0

  freq = Counter(arr)
  best_val = None
  best_count = 0

  # Duyệt theo thứ tự xuất hiện ban đầu trong arr để đảm bảo lấy phần tử xuất hiện sớm nhất khi bằng tần suất
  seen = set()
  for x in arr:
    if x in seen:
      continue
    seen.add(x)
    c = freq[x]
    if c > best_count:
      best_count = c
      best_val = x

  return best_val, best_count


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
  tokens = raw.split()
  try:
    return [int(t) for t in tokens]
  except ValueError:
    return tokens


raw_input = sys.stdin.read()
arr = parse_input(raw_input)
if arr:
  val, cnt = most_frequent_element(arr)
  print(f"{val} xuat hien nhieu nhat, som nhat, {cnt} lan")