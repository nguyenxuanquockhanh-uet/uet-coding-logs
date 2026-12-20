import sys

lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]

if len(lines) >= 2:
  tokens = lines[0].split()
  k = int(lines[1])

  total = 0
  for tok in tokens:
    num = int(tok)
    if len(str(num)) == k:
      total += num

  print(total)