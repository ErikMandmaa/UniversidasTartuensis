import sys

def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    it = iter(data)
    n = int(next(it))
    m = int(next(it))

    edges = []
    max_node = max(n, 0)
    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        c = int(next(it))
        edges.append((u, v, c))
        if u > max_node:
            max_node = u
        if v > max_node:
            max_node = v

    p = int(next(it))
    stops = []
    for _ in range(p):
        pos = int(next(it))
        rev = int(next(it))
        stops.append((pos, rev))
        if pos > max_node:
            max_node = pos

    if p == 0 or m == 0:
        print(0)
        return

    size = max_node + 1
    inf = 10**18
    dist = [[inf] * size for _ in range(size)]
    for i in range(size):
        dist[i][i] = 0

    for u, v, c in edges:
        if c < dist[u][v]:
            dist[u][v] = c
        if c < dist[v][u]:
            dist[v][u] = c

    for k in range(size):
        dk = dist[k]
        for i in range(size):
            di = dist[i]
            dik = di[k]
            if dik == inf:
                continue
            cand_base = dik
            for j in range(size):
                val = cand_base + dk[j]
                if val < di[j]:
                    di[j] = val

    stop_pos = [s[0] for s in stops]
    stop_rev = [s[1] for s in stops]

    num_masks = 1 << p
    mask_rev = [0] * num_masks
    for mask in range(1, num_masks):
        lsb = mask & -mask
        idx = lsb.bit_length() - 1
        mask_rev[mask] = mask_rev[mask ^ lsb] + stop_rev[idx]

    dp = [[inf] * p for _ in range(num_masks)]
    ans = 0

    for i in range(p):
        c0 = dist[0][stop_pos[i]]
        if c0 < inf:
            m_bit = 1 << i
            dp[m_bit][i] = c0
            ret_cost = c0 + dist[stop_pos[i]][0]
            if ret_cost < inf:
                profit = mask_rev[m_bit] - ret_cost
                if profit > ans:
                    ans = profit

    for mask in range(1, num_masks):
        dp_m = dp[mask]
        rev = mask_rev[mask]
        for i in range(p):
            cur_cost = dp_m[i]
            if cur_cost == inf:
                continue

            back_cost = dist[stop_pos[i]][0]
            if back_cost < inf:
                profit = rev - (cur_cost + back_cost)
                if profit > ans:
                    ans = profit

            pos_i = stop_pos[i]
            for j in range(p):
                if (mask >> j) & 1:
                    continue
                move_cost = dist[pos_i][stop_pos[j]]
                if move_cost == inf:
                    continue
                nxt_cost = cur_cost + move_cost
                nxt_mask = mask | (1 << j)
                if nxt_cost < dp[nxt_mask][j]:
                    dp[nxt_mask][j] = nxt_cost

    print(ans)

if __name__ == "__main__":
    solve()