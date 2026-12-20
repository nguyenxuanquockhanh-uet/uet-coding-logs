labels = ["A", "B", "C", "D"]
items = []

for label in labels:
  phrase = input().strip()
  items.append((phrase, label))

items.sort(key=lambda x: x[0])

print(" ".join(label for _, label in items))