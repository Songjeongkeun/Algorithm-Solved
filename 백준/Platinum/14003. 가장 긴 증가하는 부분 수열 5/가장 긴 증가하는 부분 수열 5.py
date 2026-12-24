import sys
from bisect import bisect_left


def longest_increasing_subsequence(sequence):
    n = len(sequence)
    tails = []
    positions = [0] * n

    for i, value in enumerate(sequence):
        pos = bisect_left(tails, value)
        positions[i] = pos

        if pos == len(tails):
            tails.append(value)
        else:
            tails[pos] = value

    target = len(tails) - 1
    result = []

    for i in range(n - 1, -1, -1):
        if positions[i] == target:
            result.append(sequence[i])
            target -= 1
            if target < 0:
                break

    result.reverse()
    return len(tails), result


def solve():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    sequence = data[1:n + 1]
    del data

    length, result = longest_increasing_subsequence(sequence)
    sys.stdout.write(str(length) + "\n" + " ".join(map(str, result)) + "\n")


if __name__ == "__main__":
    solve()
