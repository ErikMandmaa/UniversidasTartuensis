import sys
from bisect import bisect_left

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    m = int(data[1])
    cars = sorted(int(x) for x in data[2:2 + n])
    buyers = data[2 + n:2 + n + m]

    result = []
    for b in buyers:
        want = int(b)
        i = bisect_left(cars, want)
        if i == 0:
            best = cars[0]
        elif i == n:
            best = cars[n - 1]
        else:
            lower = cars[i - 1]
            upper = cars[i]
            # Kui vahe on võrdne, valitakse odavam auto
            if want - lower <= upper - want:
                best = lower
            else:
                best = upper
        result.append(str(best))

    print(" ".join(result))

main()