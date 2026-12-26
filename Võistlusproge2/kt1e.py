import sys
from collections import Counter

read = sys.stdin.read().split('\n')
read = [r for r in read if r.strip()]
kood = ''.join(read[0].split())
pakk = ''.join(read[1].split())

punased = sum(1 for a, b in zip(kood, pakk) if a == b)
uhised = sum((Counter(kood) & Counter(pakk)).values())
valged = uhised - punased

print(punased, valged)