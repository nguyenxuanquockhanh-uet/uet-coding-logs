a = list(map(int, input().split()))
is_inc = all(a[i] < a[i + 1] for i in range(len(a) - 1))
is_dec = all(a[i] > a[i + 1] for i in range(len(a) - 1))
if is_inc:
    print("Tang")
elif is_dec:
    print("Giam")
else:
    print("Vo danh")