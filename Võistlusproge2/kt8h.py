import sys


def count_matchings(n: int, allowed: list[int]) -> int:
    full = (1 << n) - 1
    dp = [0] * (1 << n)
    dp[0] = 1
    for mask in range(full):
        boy = mask.bit_count()
        ways = dp[mask]
        if ways == 0:
            continue
        row_mask = allowed[boy] & (~mask)
        while row_mask:
            lsb = row_mask & -row_mask
            dp[mask | lsb] += ways
            row_mask ^= lsb
    return dp[full]


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    grid = []
    idx = 1
    for _ in range(n):
        row = [int(x) for x in data[idx : idx + n]]
        idx += n
        grid.append(row)

    allow_all = [(1 << n) - 1] * n
    allow_no_hate = [0] * n
    allow_no_love = [0] * n
    allow_only_neutral = [0] * n

    for i in range(n):
        for j in range(n):
            val = grid[i][j]
            bit = 1 << j
            if val != 0:
                allow_no_hate[i] |= bit
            if val != 2:
                allow_no_love[i] |= bit
            if val == 1:
                allow_only_neutral[i] |= bit

    total = count_matchings(n, allow_all)
    no_love = count_matchings(n, allow_no_love)
    only_neutral = count_matchings(n, allow_only_neutral)

    ans = total - no_love + only_neutral
    print(ans)


if __name__ == "__main__":
    solve()