import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])

    participants = {} 
    idx = 1
    for _ in range(n):
        c = int(data[idx])
        p = int(data[idx + 1])
        t = int(data[idx + 2])
        r = data[idx + 3]
        idx += 4

        info = participants.setdefault(c, {"solved": set(), "wrong": {}, "time": 0})
        if p in info["solved"]:
            continue
        if r == "C":
            info["solved"].add(p)
            info["time"] += t + 20 * info["wrong"].get(p, 0)
        elif r == "I":
            info["wrong"][p] = info["wrong"].get(p, 0) + 1

    order = sorted(
        participants.items(),
        key=lambda kv: (-len(kv[1]["solved"]), kv[1]["time"], kv[0]),
    )

    out = [f"{c} {len(info['solved'])} {info['time']}" for c, info in order]
    sys.stdout.write("\n".join(out) + "\n")

main()