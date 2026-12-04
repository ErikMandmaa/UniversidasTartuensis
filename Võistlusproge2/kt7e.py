from collections import deque


def on_kaks_teed(c, algus, lopp):
    for _ in range(2):
        eelmine = {algus: algus}
        jarjekord = deque([algus])
        while jarjekord and lopp not in eelmine:
            u = jarjekord.popleft()
            for v in range(len(c)):
                if v not in eelmine and c[u][v] > 0:
                    eelmine[v] = u
                    jarjekord.append(v)
        if lopp not in eelmine:
            return False
        v = lopp
        while v != algus:
            c[eelmine[v]][v] -= 1
            c[v][eelmine[v]] += 1
            v = eelmine[v]
    return True


def saab_yletada(pos, mahutavus, L):
    k = len(pos)
    c = [[0] * (2 * k) for _ in range(2 * k)]
    for i in range(k):
        c[2 * i][2 * i + 1] = mahutavus[i]  
        for j in range(k):
            if i != j and abs(pos[i] - pos[j]) <= L:
                c[2 * i + 1][2 * j] = 2
    return on_kaks_teed(c, 0, 2 * k - 1)


def main():
    n, m, d = map(int, input().split())
    kivid = list(map(int, input().split()))
    krokod = list(map(int, input().split()))

    pos = [0] + kivid + krokod + [d]
    mahutavus = [2] + [2] * n + [1] * m + [2]

    kandidaadid = sorted({abs(a - b) for a in pos for b in pos if a != b})
    lo, hi = 0, len(kandidaadid) - 1
    while lo < hi:
        kesk = (lo + hi) // 2
        if saab_yletada(pos, mahutavus, kandidaadid[kesk]):
            hi = kesk
        else:
            lo = kesk + 1

    print(kandidaadid[lo])


main()