
pairs = input().split()
result = {}
for pair in pairs:
        key, value = pair.split(':', 1)
        if key not in result:
            result[key] = []
        result[key].append(value)
print(result)