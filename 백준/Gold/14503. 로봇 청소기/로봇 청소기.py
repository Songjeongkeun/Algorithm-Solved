import sys


def clean_room(room, row, col, direction):
    dr = (-1, 0, 1, 0)
    dc = (0, 1, 0, -1)
    cleaned = 0

    while True:
        if room[row][col] == 0:
            room[row][col] = 2
            cleaned += 1

        for _ in range(4):
            direction = (direction + 3) % 4
            nr = row + dr[direction]
            nc = col + dc[direction]

            if room[nr][nc] == 0:
                row, col = nr, nc
                break
        else:
            back = (direction + 2) % 4
            nr = row + dr[back]
            nc = col + dc[back]

            if room[nr][nc] == 1:
                return cleaned

            row, col = nr, nc


def solve():
    tokens = iter(map(int, sys.stdin.buffer.read().split()))
    n = next(tokens)
    m = next(tokens)
    row = next(tokens)
    col = next(tokens)
    direction = next(tokens)
    room = [[next(tokens) for _ in range(m)] for _ in range(n)]
    print(clean_room(room, row, col, direction))


if __name__ == "__main__":
    solve()
