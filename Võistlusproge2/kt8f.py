from functools import lru_cache
import sys


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    it = iter(data)
    n = int(next(it))

    res = [[0] * n for _ in range(n)]
    heat = [[0] * n for _ in range(n)]

    for i in range(n):
        for j in range(n):
            res[i][j] = int(next(it)) - 1
            heat[i][j] = int(next(it))

    k = int(next(it))
    init_chems = tuple(sorted(int(next(it)) - 1 for _ in range(k)))

    @lru_cache(None)
    def dfs(state: tuple[int, ...]) -> int:
        m = len(state)
        if m == 1:
            return 0

        best = -10**18
        for i in range(m):
            ci = state[i]
            for j in range(m):
                if i == j:
                    continue
                cj = state[j]
                produced = res[ci][cj]
                gain = heat[ci][cj]
                nxt_list = [state[idx] for idx in range(m) if idx != i and idx != j]
                nxt_list.append(produced)
                nxt_list.sort()
                val = gain + dfs(tuple(nxt_list))
                if val > best:
                    best = val

        return best

    print(dfs(init_chems))


if __name__ == "__main__":
    solve()