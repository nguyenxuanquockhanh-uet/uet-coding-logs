def uses_only(word: str, available: str) -> bool:
    word = word.lower()
    available = available.lower()
    for char in word:
        if char not in available:
            return False
    return True

def uses_all(word: str, required: str) -> bool:
    word = word.lower()
    required = required.lower()
    for char in required:
        if char not in word:
            return False
    return True

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))