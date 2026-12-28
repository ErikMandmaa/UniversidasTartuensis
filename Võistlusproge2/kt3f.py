import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])
    idx = 2

    shuffles = []
    for _ in range(n):
        shuffles.append([int(x) - 1 for x in data[idx:idx + 52]])
        idx += 52

    deck = list(range(1, 53))
    for _ in range(m):
        k = int(data[idx]) - 1
        idx += 1
        s = shuffles[k]
        deck = [deck[s[i]] for i in range(52)]

    print(" ".join(map(str, deck)))

main()