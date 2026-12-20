ds1 = list(map(int,input().split()))
ds2 = list(map(int,input().split()))
giao = []
for i in ds1:
    if i in ds2 and i not in giao:
      giao.append(i)
if len(ds1) == 0 or len(ds2) == 0:
  print("[]")
print(giao)
  
