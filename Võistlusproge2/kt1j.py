import sys
from collections import deque

data = sys.stdin.read().split()
pos = 0
def nxt():
    global pos
    v = int(data[pos])
    pos += 1
    return v

n = nxt()
m = nxt()
oskus = [nxt() for _ in range(n)]
konto = [0] + [nxt() for _ in range(m)]

teller_klient = [0] * n      # 0 = vaba
kliendi_teller = {}          # klient -> teller
jarjekord = deque()
ootel = set()
summa = 0                    # oskus * konto summa (täisarv)

for _ in range(2 * m):
    e = nxt()
    if e > 0:
        vaba = -1
        for i in range(n):
            if teller_klient[i] == 0:
                vaba = i
                break
        if vaba >= 0:
            teller_klient[vaba] = e
            kliendi_teller[e] = vaba
            summa += oskus[vaba] * konto[e]
        else:
            jarjekord.append(e)
            ootel.add(e)
    else:
        k = -e
        if k in kliendi_teller:
            t = kliendi_teller.pop(k)
            teller_klient[t] = 0
            while jarjekord:
                j = jarjekord.popleft()
                if j in ootel:
                    ootel.discard(j)
                    teller_klient[t] = j
                    kliendi_teller[j] = t
                    summa += oskus[t] * konto[j]
                    break
        else:
            ootel.discard(k)   # lahkus järjekorrast teenindamata

# täpne kümnendkuju: summa / 1000
tais, murd = divmod(summa, 1000)
s = str(tais)
murd_s = str(murd).rjust(3, '0').rstrip('0')
if murd_s:
    s += '.' + murd_s
print(s)