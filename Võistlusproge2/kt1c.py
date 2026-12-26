import sys

H, U, D, T = map(int, sys.stdin.read().split())

h = 0
paev = 0
while True:
    paev += 1
    tous = max(0, U * (100 - (paev - 1) * T))
    h += tous
    if h > H * 100:
        print(1, paev)
        break
    h -= D * 100
    if h <= 0:
        print(0, paev)
        break