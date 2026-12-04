import sys


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    k = int(data[0])
    n = int(data[1])
    m = int(data[2])

    activities = []
    idx = 3
    for _ in range(n):
        c = int(data[idx])
        v = int(data[idx + 1])
        idx += 2
        activities.append((c, v))

    neg_inf = -10**18
    dp = [[[neg_inf] * 3 for _ in range(n + 1)] for _ in range(m + 1)]
    dp[0][n][0] = 0

    for _day in range(k):
        ndp = [[[neg_inf] * 3 for _ in range(n + 1)] for _ in range(m + 1)]
        for cost in range(m + 1):
            row_cost = dp[cost]
            for last_act in range(n + 1):
                row_act = row_cost[last_act]
                for streak in range(3):
                    cur_val = row_act[streak]
                    if cur_val == neg_inf:
                        continue

                    for nxt_act in range(n):
                        c, v = activities[nxt_act]
                        nxt_cost = cost + c
                        if nxt_cost > m:
                            continue

                        if nxt_act == last_act:
                            if streak == 1:
                                nxt_streak = 2
                                gain = v
                            else:
                                nxt_streak = 2
                                gain = 0
                        else:
                            nxt_streak = 1
                            gain = 2 * v

                        cand = cur_val + gain
                        if cand > ndp[nxt_cost][nxt_act][nxt_streak]:
                            ndp[nxt_cost][nxt_act][nxt_streak] = cand
        dp = ndp

    best_val = neg_inf
    best_cost = 0

    for cost in range(m + 1):
        row_cost = dp[cost]
        for last_act in range(n):
            row_act = row_cost[last_act]
            for streak in range(1, 3):
                val = row_act[streak]
                if val > best_val:
                    best_val = val
                    best_cost = cost

    if best_val <= 0:
        print("0.0 0")
    else:
        print(f"{best_val / 2:.1f} {best_cost}")


if __name__ == "__main__":
    solve()