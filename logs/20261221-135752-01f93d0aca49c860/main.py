def sothanthiet(a, b):
  uoca=[]
  uocb=[]
  for i in range(1,int(a**(1/2)+1)):
      if a%i==0:
         uoca.append(i)
  for x in range(1,int(b**(1/2)+1)):
      if b%x==0:
         uocb.append(x)
  if sum(uoca) == sum(uocb):
     return True
  elif sum(uoca) != sum(uocb):
     return False

a, b = map(int,input().split())
if sothanthiet(a, b):
  print("true")
else:
  print("false")