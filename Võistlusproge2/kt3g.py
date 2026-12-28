import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    stack = list(map(int, data[1:1 + n])) 

    flips = []

    def flip(k):
        top_part = n - k + 1
        stack[:top_part] = stack[:top_part][::-1]
        flips.append(k)

    for t in range(n - 1, 0, -1):
        mx = max(stack[:t + 1])
        if stack[t] == mx:
            continue
        m = stack.index(mx)
        if m != 0:
            flip(n - m) 
        flip(n - t)      

    print(" ".join(map(str, flips)))

main()