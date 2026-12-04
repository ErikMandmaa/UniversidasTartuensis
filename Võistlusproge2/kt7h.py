n, l, u = map(int, input().split())


def plokid(alg, lopp):
    x = alg
    while x <= lopp:
        i = 0
        while i < 32 and x % (1 << (i + 1)) == 0 and x + (1 << (i + 1)) - 1 <= lopp:
            i += 1
        yield x, i
        x += 1 << i


parim = None 
for prefiks, vabad in plokid(l, u):
    maski = (1 << vabad) - 1
    m = prefiks | (~n & maski)
    kandidaat = (-(n | m), m)
    if parim is None or kandidaat < parim:
        parim = kandidaat

print(parim[1])