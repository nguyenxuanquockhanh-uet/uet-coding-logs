def hopso(i):
  if i < 2:
    return False
  for x in range(2,i+1):
    if i%x==0:
      return True
  else:
    return False
arr=[] 
n=int(input())
for i in range(2,n+1):
  if n % i == 0 and hopso(i):
    arr.append(i)
print(len(arr))