import sys

def main():
    sys.setrecursionlimit(10000)
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])

    adj = [0] * (n + 1)
    forbidden = 0
    idx = 2
    for _ in range(m):
        a = int(data[idx])
        b = int(data[idx + 1])
        idx += 2
        if a == b:
            forbidden |= 1 << a
        else:
            adj[a] |= 1 << b
            adj[b] |= 1 << a

    def popcount(x):
        return bin(x).count("1")

    memo = {}

    def component(mask):
        low = mask & -mask
        comp = low
        frontier = low
        while frontier:
            v = (frontier & -frontier).bit_length() - 1
            frontier &= frontier - 1
            new = adj[v] & mask & ~comp
            comp |= new
            frontier |= new
        return comp

    def mis(mask):
        if mask == 0:
            return 0
        if mask in memo:
            return memo[mask]

        comp = component(mask)
        if comp != mask:
            res = mis(comp) + mis(mask ^ comp)
        else:
            min_v = max_v = -1
            min_d = 10 ** 9
            max_d = -1
            x = mask
            while x:
                v = (x & -x).bit_length() - 1
                x &= x - 1
                d = popcount(adj[v] & mask)
                if d < min_d:
                    min_d, min_v = d, v
                if d > max_d:
                    max_d, max_v = d, v

            if min_d <= 1:
                v = min_v
                res = 1 + mis(mask & ~(adj[v] | (1 << v)))
            else:
                u = max_v
                res = max(
                    mis(mask & ~(1 << u)),
                    1 + mis(mask & ~(adj[u] | (1 << u))),
                )

        memo[mask] = res
        return res

    full = 0
    for v in range(1, n + 1):
        full |= 1 << v
    full &= ~forbidden

    best = mis(full)

    chosen = []
    cur = full
    for v in range(1, n + 1):
        bit = 1 << v
        if not cur & bit:
            continue
        taken_mask = cur & ~(adj[v] | bit)
        if len(chosen) + 1 + mis(taken_mask) == best:
            chosen.append(v)
            cur = taken_mask
        else:
            cur &= ~bit

    print(best)
    print(" ".join(map(str, chosen)))

main()