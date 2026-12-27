import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    calls = data[1:1 + n]

    need = 0
    for i in range(n - 1, -1, -1):
        a = int(calls[i])
        if a == need:
            need = a + 1
        elif a > need:
            need = a

    print(need)

main()