import sys


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    it = iter(data)
    v = int(next(it))
    left = []
    for _ in range(v):
        _name = next(it)
        leader = next(it)
        prod = int(next(it))
        left.append((leader, prod))

    p = int(next(it))
    right = []
    for _ in range(p):
        _name = next(it)
        leader = next(it)
        prod = int(next(it))
        right.append((leader, prod))

    dp_gain = [[0] * (p + 1) for _ in range(v + 1)]
    dp_bridges = [[0] * (p + 1) for _ in range(v + 1)]

    for i in range(1, v + 1):
        l_leader, l_prod = left[i - 1]
        g_row = dp_gain[i]
        b_row = dp_bridges[i]
        g_prev = dp_gain[i - 1]
        b_prev = dp_bridges[i - 1]

        for j in range(1, p + 1):
            best_g = g_prev[j]
            best_b = b_prev[j]

            left_g = g_row[j - 1]
            left_b = b_row[j - 1]
            if left_g > best_g or (left_g == best_g and left_b < best_b):
                best_g = left_g
                best_b = left_b

            r_leader, r_prod = right[j - 1]
            if l_leader == r_leader:
                cand_g = g_prev[j - 1] + l_prod + r_prod
                cand_b = b_prev[j - 1] + 1
                if cand_g > best_g or (cand_g == best_g and cand_b < best_b):
                    best_g = cand_g
                    best_b = cand_b

            g_row[j] = best_g
            b_row[j] = best_b

    print(dp_gain[v][p], dp_bridges[v][p])


if __name__ == "__main__":
    solve()