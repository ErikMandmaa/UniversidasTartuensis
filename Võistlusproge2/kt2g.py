import sys
from bisect import bisect_left

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    m = int(data[1])
    q = int(data[2])
    idx = 3

    h = []
    for _ in range(n):
        h.append(list(map(int, data[idx:idx + m])))
        idx += m

    out = []
    for _ in range(q):
        lo = int(data[idx])
        hi = int(data[idx + 1])
        idx += 2

        ans = 0
        for i in range(n):
            row = h[i]
            j = bisect_left(row, lo)
            if j + ans >= m:
                break
            while i - ans >= 0 and j + ans < m and h[i - ans][j + ans] <= hi:
                ans += 1

        out.append(ans)

    sys.stdout.write("\n".join(map(str, out)) + "\n")

main()