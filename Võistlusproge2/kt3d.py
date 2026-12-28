import sys
from collections import deque

ERDOS = "Erdos, Paul"

def main():
    lines = sys.stdin.read().splitlines()
    n = int(lines[0].strip())

    graph = {}
    for line in lines[1:1 + n]:
        parts = [p.strip() for p in line.split(";")]
        authors = [a for a in parts[:-1] if a]
        for a in authors:
            graph.setdefault(a, set())
        for a in authors:
            for b in authors:
                if a != b:
                    graph[a].add(b)

    dist = {}
    if ERDOS in graph:
        dist[ERDOS] = 0
        queue = deque([ERDOS])
        while queue:
            v = queue.popleft()
            for u in graph[v]:
                if u not in dist:
                    dist[u] = dist[v] + 1
                    queue.append(u)

    names = [a for a in graph if a != ERDOS]
    names.sort(key=lambda s: (s.lower(), s))

    out = [f"{a} {dist.get(a, -1)}" for a in names]
    sys.stdout.write("\n".join(out) + "\n")

main()