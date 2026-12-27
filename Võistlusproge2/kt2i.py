import sys

DIGITS = [
    "1111110",  # 0
    "0110000",  # 1
    "1101101",  # 2
    "1111001",  # 3
    "0110011",  # 4
    "1011011",  # 5
    "1011111",  # 6
    "1110000",  # 7
    "1111111",  # 8
    "1111011",  # 9
]

def to_mask(s):
    m = 0
    for ch in s:
        m = (m << 1) | (1 if ch in "1Y" else 0)
    return m

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    readings = [to_mask(x) for x in data[1:1 + n]]
    digits = [to_mask(d) for d in DIGITS]

    for start in range(9, n - 2, -1):
        broken = 0
        ok = True
        for k in range(n):
            d = digits[start - k]
            lit = readings[k]
            if lit & ~d or lit & broken:
                ok = False
                break
            broken |= d & ~lit
        if ok:
            print("JAH")
            return

    print("EI")

main()