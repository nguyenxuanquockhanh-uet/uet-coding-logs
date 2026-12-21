x0, y0 = map(float,input().split())
r=float(input())
x1, y1 = map(float,input().split())
r1 = ((x1-x0)**2 + (y1-y0)**2)**(1/2)
x1=f"{x1:.2f}"
y1=f"{y1:.2f}"
A=str(x1,y1)
print(A)

if r == r1:
  print(A(x1, y1) nam tren duong tron)
elif r > r1:
  print(A(x1, y1) nam trong duong tron)
else:
  print(A(x1, y1) nam ngoai duong tron)
