n = int(input())

suurused = []
s = 2
while n - s >= 0:
    suurused.append(s)
    n -= s
    s += 1

for i in range(1, n + 1):
    suurused[-i] += 1

print(len(suurused))
print(*suurused)