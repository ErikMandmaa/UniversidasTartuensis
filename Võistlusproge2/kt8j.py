import sys


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    d = int(data[0])
    g = int(data[1])

    if d == 0:
        print(1)
        return

    dp = {}

    def dfs(a: int, b: int, last: int, streak: int, order: int) -> int:
        if a == d and b == d:
            return 1

        state = (a, b, last, streak, order)
        if state in dp:
            return dp[state]

        both_unfinished = (a < d) and (b < d)
        total = 0

        if a < d:
            norder = order
            if norder == 0:
                norder = 1 if b == 0 else 2

            valid_order = True
            if norder == 1 and b == d:
                valid_order = False
            if norder == 2 and (a + 1) == d and b < d:
                valid_order = False

            if valid_order:
                nstreak = (streak + 1) if last == 0 else 1
                if (not both_unfinished) or nstreak <= g:
                    total += dfs(a + 1, b, 0, nstreak, norder)

        if b < d:
            norder = order
            if norder == 0:
                norder = 2 if a == 0 else 1

            valid_order = True
            if norder == 2 and a == d:
                valid_order = False
            if norder == 1 and (b + 1) == d and a < d:
                valid_order = False

            if valid_order:
                nstreak = (streak + 1) if last == 1 else 1
                if (not both_unfinished) or nstreak <= g:
                    total += dfs(a, b + 1, 1, nstreak, norder)

        dp[state] = total
        return total

    print(dfs(0, 0, -1, 0, 0))


if __name__ == "__main__":
    solve()