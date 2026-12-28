import sys


MOD = 1_000_000_007


def count_paths(board, word):
    n = len(board)
    m = len(board[0])
    locations = {letter: [[] for _ in range(n)] for letter in set(word)}

    for r, row in enumerate(board):
        for c, letter in enumerate(row):
            if letter in locations:
                locations[letter][r].append(c)

    if any(not any(rows) for rows in locations.values()):
        return 0

    dp = [[0] * (m + 4) for _ in range(n + 4)]
    for r, columns in enumerate(locations[word[0]]):
        for c in columns:
            dp[r + 2][c + 2] = 1

    left = [max(0, c - 1) for c in range(m)]
    right = [min(m, c + 2) for c in range(m)]

    for letter in word[1:]:
        prefix = [[0] * (m + 1) for _ in range(n + 1)]
        for r in range(1, n + 1):
            previous = prefix[r - 1]
            current = prefix[r]
            source = dp[r + 1]
            running = 0
            for c in range(1, m + 1):
                running += source[c + 1]
                current[c] = previous[c] + running

        last = prefix[n]
        total = last[m]
        far_columns = [last[left[c]] + total - last[right[c]] for c in range(m)]
        next_dp = [[0] * (m + 4) for _ in range(n + 4)]

        for r, columns in enumerate(locations[letter]):
            if not columns:
                continue

            top = prefix[max(0, r - 1)]
            bottom = prefix[min(n, r + 2)]
            row_offset = top[m] - bottom[m]
            upper = dp[r]
            lower = dp[r + 4]
            destination = next_dp[r + 2]

            for c in columns:
                a = left[c]
                b = right[c]
                destination[c + 2] = (
                    far_columns[c]
                    + row_offset
                    + top[a] - top[b]
                    - bottom[a] + bottom[b]
                    - upper[c] - upper[c + 4]
                    - lower[c] - lower[c + 4]
                ) % MOD

        dp = next_dp

    return sum(map(sum, dp)) % MOD


def solve():
    tokens = sys.stdin.buffer.read().split()
    n, m, alphabet_size = map(int, tokens[:3])
    word = tokens[3].decode()
    board = [row.decode() for row in tokens[4:4 + n]]
    print(count_paths(board, word))


if __name__ == "__main__":
    solve()
