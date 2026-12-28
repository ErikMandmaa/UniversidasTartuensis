import sys

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    n = int(data[1])
    periods = set(map(int, data[2:2 + n]))

    trip = [False] * (t + 1)
    for p in periods:
        for d in range(p, t + 1, p):
            trip[d] = True

    count = 0
    for d in range(1, t + 1):
        if trip[d] and d % 7 != 6 and d % 7 != 0:
            count += 1

    print(count)

main()