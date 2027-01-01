import sys


def maximum_meetings(meetings):
    ordered = sorted(meetings, key=lambda meeting: (meeting[1], meeting[0]))
    last_end = 0
    answer = 0

    for start, end in ordered:
        if start >= last_end:
            answer += 1
            last_end = end

    return answer


def solve():
    tokens = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(tokens)
    meetings = [(next(tokens), next(tokens)) for _ in range(n)]
    del tokens
    print(maximum_meetings(meetings))


if __name__ == "__main__":
    solve()
