import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    t_cross = int(data[1])
    m = int(data[2])

    queues = {"L": deque(), "R": deque()}
    idx = 3
    for i in range(m):
        arr = int(data[idx])
        side = data[idx + 1]
        idx += 2
        queues[side].append((arr, i))

    result = [0] * m
    time = 0
    side = "L"
    other = {"L": "R", "R": "L"}
    INF = float("inf")

    remaining = m
    while remaining > 0:
        head_l = queues["L"][0][0] if queues["L"] else INF
        head_r = queues["R"][0][0] if queues["R"] else INF
        earliest = min(head_l, head_r)

        if earliest > time:
            time = earliest

        q = queues[side]
        if q and q[0][0] <= time:
            loaded = []
            while q and q[0][0] <= time and len(loaded) < n:
                loaded.append(q.popleft()[1])
            time += t_cross
            for i in loaded:
                result[i] = time
            remaining -= len(loaded)
        else:
            time += t_cross

        side = other[side]

    sys.stdout.write("\n".join(map(str, result)) + "\n")

main()