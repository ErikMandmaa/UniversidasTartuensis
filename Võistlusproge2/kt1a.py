h, n, p = map(int, input().split())

for k in range(1, n + 1):
    if (100 - p) ** k * n > (n - k) * 100 ** k:
        print(k)
        break