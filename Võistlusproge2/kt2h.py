import sys

def main():
    data = sys.stdin.read().split()
    s = int(data[0])
    n = int(data[1])
    nums = sorted(map(int, data[2:2 + n]), reverse=True)

    out = []
    chosen = []

    def dfs(start, remaining):
        if remaining == 0:
            out.append(" ".join(map(str, chosen)))
            return
        prev = None
        for i in range(start, n):
            x = nums[i]
            if x > remaining:
                continue
            if x == prev:
                continue
            prev = x
            chosen.append(x)
            dfs(i + 1, remaining - x)
            chosen.pop()

    dfs(0, s)

    if out:
        sys.stdout.write("\n".join(out) + "\n")

main()