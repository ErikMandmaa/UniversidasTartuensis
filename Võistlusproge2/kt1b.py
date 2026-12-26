def main():
    s = input().strip()
    h, m = s.split(":")
    h = int(h) % 12
    m = int(m)

    tund_nurk = h * 30 + m * 0.5
    minut_nurk = m * 6

    nurk = abs(tund_nurk - minut_nurk)
    if nurk > 180:
        nurk = 360 - nurk

    print(f"{nurk:.3f}")


main()