import sys
from collections import deque

def main():
    line = sys.stdin.readline().rstrip("\n").rstrip("\r")

    parts = deque()
    buf = []
    at_front = False

    def flush():
        if buf:
            s = "".join(buf)
            if at_front:
                parts.appendleft(s)
            else:
                parts.append(s)
            buf.clear()

    for ch in line:
        if ch == "[":
            flush()
            at_front = True
        elif ch == "]":
            flush()
            at_front = False
        else:
            buf.append(ch)

    flush()
    print("".join(parts))

main()