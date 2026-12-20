import sys


def binary_search(arr, left, right, target):
  while left <= right:
    mid = left + (right - left) // 2
    if arr[mid] == target:
      return mid
    elif arr[mid] < target:
      left = mid + 1
    else:
      right = mid - 1
  return -1


lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
if lines:
  arr = list(map(int, lines[0].split()))
  if len(lines) >= 3:
    target = int(lines[2])
    res = binary_search(arr, 0, len(arr) - 1, target)
    print(res + 1 if res != -1 else -1)
  elif len(lines) >= 2:
    target = int(lines[1])
    res = binary_search(arr, 0, len(arr) - 1, target)
    print(res + 1 if res != -1 else -1)