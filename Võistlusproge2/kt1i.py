import sys

prog = sys.stdin.read()
mem = [0] * 100
p = 0

for c in prog:
    if c == '>':
        p = (p + 1) % 100
    elif c == '<':
        p = (p - 1) % 100
    elif c == '+':
        mem[p] = (mem[p] + 1) % 256
    elif c == '-':
        mem[p] = (mem[p] - 1) % 256

print(' '.join(map(str, mem)))