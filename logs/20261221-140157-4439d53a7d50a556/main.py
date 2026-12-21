a, b =map(int,input().split())
uoca=0
uocb=0
for i in range(1,a):
  if a % i == 0:
    uoca=uoca+i
for x in range(1,b):
  if b % x == 0:
    uocb=uocb+x
if uoca == b and uocb == a:
  print("true")
else:
  print("false")