import sys

def main():
    data = sys.stdin.read().split()
    k = int(data[0])
    l = int(data[1])
    s = "".join(data[2:])[:k * l]

    ps = [[0] * (l + 1) for _ in range(k + 1)]
    for i in range(k):
        row = ps[i + 1]
        prev = ps[i]
        acc = 0
        for j in range(l):
            if s[i * l + j] == '1':
                acc += 1
            row[j + 1] = prev[j + 1] + acc

    def ones(r1, c1, r2, c2):
        return ps[r2][c2] - ps[r1][c2] - ps[r2][c1] + ps[r1][c1]

    out = []

    def solve(r1, c1, r2, c2):
        h = r2 - r1
        w = c2 - c1
        if h <= 0 or w <= 0:
            return
        cnt = ones(r1, c1, r2, c2)
        if cnt == 0:
            out.append('0')
            return
        if cnt == h * w:
            out.append('1')
            return
        out.append('D')
        rm = r1 + (h + 1) // 2
        cm = c1 + (w + 1) // 2
        solve(r1, c1, rm, cm)
        solve(r1, cm, rm, c2)
        solve(rm, c1, r2, cm)
        solve(rm, cm, r2, c2)

    solve(0, 0, k, l)
    print("".join(out))

main()