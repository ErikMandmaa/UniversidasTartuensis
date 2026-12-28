import sys

def main():
    lines = [ln.strip() for ln in sys.stdin.read().splitlines()]
    lines = [ln for ln in lines if ln]

    n = int(lines[0])
    names = lines[1:1 + n]
    m = int(lines[1 + n])
    games = lines[2 + n:2 + n + m]

    stats = {name: [0, 0, 0, 0, 0] for name in names}

    for g in games:
        teams, score = g.rsplit(" ", 1)
        t1, t2 = teams.split("-")
        s1, s2 = map(int, score.split(":"))

        a = stats[t1]
        b = stats[t2]
        a[2] += s1
        a[3] += s2
        a[4] += 1
        b[2] += s2
        b[3] += s1
        b[4] += 1

        if s1 > s2:
            a[0] += 3
            a[1] += 1
        elif s1 < s2:
            b[0] += 3
            b[1] += 1
        else:
            a[0] += 1
            b[0] += 1

    def key(name):
        p, w, gf, ga, gp = stats[name]
        return (-p, -w, -(gf - ga), -gf, gp, name.lower(), name)

    names.sort(key=key)
    sys.stdout.write("\n".join(names) + "\n")

main()