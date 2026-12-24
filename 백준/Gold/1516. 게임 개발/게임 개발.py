import sys
from collections import deque


def completion_times(build_times, prerequisites):
    n = len(build_times)
    graph = [[] for _ in range(n)]
    indegree = [len(required) for required in prerequisites]

    for building, required in enumerate(prerequisites):
        for previous in required:
            graph[previous].append(building)

    finish = build_times[:]
    queue = deque(i for i in range(n) if indegree[i] == 0)

    while queue:
        current = queue.popleft()

        for next_building in graph[current]:
            finish[next_building] = max(
                finish[next_building],
                finish[current] + build_times[next_building],
            )
            indegree[next_building] -= 1

            if indegree[next_building] == 0:
                queue.append(next_building)

    return finish


def solve():
    tokens = (int(token) for line in sys.stdin.buffer for token in line.split())
    n = next(tokens)
    build_times = []
    prerequisites = []

    for _ in range(n):
        build_times.append(next(tokens))
        required = []

        for previous in tokens:
            if previous == -1:
                break
            required.append(previous - 1)

        prerequisites.append(required)

    answer = completion_times(build_times, prerequisites)
    sys.stdout.write("\n".join(map(str, answer)) + "\n")


if __name__ == "__main__":
    solve()
