import sys

def main():
    pos = list(map(int, sys.stdin.read().split()))[:8]

    solutions = []
    cols = [0] * 8

    def place(row, used_cols, diag1, diag2):
        if row == 8:
            solutions.append(cols[:])
            return
        for c in range(1, 9):
            if c in used_cols or (row - c) in diag1 or (row + c) in diag2:
                continue
            cols[row] = c
            used_cols.add(c)
            diag1.add(row - c)
            diag2.add(row + c)
            place(row + 1, used_cols, diag1, diag2)
            used_cols.remove(c)
            diag1.remove(row - c)
            diag2.remove(row + c)

    place(0, set(), set(), set())

    best = 8
    for sol in solutions:
        moves = sum(1 for i in range(8) if sol[i] != pos[i])
        if moves < best:
            best = moves

    print(best)

main()