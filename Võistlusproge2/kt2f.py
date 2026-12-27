import sys
from math import gcd

def main():
    m, n = map(int, sys.stdin.read().split()[:2])
    g = gcd(m, n)
    m //= g
    n //= g

    path = []
    while m != n:
        if m < n:
            path.append('L')
            n -= m
        else:
            path.append('R')
            m -= n

    print("".join(path))

main()