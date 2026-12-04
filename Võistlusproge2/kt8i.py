import sys


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    it = iter(data)
    n = int(next(it))
    m = int(next(it))

    name_to_id: dict[str, int] = {}
    costs: list[int] = []
    parents: list[int] = []

    for i in range(n):
        name = next(it)
        cost = int(next(it))
        has_boss = int(next(it))
        boss_id = -1
        if has_boss == 1:
            boss_name = next(it)
            boss_id = name_to_id[boss_name]
        name_to_id[name] = i
        costs.append(cost)
        parents.append(boss_id)

    if m <= 0:
        print(0)
        return

    children: list[list[int]] = [[] for _ in range(n)]
    roots: list[int] = []
    for i in range(n):
        p = parents[i]
        if p == -1:
            roots.append(i)
        else:
            children[p].append(i)

    inf = 10**30
    sz = [0] * n
    dp: list[list[int]] = [[] for _ in range(n)]

    def dfs(u: int) -> None:
        cur = [inf] * (m + 1)
        cur[0] = 0
        sub_sz = 1

        for v in children[u]:
            dfs(v)
            nxt = cur[:]
            v_dp = dp[v]
            v_limit = min(m, sz[v])
            for a in range(min(m, sub_sz) + 1):
                ca = cur[a]
                if ca == inf:
                    continue
                max_b = min(v_limit, m - a)
                for b in range(1, max_b + 1):
                    val = ca + v_dp[b]
                    if val < nxt[a + b]:
                        nxt[a + b] = val
            cur = nxt
            sub_sz += sz[v]

        sz[u] = sub_sz
        u_cost = costs[u]
        limit = min(m, sub_sz)
        for k in range(1, limit + 1):
            if u_cost < cur[k]:
                cur[k] = u_cost
        dp[u] = cur

    total_dp = [inf] * (m + 1)
    total_dp[0] = 0
    total_sz = 0

    for r in roots:
        dfs(r)
        nxt = total_dp[:]
        r_dp = dp[r]
        r_limit = min(m, sz[r])
        for a in range(min(m, total_sz) + 1):
            ca = total_dp[a]
            if ca == inf:
                continue
            max_b = min(r_limit, m - a)
            for b in range(1, max_b + 1):
                val = ca + r_dp[b]
                if val < nxt[a + b]:
                    nxt[a + b] = val
        total_dp = nxt
        total_sz += sz[r]

    print(total_dp[m])


if __name__ == "__main__":
    solve()