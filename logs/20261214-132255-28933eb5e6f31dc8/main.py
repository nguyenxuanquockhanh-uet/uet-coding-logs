ds = tuple(map(int, input().split()))
chan = []
le = []
for i in ds:
  if i % 2 == 0:
    chan.append(i)
  else:
    le.append(i)
print(tuple(chan))
print(tuple(le))