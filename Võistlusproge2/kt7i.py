n, m, a, b = map(int, input().split())
pilt = [input().strip() for _ in range(n)]

marker = [[0] * (m + 1) for _ in range(n + 1)]
seis = [[0] * (m + 1) for _ in range(n + 1)]
lylitusi = 0

for i in range(n):
    for j in range(m):
        v = marker[i][j]
        if i > 0:
            v ^= seis[i - 1][j]
        if j > 0:
            v ^= seis[i][j - 1]
        if i > 0 and j > 0:
            v ^= seis[i - 1][j - 1]
        seis[i][j] = v

        if v != int(pilt[i][j]):
            if i + a > n or j + b > m:
                print(-1)
                exit()
            lylitusi += 1
            seis[i][j] ^= 1
            marker[i][j + b] ^= 1
            marker[i + a][j] ^= 1
            marker[i + a][j + b] ^= 1

print(lylitusi)