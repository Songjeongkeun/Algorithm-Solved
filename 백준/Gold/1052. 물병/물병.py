import sys


def minimum_bottles(n, k):
    total = n

    while bin(total).count("1") > k:
        total += total & -total

    return total - n


def solve():
    n, k = map(int, sys.stdin.read().split())
    print(minimum_bottles(n, k))


if __name__ == "__main__":
    solve()
