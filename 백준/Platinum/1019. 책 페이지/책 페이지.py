import sys


def count_digits(n):
    counts = [0] * 10
    factor = 1

    while factor <= n:
        high = n // (factor * 10)
        current = (n // factor) % 10
        low = n % factor

        for digit in range(1, 10):
            counts[digit] += high * factor

            if current > digit:
                counts[digit] += factor
            elif current == digit:
                counts[digit] += low + 1

        if high > 0:
            counts[0] += (high - 1) * factor

            if current == 0:
                counts[0] += low + 1
            else:
                counts[0] += factor

        factor *= 10

    return counts


def main():
    n = int(sys.stdin.readline())
    print(*count_digits(n))


if __name__ == "__main__":
    main()
