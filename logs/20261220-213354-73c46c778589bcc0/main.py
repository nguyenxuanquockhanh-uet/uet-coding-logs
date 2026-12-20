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
    # Trường hợp input có 3 dòng: mảng, right (hoặc left), target
    target = int(lines[2])
    print(binary_search(arr, 0, len(arr) - 1, target))
  elif len(lines) >= 2:
    # Trường hợp input có 2 dòng: mảng và target
    target = int(lines[1])
    print(binary_search(arr, 0, len(arr) - 1, target))