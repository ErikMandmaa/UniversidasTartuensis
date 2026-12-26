import sys

raw = sys.stdin.buffer.read()
if raw.startswith(b'\xef\xbb\xbf'):
    raw = raw[3:]
lines = raw.split(b'\n')
lines = [l[:-1] if l.endswith(b'\r') else l for l in lines]
pos = 0

def rida():
    global pos
    s = lines[pos]
    pos += 1
    return s

def arvurida():
    s = rida()
    while not s.strip():
        s = rida()
    return s.split()

def num(t):
    try:
        return int(t)
    except ValueError:
        return float(t)

n, p = map(int, arvurida()[:2])
noudmed = set(rida() for _ in range(n))

parim_nimi = b''
parim_arv = -1
parim_hind = 0

for _ in range(p):
    nimi = rida()
    while not nimi.strip():
        nimi = rida()
    osad = arvurida()
    hind = num(osad[0])
    a = int(osad[1])
    omadused = [rida() for _ in range(a)]
    arv = sum(1 for x in omadused if x in noudmed)
    if arv > parim_arv or (arv == parim_arv and hind < parim_hind):
        parim_nimi = nimi
        parim_arv = arv
        parim_hind = hind

sys.stdout.buffer.write(parim_nimi + b'\n')