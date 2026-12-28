import sys

def main():
    lines = sys.stdin.read().split()
    if len(lines) < 2:
        return
    src, dst = lines[0], lines[1]
    n = len(src)

    if len(dst) != n or sorted(src) != sorted(dst):
        return

    out = []
    ops = []
    stack = []

    def dfs(pushed, popped):
        if popped == n:
            out.append(" ".join(ops))
            return
        if pushed < n:
            stack.append(src[pushed])
            ops.append("i")
            dfs(pushed + 1, popped)
            ops.pop()
            stack.pop()
        if stack and stack[-1] == dst[popped]:
            ch = stack.pop()
            ops.append("o")
            dfs(pushed, popped + 1)
            ops.pop()
            stack.append(ch)

    dfs(0, 0)

    if out:
        sys.stdout.write("\n".join(out) + "\n")

main()