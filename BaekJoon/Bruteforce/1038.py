n = int(input())
numbers = []


def dfs(x):
    numbers.append(x)
    for digit in range(x % 10):
        dfs(x * 10 + digit)


for first in range(10):
    dfs(first)

numbers.sort()
print(numbers[n] if n < len(numbers) else -1)