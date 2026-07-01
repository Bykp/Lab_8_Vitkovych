import math
from collections import Counter

word = input().strip()
total_length = len(word)
counts = Counter(word)

denominator = 1
for count in counts.values():
    denominator *= math.factorial(count)

result = math.factorial(total_length) // denominator
print(result)
