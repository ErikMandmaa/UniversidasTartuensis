import sys


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    target = int(data[1])
    vals = [int(x) for x in data[2 : 2 + n]]

    offset = 16005
    width = offset * 2 + 1
    rev_mask = (1 << width) - 1

    dp_l = [0] * (n + 1)
    dp_l[0] = 1 << offset
    for i in range(n):
        t = vals[i]
        dp_l[i + 1] = (dp_l[i] << t) | (dp_l[i] >> t)

    target_bit = target + offset
    if target_bit < 0 or target_bit >= width or ((dp_l[n] >> target_bit) & 1) == 0:
        print("*")
        return

    dp_r = [0] * (n + 1)
    dp_r[n] = 1 << offset
    for i in range(n - 1, -1, -1):
        t = vals[i]
        dp_r[i] = (dp_r[i + 1] << t) | (dp_r[i + 1] >> t)

    def can_use(i: int, need_sum: int) -> bool:
        r_mask = dp_r[i + 1]
        rev_r = int(f"{r_mask:0{width}b}"[::-1], 2) & rev_mask
        shift = (width - 1) - (need_sum + 2 * offset)
        l_mask = dp_l[i]
        if shift >= 0:
            return ((l_mask << shift) & rev_r) != 0
        return ((l_mask >> (-shift)) & rev_r) != 0

    res = []
    for i in range(n):
        t = vals[i]
        plus_ok = can_use(i, target - t)
        minus_ok = can_use(i, target + t)
        if plus_ok and minus_ok:
            res.append("?")
        elif plus_ok:
            res.append("+")
        elif minus_ok:
            res.append("-")
        else:
            res.append("?")

    print("".join(res))


if __name__ == "__main__":
    solve()