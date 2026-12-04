n = int(input()) # kastide arv
sizes = list(map(int, input().split())) # kastide suurus

counts = {} # suuruse esinemine kordades
for x in sizes:
    counts[x] = counts.get(x, 0) + 1

print(max(counts.values())) # nähtavaid kaste sama palju, kui enim sagedalt korduvaid