import sys

def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    boxes = []
    idx = 1
    max_s = 0

    for _ in range(n):
        w = int(data[idx])
        s = int(data[idx + 1])
        idx += 2
        boxes.append((w, s))
        if s > max_s:
            max_s = s

    dp = [-1] * (max_s + 1)
    dp[0] = 0
    ans = 0

    for w, s in reversed(boxes):
        for prev_w in range(s + 1):
            cur_cnt = dp[prev_w]
            if cur_cnt == -1:
                continue
            new_cnt = cur_cnt + 1
            if new_cnt > ans:
                ans = new_cnt
            new_w = prev_w + w
            if new_w <= max_s and new_cnt > dp[new_w]:
                dp[new_w] = new_cnt

    print(ans)

if __name__ == "__main__":
    solve()