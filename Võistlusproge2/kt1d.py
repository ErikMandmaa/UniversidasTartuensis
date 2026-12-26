import sys

data = sys.stdin.read().split()
n = int(data[0])
h = list(map(int, data[1:1 + n]))

vastus = 0
eelmine = 0
for x in h:
    if x > eelmine:
        vastus += x - eelmine
    eelmine = x

print(vastus)