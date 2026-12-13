t = tuple(map(int, input().split()))
k = int(input())
if len(t) > 0:
    k = k % len(t)
    res = t[k:] + t[:k]
else:
    res = t
print(res)