numbers = list(map(int, input().split()))
counts = {
    'positives': 0,
    'negatives': 0,
    'zeros': 0
}
for num in numbers:
    if num > 0:
        counts['positives'] += 1
    elif num < 0:
        counts['negatives'] += 1
    else:
        counts['zeros'] += 1
print(counts)

