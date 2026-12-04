n, d, r = map(int, input().split()) # arv N, tee pikkus D, lisatasu R
morning = sorted(map(int, input().split())) # hommikused marsruudid kasvavalt
evening = sorted(map(int, input().split()), reverse=True) # õhtused marsruudid kahanevalt

total = 0
for m, e in zip(morning, evening):
    total += max(0, m + e - d) * r

print(total) # min võimalik lisatasu