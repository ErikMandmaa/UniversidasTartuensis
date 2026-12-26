import sys

data = sys.stdin.read().split()
n = int(data[0])

rot = {
    'U': {'F': 'U', 'U': 'B', 'B': 'D', 'D': 'F', 'L': 'L', 'R': 'R'},
    'D': {'F': 'D', 'D': 'B', 'B': 'U', 'U': 'F', 'L': 'L', 'R': 'R'},
    'R': {'F': 'R', 'R': 'B', 'B': 'L', 'L': 'F', 'U': 'U', 'D': 'D'},
    'L': {'F': 'L', 'L': 'B', 'B': 'R', 'R': 'F', 'U': 'U', 'D': 'D'},
}

v = 'F'
for c in data[1:n]:
    v = rot[c][v]

print(v)