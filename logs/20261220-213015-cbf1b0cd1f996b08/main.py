import sys


def is_descending(arr):
  if len(arr) < 2:
    return False
  for i in range(len(arr) - 1):
    if arr[i] < arr[i + 1]:
      return False
    if arr[i] > arr[i + 1]:
      return True
  return False


def merge_sorted(a, b, desc):
  i = j = 0
  res = []
  while i < len(a) and j < len(b):
    if desc:
      if a[i] >= b[j]:
        res.append(a[i])
        i += 1
      else:
        res.append(b[j])
        j += 1
    else:
      if a[i] <= b[j]:
        res.append(a[i])
        i += 1
      else:
        res.append(b[j])
        j += 1
  while i < len(a):
    res.append(a[i])
    i += 1
  while j < len(b):
    res.append(b[j])
    j += 1
  return res


lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
if len(lines) >= 2:
  a = list(map(int, lines[0].split()))
  b = list(map(int, lines[1].split()))
  desc = is_descending(a) or is_descending(b)
  merged = merge_sorted(a, b, desc)
  print(" ".join(map(str, merged)))