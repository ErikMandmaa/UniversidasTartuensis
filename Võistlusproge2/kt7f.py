n, m = map(int, input().split())
pead = sorted(map(int, input().split()))
kangelased = sorted(map(int, input().split()))

palk = 0
j = 0  
for pea in pead:
    while j < m and kangelased[j] < pea:
        j += 1
    if j == m:
        palk = 0
        break
    palk += kangelased[j]
    j += 1

print(palk)