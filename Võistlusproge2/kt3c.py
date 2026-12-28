import sys

def main():
    p, q = map(int, sys.stdin.read().split()[:2])

    terms = []
    while q != 0:
        terms.append(p // q)
        p, q = q, p % q

    print(" ".join(map(str, terms)))

main()