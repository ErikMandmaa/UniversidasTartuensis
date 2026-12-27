import sys

def main():
    s, d = map(int, sys.stdin.read().split())

    best = None
    for mask in range(1 << 12):
        months = [-d if (mask >> i) & 1 else s for i in range(12)]

        ok = True
        for start in range(12 - 4):
            if sum(months[start:start + 5]) >= 0:
                ok = False
                break

        if ok:
            total = sum(months)
            if best is None or total > best:
                best = total

    print(best)

main()