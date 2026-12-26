import sys

data = sys.stdin.read().split()
n = int(data[0])
lipp = data[1]
nupud = data[2:2 + n]

def koord(s):
    return ord(s[0]) - ord('a'), int(s[1:]) - 1

lx, ly = koord(lipp)
hoivatud = set(koord(s) for s in nupud)

vastus = 0
for dx, dy in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]:
    x, y = lx + dx, ly + dy
    while 0 <= x < 8 and 0 <= y < 8:
        if (x, y) in hoivatud:
            vastus += 1
            break
        x += dx
        y += dy

print(vastus)