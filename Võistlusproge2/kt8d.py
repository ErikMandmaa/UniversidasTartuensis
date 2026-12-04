import sys


def precompute_moves() -> list[bool]:
    segments: list[int] = []

    for r in range(4):
        for c in range(4):
            segments.append(1 << (r * 4 + c))

        segments.append((1 << (r * 4 + 0)) | (1 << (r * 4 + 1)))
        segments.append((1 << (r * 4 + 2)) | (1 << (r * 4 + 3)))
        segments.append((1 << (r * 4 + 0)) | (1 << (r * 4 + 1)) | (1 << (r * 4 + 2)))
        segments.append((1 << (r * 4 + 1)) | (1 << (r * 4 + 2)) | (1 << (r * 4 + 3)))

    for c in range(4):
        segments.append((1 << (0 * 4 + c)) | (1 << (1 * 4 + c)))
        segments.append((1 << (2 * 4 + c)) | (1 << (3 * 4 + c)))
        segments.append((1 << (0 * 4 + c)) | (1 << (1 * 4 + c)) | (1 << (2 * 4 + c)))
        segments.append((1 << (1 * 4 + c)) | (1 << (2 * 4 + c)) | (1 << (3 * 4 + c)))

    full_mask = (1 << 16) - 1
    win = [False] * (1 << 16)
    win[full_mask] = True

    for covered in range(15, -1, -1):
        for mask in range(1 << 16):
            if mask == full_mask or mask.bit_count() != covered:
                continue
            can_win = False
            for seg in segments:
                if (mask & seg) == 0:
                    if not win[mask | seg]:
                        can_win = True
                        break
            win[mask] = can_win

    return win


def solve() -> None:
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    win = precompute_moves()

    out = []
    idx = 1
    for _ in range(n):
        mask = 0
        for r in range(4):
            row = data[idx]
            idx += 1
            base = r * 4
            for c in range(4):
                if row[c] == "X":
                    mask |= 1 << (base + c)
        out.append("ALUSTAJA" if win[mask] else "TEINE")

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()