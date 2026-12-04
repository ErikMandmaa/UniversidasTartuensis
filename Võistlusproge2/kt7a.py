n = int(input())
c = list(map(int, input().split()))

piir = 2 * c[-1]
d = [0] * (piir + 1)

j = 0
for x in range(1, piir + 1):
    if j + 1 < n and c[j + 1] <= x:
        j += 1
    jaak = x - c[j]
    if jaak < c[j]:
        d[x] = d[jaak] + 1
    else:
        d[x] = d[jaak]

print(max(d))