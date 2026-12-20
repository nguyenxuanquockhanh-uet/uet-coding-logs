import ast
from collections import defaultdict
import sys


def count_pairs_with_sum(arr, target):
  freq = defaultdict(int)
  count = 0
  for num in arr:
    need = target - num
    count += freq[need]
    freq[num] += 1
  return count


def parse_array(raw):
  raw = raw.strip()
  if not raw:
    return []
  try:
    val = ast.literal_eval(raw)
    if isinstance(val, list):
      return [int(v) for v in val]
  except (ValueError, SyntaxError):
    pass
  return list(map(int, raw.split()))


lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
if len(lines) >= 2:
  arr = parse_array(lines[0])
  x = int(lines[1])
  print(count_pairs_with_sum(arr, x))